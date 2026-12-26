extends Control
## "[E] Talk" line above the potion slots.

const Help := preload("res://scripts/ui/controls_help.gd")
var _key := ""
var _text := ""


func show_action(action: String, text: String) -> void:
	_key = Game.key_name(action)
	_text = text
	queue_redraw()


func _draw() -> void:
	var tw := UiKit.BODY.get_string_size(_text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x
	var x := roundf((size.x - tw - 16.0) / 2.0)
	draw_rect(Rect2(x - 6, 0, tw + 28, 17), Color(0.106, 0.086, 0.157, 0.85))
	x = Help.draw_key(self, Vector2(x, 4), _key) + 5.0
	draw_string(UiKit.BODY, Vector2(x, 13), _text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, UiKit.INK)
