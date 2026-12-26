class_name LostSoul
extends Node2D
## The skill of the Raven Sword: lost souls rise around the traveler and fly at the enemy. Each one hits once and is gone.

const TEX := preload("res://assets/effects/fx_lostsoul.png")
const SPEED := 250.0
const LIFE := 6.0

var damage := 12.0
var _t := 0.0
var _wait := 0.0
var _vel := Vector2.ZERO
var _phase := randf() * TAU
var _trail: Array[Vector2] = []


static func call_up(parent: Node, at: Vector2, count: int, p_damage: float) -> void:
	for i in count:
		var s := LostSoul.new()
		var a := TAU * i / count + 0.4
		s.position = at + Vector2(cos(a) * 34.0, sin(a) * 20.0)
		s.damage = p_damage
		s._wait = 0.35 + i * 0.13
		s._vel = Vector2(cos(a), sin(a)) * 60.0
		s.add_to_group("projectiles")
		parent.add_child(s)
		Burst.spawn(parent, s.position, Color("9cc4cc"), 6, 40.0, true)


func _physics_process(delta: float) -> void:
	_t += delta
	var target := _nearest()
	if _t < _wait or target == null:
		_vel = _vel.move_toward(Vector2.from_angle(_t * 2.0 + _phase) * 26.0, 200.0 * delta)
	else:
		var to: Vector2 = target.global_position - global_position
		_vel = _vel.move_toward(to.normalized() * SPEED, 620.0 * delta)
		if to.length() < float(target.radius) + 12.0 and target.take_hit(damage, to.normalized() * 20.0):
			Audio.play("hit", 0.2)
			if target.has_method("_say"):
				target._say("souls")
			_fade(12)
			return
	position += _vel * delta
	_trail.push_front(position)
	if _trail.size() > 9:
		_trail.pop_back()
	if _t > LIFE:
		_fade(6)
	queue_redraw()


func _nearest() -> Node2D:
	var best: Node2D = null
	var near := 700.0
	for t: Node2D in get_tree().get_nodes_in_group("hittable"):
		var d := t.global_position.distance_to(global_position)
		if d < near and not (t is Enemy and t.state == Enemy.State.DOWN):
			near = d
			best = t
	return best


func _fade(count: int) -> void:
	Burst.spawn(get_parent(), position + Vector2(0, -40), Color("9cc4cc"), count, 80.0)
	queue_free()


func _draw() -> void:
	PixelShapes.shadow(self, Vector2.ZERO, 7.0, 0.2)
	var up := Vector2(0, -34.0 + roundf(sin(_t * 5.0 + _phase) * 3.0) + 26.0 * (1.0 - minf(1.0, _t / 0.35)))
	for i in range(2, _trail.size(), 2):
		var p := (_trail[i] - position + up).round()
		draw_rect(Rect2(p - Vector2(3, 3), Vector2(6, 6)), Color(0.45, 0.65, 0.72, 0.34 - i * 0.03))
	draw_set_transform(up, 0.0, Vector2(-2 if _vel.x < 0.0 else 2, 2))
	draw_texture_rect_region(TEX, Rect2(-11.5, -17.5, 23, 35), Rect2(int(_t * 9.0) % 4 * 23, 0, 23, 35), Color(1, 1, 1, minf(1.0, _t * 4.0)))
