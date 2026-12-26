class_name IrisFade
extends Control
## The round curtain that opens and closes around the player, drawn in whole pixels.

var _radius := 0.0
var _center := Callable()


func _ready() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE
	process_mode = Node.PROCESS_MODE_ALWAYS
	show()


func open_on(center: Callable) -> void:
	_center = center
	_radius = 0.0
	show()
	var t := create_tween()
	t.tween_interval(0.12)
	t.tween_method(_set_radius, 0.0, 760.0, 0.75).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	t.tween_callback(hide)


func close_on(center: Callable, then: Callable) -> void:
	_center = center
	show()
	var t := create_tween()
	t.tween_method(_set_radius, 460.0, 34.0, 0.45).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
	t.tween_interval(0.18)
	t.tween_method(_set_radius, 34.0, 0.0, 0.16)
	t.tween_interval(0.12)
	t.tween_callback(then)


func _set_radius(r: float) -> void:
	_radius = r
	queue_redraw()


func _draw() -> void:
	var c: Vector2 = _center.call() if _center.is_valid() else Vector2(320, 180)
	c = c.round()
	const INK := Color("16121f")
	for y in range(0, 360, 2):
		var dy := y - c.y
		var half := sqrt(maxf(0.0, _radius * _radius - dy * dy))
		half = roundf(half / 2.0) * 2.0
		if half <= 0.0:
			draw_rect(Rect2(0, y, 640, 2), INK)
		else:
			draw_rect(Rect2(0, y, maxf(0.0, c.x - half), 2), INK)
			draw_rect(Rect2(c.x + half, y, maxf(0.0, 640.0 - c.x - half), 2), INK)
