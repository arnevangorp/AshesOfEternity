class_name Vines
extends Node2D
## Thorny vines that burst out of the ground, one after the other. The skill of the Green Stone Greatsword and of the Warden.
## Vines of the player also hold whoever they catch for a moment.

const TEX := preload("res://assets/effects/fx_vine.png")
const CRACK := preload("res://assets/effects/fx_vine_crack.png")
const CELL := Vector2(26, 30)
const FRAMES := 5
const STAY := 0.85
const HOLD := 1.3

var damage := 12.0
var from_player := false
var _spots: Array[Vector2] = []
var _times: Array[float] = []
var _out: Array[bool] = []
var _hit: Array = []
var _crack := false
var _plants: Array[Sprite2D] = []
## Drawn flat on the ground: the crack and the places where the earth moves before the vines come.
var _ground := Node2D.new()
var _t := 0.0


static func _make(parent: Node, at: Vector2, p_damage: float, p_from_player: bool) -> Vines:
	var v := Vines.new()
	v.position = at.round()
	v.damage = p_damage
	v.from_player = p_from_player
	v.add_to_group("projectiles")
	v.y_sort_enabled = true      # every bush stands in front of or behind the fighters by itself
	v._ground.z_index = -5
	v._ground.draw.connect(v._draw_ground)
	v.add_child(v._ground)
	parent.add_child(v)
	return v


func _add(spot: Vector2, time: float) -> void:
	_spots.append(spot.round())
	_times.append(time)
	_out.append(false)
	var plant := Sprite2D.new()
	plant.texture = TEX
	plant.hframes = FRAMES
	plant.scale = Vector2(2, 2)
	plant.offset.y = -CELL.y / 2.0 + 2.0
	plant.position = spot.round()
	plant.hide()
	add_child(plant)
	_plants.append(plant)


## A row that runs away from the caster.
static func row(parent: Node, at: Vector2, dir: Vector2, count: int, p_damage: float, wait := 0.0, spacing := 27.0) -> Vines:
	var v := _make(parent, at, p_damage, false)
	for i in count:
		v._add(dir.normalized() * spacing * (i + 1) + Vector2(0, 3 if i % 2 else -3), wait + i * 0.075)
	return v


## Rings around a point: the ground slam. Also a longer reach in the direction of the blow.
static func splash(parent: Node, at: Vector2, dir: Vector2, reach: float, p_damage: float, p_from_player: bool) -> Vines:
	var v := _make(parent, at, p_damage, p_from_player)
	v._crack = true
	v._add(Vector2.ZERO, 0.0)
	for ring in range(1, int(reach / 30.0) + 1):
		var n := 3 + ring * 3
		for i in n:
			var a := dir.angle() + TAU * (i + 0.5 * (ring % 2)) / n
			v._add(Vector2(cos(a), sin(a) * 0.72) * 30.0 * ring, ring * 0.09 + randf() * 0.03)
	return v


## One bush under a point after a warning. The Warden uses it in the second half.
static func trap(parent: Node, at: Vector2, p_damage: float, wait: float) -> Vines:
	var v := _make(parent, at, p_damage, false)
	for s in [Vector2.ZERO, Vector2(-20, 4), Vector2(20, 4), Vector2(-9, -12), Vector2(10, 13)]:
		v._add(s, wait)
	return v


func _physics_process(delta: float) -> void:
	_t += delta
	var last := 0.0
	for i in _spots.size():
		last = maxf(last, _times[i])
		if not _out[i] and _t >= _times[i]:
			_out[i] = true
			_erupt(i)
	if _t > last + STAY + 0.2:
		queue_free()
	_grow()
	_ground.queue_redraw()


func _erupt(i: int) -> void:
	var at := global_position + _spots[i]
	var query := PhysicsPointQueryParameters2D.new()
	query.position = at
	query.collision_mask = 1
	if not get_world_2d().direct_space_state.intersect_point(query, 1).is_empty():
		_times[i] = -99.0        # no vines out of a wall
		return
	if i % 4 == 0:
		Audio.play("hit_heavy", 0.2)
	Burst.spawn(get_parent(), position + _spots[i], Color("78a854"), 3, 50.0)
	var push := _spots[i].normalized() * 60.0
	if from_player:
		for t in get_tree().get_nodes_in_group("hittable"):
			if t not in _hit and t.global_position.distance_to(at) < float(t.radius) + 17.0 and t.take_hit(damage, push):
				_hit.append(t)
				if t is Enemy:
					t.hold_fast(HOLD)
	else:
		var player: Player = get_tree().get_first_node_in_group("player")
		if player and player.global_position.distance_to(at) < 17.0:
			player.take_hit(damage, push)


func _grow() -> void:
	for i in _plants.size():
		var age := _t - _times[i]
		_plants[i].visible = age >= 0.0 and age <= STAY and _times[i] > -1.0
		_plants[i].frame = 0 if age < 0.05 else 1 if age < 0.11 else 4 if age > STAY - 0.14 else 2 + int(age * 6.0 + i) % 2


func _draw_ground() -> void:
	if _crack:
		var a := clampf((STAY + 0.4 - _t) * 3.0, 0.0, 1.0)
		_ground.draw_texture_rect(CRACK, Rect2(-CRACK.get_size(), CRACK.get_size() * 2.0), false, Color(1, 1, 1, a))
	for i in _spots.size():
		var age := _t - _times[i]
		if age < 0.0 and age > -0.7 and not from_player and _times[i] > 0.3:      # the earth moves first
			var w := 6.0 + roundf((age + 0.7) * 8.0) * 2.0
			_ground.draw_rect(Rect2(_spots[i] + Vector2(-w / 2.0, -2), Vector2(w, 4)), Color("2c4a3a"))
			_ground.draw_rect(Rect2(_spots[i] + Vector2(-w / 4.0, -2), Vector2(w / 2.0, 2)), Color("b4d468"))
