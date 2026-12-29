extends Node2D
## Evening light that falls through the roof of a cave, with dust in it. The material adds it to what lies below.

const TALL := 330.0
var _t := 0.0


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	for i in 4:
		var wide := 178.0 - i * 40.0
		var a := (0.026 + 0.007 * sin(_t * 0.8 + i * 1.7)) * (1.0 + i * 0.25)
		draw_polygon(PackedVector2Array([Vector2(66 - wide * 0.16, -TALL), Vector2(66 + wide * 0.16, -TALL), Vector2(wide, 0), Vector2(wide * 0.6, 44), Vector2(-wide * 0.6, 44), Vector2(-wide, 0)]), PackedColorArray([Color(1.0, 0.86, 0.66, a * 1.7), Color(1.0, 0.86, 0.66, a * 1.7), Color(1.0, 0.8, 0.6, a * 0.5), Color(1.0, 0.8, 0.6, 0.0), Color(1.0, 0.8, 0.6, 0.0), Color(1.0, 0.8, 0.6, a * 0.5)]))
	for i in 34:
		var k := fmod(i * 0.137 + _t * (0.020 + 0.012 * (i % 3)), 1.0)
		var y := -TALL * (1.0 - k) + 20.0
		var x := lerpf(66.0, 0.0, k) + sin(i * 2.4 + _t * 0.5) * lerpf(20.0, 150.0, k)
		draw_rect(Rect2(Vector2(x, y).round(), Vector2(2, 2)), Color(1.0, 0.9, 0.7, 0.55 * sin(k * PI)))
