class_name SpokenLine
extends Control
## One line that Dray says while the fight goes on, under the top edge of the screen. The game does not stop for it.

var _text := ""
var _t := 0.0
var _long := 0.0


func _init() -> void:
	size = Vector2(640, 360)
	mouse_filter = Control.MOUSE_FILTER_IGNORE


func say(text: String) -> void:
	_text = text
	_t = 0.0
	_long = 2.6 + text.length() * 0.045


func _process(delta: float) -> void:
	_t += delta
	visible = _t < _long
	queue_redraw()


func _draw() -> void:
	if _text == "":
		return
	var shown := _text.substr(0, int(_t * 42.0))
	var w := UiKit.BODY.get_string_size(_text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x
	var at := Vector2(roundf(330.0 - w / 2.0), 318)
	var a := clampf((_long - _t) * 3.0, 0.0, 1.0)
	draw_string_outline(UiKit.BODY, at, shown, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, 6, Color(0.07, 0.05, 0.12, a))
	draw_string(UiKit.BODY, at, shown, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color(0.88, 0.78, 1.0, a))
