class_name GraveLine
extends Node2D
## Cold fire that runs through the floor in a straight line after Dray has driven his sword into it. The floor cracks first.

const TEX := preload("res://assets/effects/fx_graveflame.png")
const STEP := 26.0
const PACE := 0.065
const STAY := 0.42
var _dir := Vector2.RIGHT
var _count := 14
var _damage := 13.0
var _wait := 0.0
var _t := 0.0
var _flames: Array[Sprite2D] = []


static func cast(parent: Node, at: Vector2, dir: Vector2, count: int, damage: float, wait := 0.0) -> void:
	var g := GraveLine.new()
	g.position = at.round()
	g._dir = dir.normalized()
	g._count = count
	g._damage = damage
	g._wait = wait + 0.6
	g.y_sort_enabled = true
	g.add_to_group("projectiles")
	parent.add_child(g)


func _spot(i: int) -> Vector2:
	return (_dir * STEP * (i + 1.4) + _dir.orthogonal() * (3.0 if i % 2 else -3.0)).round()


func _ready() -> void:
	var ground := Node2D.new()
	ground.z_index = -4
	ground.name = "Ground"
	ground.draw.connect(_draw_ground.bind(ground))
	add_child(ground)
	for i in _count:
		var s := Sprite2D.new()
		s.texture = TEX
		s.hframes = 5
		s.scale = Vector2(2, 2)
		s.offset.y = -24
		s.position = _spot(i)
		s.hide()
		add_child(s)
		_flames.append(s)


func _physics_process(delta: float) -> void:
	_t += delta
	var player: Player = get_tree().get_first_node_in_group("player")
	for i in _count:
		var age := _t - _wait - i * PACE
		_flames[i].visible = age >= 0.0 and age < STAY
		if _flames[i].visible:
			_flames[i].frame = clampi(int(age / STAY * 5.0), 0, 4)
			if player and age < STAY * 0.7 and player.global_position.distance_to(global_position + _spot(i)) < 15.0:
				player.take_hit(_damage, _dir.orthogonal() * 90.0)
			if age < delta * 1.5 and i % 3 == 0:
				Audio.play("fire", 0.2)
	$Ground.queue_redraw()
	if _t > _wait + _count * PACE + STAY + 0.5:
		queue_free()


func _draw_ground(on: Node2D) -> void:
	var grow := clampf(_t / 0.3, 0.0, 1.0)
	var out := clampf((_wait + _count * PACE + STAY + 0.5 - _t) * 2.0, 0.0, 1.0)
	var n := int(_count * STEP * grow / 4.0)
	for i in n:
		var p := (_dir * (22.0 + i * 4.0) + _dir.orthogonal() * sin(i * 0.9) * 3.0).round()
		on.draw_rect(Rect2(p - Vector2(3, 2), Vector2(6, 4)), Color(0.05, 0.02, 0.1, 0.8 * out))
		on.draw_rect(Rect2(p - Vector2(1, 1), Vector2(3, 2)), Color(0.72, 0.52, 1.0, (0.5 + 0.5 * sin(_t * 20.0 + i)) * out))
