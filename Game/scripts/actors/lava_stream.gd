class_name LavaStream
extends Node2D
## A stream of lava that runs over the ground in a straight line. The special of the Molten Greatsword, for you and for Sylval.
## Walls and pillars stop it. Pictures: Tools/pixel_kit/build_secret_weapons.py (first row the middle, second row the head).

const TEX := preload("res://assets/effects/fx_lava_stream.png")
const CELL := Vector2(96, 52)
const FRAMES := 8
const SPEED := 470.0
const STAY := 0.6
const WIDE := 13.0

var tex: Texture2D = TEX
var spark := Color("ff9a3c")
var push := 130.0
var sound := "fire"
var dir := Vector2.RIGHT
var reach := 280.0
var damage := 20.0
var from_player := false
var _long := 0.0
var _t := 0.0
var _rest := 0.0
var _ended := false
var _hit: Array = []
var _again := 0.0


static func cast(parent: Node, at: Vector2, p_dir: Vector2, p_reach: float, p_damage: float, p_from_player := false) -> LavaStream:
	return _pour(LavaStream.new(), parent, at, p_dir, p_reach, p_damage, p_from_player)


## The same with water: the special of the axe from the cold cave. It pushes small enemies away. Picture: Tools/pixel_kit/build_king_fx.py, the river of the ogre island.
static func water(parent: Node, at: Vector2, p_dir: Vector2, p_reach: float, p_damage: float) -> LavaStream:
	var s := LavaStream.new()
	s.tex = preload("res://assets/effects/fx_water_stream.png")
	s.spark = Color("bfeaf6")
	s.push = 300.0
	s.sound = "gather"
	return _pour(s, parent, at, p_dir, p_reach, p_damage, true)


static func _pour(s: LavaStream, parent: Node, at: Vector2, p_dir: Vector2, p_reach: float, p_damage: float, p_from_player: bool) -> LavaStream:
	s.position = at
	s.dir = p_dir.normalized()
	s.reach = p_reach
	s.damage = p_damage
	s.from_player = p_from_player
	s.z_index = -1
	s.add_to_group("projectiles")
	parent.add_child(s)
	Audio.play(s.sound, 0.1)
	return s


func _physics_process(delta: float) -> void:
	_t += delta
	_again -= delta
	if _ended:
		_rest += delta
		if _rest > STAY:
			queue_free()
			return
	else:
		var goal := minf(reach, _long + SPEED * delta)
		while _long < goal and not _ended:
			_long += 6.0
			if _is_wall(global_position + dir * (_long + 6.0)):
				_end()
		if _long >= reach:
			_end()
	if _rest < STAY * 0.7:
		_burn()
	queue_redraw()


func _end() -> void:
	_ended = true
	Audio.play("fire_hit", 0.1)
	Burst.spawn(get_parent(), position + dir * _long, spark, 16, 90.0, true)


func _is_wall(at: Vector2) -> bool:
	var q := PhysicsPointQueryParameters2D.new()
	q.position = at
	q.collision_mask = 1
	return not get_world_2d().direct_space_state.intersect_point(q, 1).is_empty()


func _is_in(at: Vector2, wide: float) -> bool:
	var d := at - global_position
	return d.distance_to(dir * clampf(d.dot(dir), 0.0, _long)) < wide


func _burn() -> void:
	if from_player:
		for t: Node2D in get_tree().get_nodes_in_group("hittable"):
			if t not in _hit and _is_in(t.global_position, WIDE + float(t.radius) * 0.7) and t.take_hit(damage, dir * push):
				_hit.append(t)
				Audio.play("fire_hit", 0.1)
		return
	var player: Player = get_tree().get_first_node_in_group("player")
	if player and _again <= 0.0 and _is_in(player.global_position, WIDE) and player.take_hit(damage, dir.orthogonal() * 90.0 * (1.0 if randf() < 0.5 else -1.0)):
		_again = 0.6


func _draw() -> void:
	var f := int(_t * 14.0) % FRAMES
	var out := smoothstep(STAY * 0.4, STAY, _rest)
	var thin := 1.0 - 0.8 * out
	var tone := Color(1.0, 1.0 - 0.35 * out, 1.0 - 0.45 * out, 1.0 - out * out) if tex == TEX else Color(1, 1, 1, 1.0 - out * out)
	if _long > 40.0:      # a round beginning
		draw_set_transform(Vector2.ZERO, dir.angle(), Vector2(-1.0, thin))
		draw_texture_rect_region(tex, Rect2(0, -CELL.y / 2.0, 28, CELL.y), Rect2(f * CELL.x + CELL.x - 36.0, CELL.y, 28, CELL.y), tone)
	draw_set_transform(Vector2.ZERO, dir.angle(), Vector2(1.0, thin))
	var x := _long
	var row := 1
	while x > 0.0:
		var w := minf(CELL.x, x)
		draw_texture_rect_region(tex, Rect2(x - w, -CELL.y / 2.0, w, CELL.y), Rect2(f * CELL.x + CELL.x - w, row * CELL.y, w, CELL.y), tone)
		x -= w
		row = 0
