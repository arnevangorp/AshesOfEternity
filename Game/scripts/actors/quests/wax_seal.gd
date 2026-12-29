class_name WaxSeal
extends Node2D
## The special of The Stamp: a big wax seal on the ground. Who stands on it is stuck, only bosses are not.

const TEX := preload("res://assets/effects/fx_wax_seal.png")
var data: Dictionary = {}
var t := 0.0
var radius := 96.0


static func press(parent: Node, at: Vector2, p_data: Dictionary) -> void:
	var s := WaxSeal.new()
	s.data = p_data
	s.radius = p_data.seal_reach
	s.position = at.round()
	s.z_index = -1
	parent.add_child(s)


func _ready() -> void:
	Audio.play("slam")
	Audio.play("fire", 0.0)
	Burst.spawn(get_parent(), position, PaperFx.WAX, 34, 190.0, true)
	_blow(float(data.seal_damage))


func _blow(damage: float) -> void:
	for n: Node2D in get_tree().get_nodes_in_group("hittable"):
		var to := DeadFx.flat(n.global_position - global_position)
		if to.length() < radius + float(n.radius) * 0.5:
			n.take_hit(damage, Vector2.ZERO)


func _physics_process(delta: float) -> void:
	t += delta
	if t > float(data.seal_time):
		queue_free()
		return
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e.state != Enemy.State.DOWN and not e.is_boss() and DeadFx.flat(e.global_position - global_position).length() < radius:
			e.in_dark = true      # no vines around his feet, this is wax
			e.held = maxf(e.held, 0.2)
			if int(t * 60.0) % 24 == 0:
				Burst.spawn(get_parent(), e.position, PaperFx.WAX, 2, 40.0, true)
	queue_redraw()


func _draw() -> void:
	var a := clampf((float(data.seal_time) - t) / 0.4, 0.0, 1.0)
	var hot := clampf(1.0 - t / 0.6, 0.0, 1.0)
	var k := radius / 60.0 * (1.0 + 0.12 * clampf(1.0 - t / 0.12, 0.0, 1.0))
	draw_texture_rect(TEX, Rect2((Vector2(-63, -29) * k * Vector2(1, 1.32)).round(), (Vector2(126, 58) * k * Vector2(1, 1.32)).round()), false, Color(1.0 + hot * 0.9, 1.0 + hot * 0.7, 1.0 + hot * 0.4, a))
	for i in 10:
		var q := fmod(t * 0.7 + i * 0.1, 1.0)
		draw_rect(Rect2(Vector2(cos(i * 2.4) * radius * 0.7, sin(i * 2.4) * radius * 0.4 - q * 34.0).round(), Vector2(2, 2)), Color(PaperFx.HOT, (1.0 - q) * a))
