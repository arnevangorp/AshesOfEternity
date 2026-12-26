class_name LightBeam
extends Node2D
## A pillar of light out of the ceiling, something comes down in it.

var _t := 0.0


func _process(delta: float) -> void:
	_t += delta
	if _t > 2.2:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var a := clampf(_t * 2.5, 0.0, 1.0) * clampf((2.2 - _t) * 1.4, 0.0, 1.0)
	for i in 4:
		var w := roundf((46.0 - i * 11.0) * (0.4 + 0.6 * a))
		draw_rect(Rect2(-w, -420, w * 2.0, 420), Color(1.0, 0.93, 0.66, 0.16 * a))
	for i in 3:
		PixelShapes.ring(self, Vector2.ZERO, fmod(_t * 70.0 + i * 24.0, 72.0), Color(1.0, 0.9, 0.6, 0.5 * a), 2.0)
	for i in 14:
		var y := -fmod(_t * 90.0 + i * 53.0, 380.0)
		draw_rect(Rect2(Vector2(sin(i * 2.4 + _t) * 34.0, y).round(), Vector2(2, 2)), Color(1.0, 0.96, 0.8, a))
