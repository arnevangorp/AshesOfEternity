class_name Burst
extends Node2D
## A handful of square pixels thrown outward (or rising, for potions).

var _bits: Array = []
var _color := Color.WHITE
var _t := 0.0
var _rise := false


static func spawn(parent: Node, at: Vector2, color: Color, count := 10, speed := 70.0, rise := false) -> void:
	var b := Burst.new()
	b.position = at
	b._color = color
	b._rise = rise
	b.z_index = 5
	for i in count:
		var a := randf() * TAU
		b._bits.append([Vector2.from_angle(a) * randf_range(0, 6), Vector2.from_angle(a) * randf_range(0.3, 1.0) * speed, randi_range(1, 2), randf_range(0.25, 0.6)])
	parent.add_child(b)


func _process(delta: float) -> void:
	_t += delta
	var alive := false
	for b in _bits:
		if _rise:
			b[1] = Vector2(b[1].x * 0.94, move_toward(b[1].y, -34.0, 160.0 * delta))
		else:
			b[1] *= 0.93
		b[0] += b[1] * delta
		alive = alive or _t < b[3]
	if not alive:
		queue_free()
	queue_redraw()


func _draw() -> void:
	for b in _bits:
		if _t < b[3]:
			draw_rect(Rect2(b[0].round(), Vector2(b[2], b[2])), _color.lightened(0.45 * (1.0 - _t / b[3])))
