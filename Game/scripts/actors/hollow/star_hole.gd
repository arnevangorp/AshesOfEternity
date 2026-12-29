class_name StarHole
extends Node2D
## A hole in the night. It pulls you in all the time (never as fast as you can run) and hurts in the middle. Keep running away from it.

const TEX := preload("res://assets/effects/fx_black_hole.png")

var life := 3.4
var reach := 340.0
var pull := 1.0
var _t := 0.0
var _bits: Array = []


static func open(parent: Node, at: Vector2, p_life := 3.4, p_reach := 340.0, p_pull := 1.0) -> StarHole:
	var h := StarHole.new()
	h.position = at.round()
	h.life = p_life
	h.reach = p_reach
	h.pull = p_pull
	h.add_to_group("projectiles")
	parent.add_child(h)
	Audio.play("hole", 0.0)
	return h


func _ready() -> void:
	for i in 44:
		_bits.append([randf() * TAU, randf_range(50.0, reach), randf_range(0.6, 1.3)])


func _full() -> float:
	return clampf(_t / 0.7, 0.0, 1.0) * clampf((life - _t) / 0.4, 0.0, 1.0)


func _physics_process(delta: float) -> void:
	_t += delta
	var full := _full()
	var you: Player = get_tree().get_first_node_in_group("player")
	if you and you.state != Player.State.DOWN:
		var to := global_position - you.global_position
		if to.length() < reach and to.length() > 8.0:
			you.move_and_collide(to.normalized() * lerpf(104.0, 46.0, to.length() / reach) * pull * full * delta)
		if to.length() < 34.0 and full > 0.8:
			you.take_hit(16.0, -to.normalized() * 300.0)
	for b: Array in _bits:
		b[1] -= delta * (70.0 + 5200.0 / maxf(b[1], 28.0)) * b[2] * full
		b[0] += delta * 90.0 / maxf(b[1], 28.0)
		if b[1] < 22.0:
			b[1] = reach * randf_range(0.7, 1.0)
	if _t > life:
		Burst.spawn(get_parent(), position + Vector2(0, -26), Color("e6ccff"), 30, 200.0)
		queue_free()
	queue_redraw()


func _draw() -> void:
	var full := maxf(0.12, _full())
	PixelShapes.disc(self, Vector2.ZERO, 40.0 * full, Color(0.02, 0.0, 0.06, 0.55))
	PixelShapes.ring(self, Vector2.ZERO, reach * 0.6 * (1.0 - fmod(_t * 0.7, 1.0)), Color(0.7, 0.5, 1.0, 0.3 * full), 2.0)
	for b: Array in _bits:
		var p := Vector2(cos(b[0]) * b[1], sin(b[0]) * b[1] * 0.62 - 26.0 * clampf(1.0 - b[1] / reach, 0.0, 1.0)).round()
		draw_rect(Rect2(p, Vector2(2, 2)), Color(0.86, 0.74, 1.0, full * clampf(1.2 - b[1] / reach, 0.2, 1.0)))
	var s := Vector2(152, 152) * full
	draw_texture_rect_region(TEX, Rect2((Vector2(0, -26) - s / 2.0).round(), s.round()), Rect2(int(_t * 13.0) % 8 * 76, 0, 76, 76))
