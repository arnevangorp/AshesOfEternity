class_name Hunger
extends Node2D
## A black hole. It pulls the traveler in and hurts in the middle. Run, and it lets go.

const TEX := preload("res://assets/effects/fx_hole.png")
const LIFE := 3.6
const REACH := 330.0
var _t := 0.0
var _bits: Array = []


static func open(parent: Node, at: Vector2) -> void:
	var h := Hunger.new()
	h.position = at.round()
	h.add_to_group("projectiles")
	parent.add_child(h)
	Audio.play("dray_hole", 0.0)


func _ready() -> void:
	for i in 40:
		_bits.append([randf() * TAU, randf_range(60.0, REACH), randf_range(0.6, 1.3)])


func _physics_process(delta: float) -> void:
	_t += delta
	var full := clampf(_t / 0.7, 0.0, 1.0) * clampf((LIFE - _t) / 0.5, 0.0, 1.0)
	var player: Player = get_tree().get_first_node_in_group("player")
	if player and player.state != Player.State.DOWN:
		var to := global_position - player.global_position
		if to.length() < REACH and to.length() > 8.0:
			player.move_and_collide(to.normalized() * lerpf(78.0, 30.0, to.length() / REACH) * full * delta)
		if to.length() < 28.0 and full > 0.8:
			player.take_hit(9.0, -to.normalized() * 260.0)
	if fmod(_t, 1.5) < delta and _t < LIFE - 1.0 and _t > 0.5:
		Audio.play("dray_hole", 0.1)
	for b in _bits:
		b[1] -= delta * (70.0 + 6000.0 / maxf(b[1], 30.0)) * b[2] * full
		b[0] += delta * 80.0 / maxf(b[1], 30.0)
		if b[1] < 26.0:
			b[1] = REACH * randf_range(0.7, 1.0)
	if _t > LIFE:
		Burst.spawn(get_parent(), position + Vector2(0, -30), Color("e6ccff"), 30, 200.0)
		queue_free()
	queue_redraw()


func _draw() -> void:
	var full := clampf(_t / 0.7, 0.0, 1.0) * clampf((LIFE - _t) / 0.35, 0.0, 1.0)
	PixelShapes.disc(self, Vector2.ZERO, 40.0 * full, Color(0.02, 0.0, 0.06, 0.55))
	PixelShapes.ring(self, Vector2.ZERO, REACH * 0.5 * (1.0 - fmod(_t * 0.7, 1.0)), Color(0.7, 0.5, 1.0, 0.3 * full), 2.0)
	for b in _bits:
		var p := Vector2(cos(b[0]) * b[1], sin(b[0]) * b[1] * 0.62 - 30.0 * clampf(1.0 - b[1] / REACH, 0.0, 1.0)).round()
		draw_rect(Rect2(p, Vector2(2, 2)), Color(0.86, 0.74, 1.0, full * clampf(1.2 - b[1] / REACH, 0.2, 1.0)))
	draw_set_transform(Vector2(0, -34), 0.0, Vector2.ONE * 2.0 * maxf(0.05, full))
	draw_texture_rect_region(TEX, Rect2(-55, -55, 110, 110), Rect2(int(_t * 11.0) % 8 * 110, 0, 110, 110))
