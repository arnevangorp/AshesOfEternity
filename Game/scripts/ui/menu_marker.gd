extends Node2D
## Small arrow beside the focused menu entry, like the concept.

var _t := 0.0


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	var f := get_viewport().gui_get_focus_owner()
	if not f is Button or f.get_parent().name != "Items":
		return
	var at: Vector2 = (f as Control).global_position + Vector2(-9.0 + roundf(sin(_t * 4.0)), roundf(f.size.y / 2.0))
	for x in 8:
		var h := 5 - int(x * 0.65)
		draw_rect(Rect2(at + Vector2(x, -h), Vector2(1, h * 2 + 1)), Color("f4eefb") if x < 6 else Color("c6b6dc"))
