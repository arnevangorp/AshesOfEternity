class_name SentinelShield
extends Node2D
## The light the Eternal Sentinel pulls around himself while his helpers stand.

var _t := 0.0


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	var grow := minf(1.0, _t * 3.0)
	var r := (74.0 + 2.0 * sin(_t * 4.0)) * grow
	draw_circle(Vector2.ZERO, r, Color(1.0, 0.9, 0.6, 0.13))
	for i in 40:
		var a := TAU * i / 40.0 + _t * 0.7
		var on := Vector2.from_angle(a) * r
		draw_rect(Rect2((on / 2.0).round() * 2.0, Vector2(4, 4) if i % 5 else Vector2(6, 6)), Color(1.0, 0.95, 0.74, 0.9 if i % 5 == 0 else 0.55))
