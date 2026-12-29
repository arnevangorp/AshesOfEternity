class_name FilmBars
extends Control
## Two dark bars and, when wanted, the name of a boss. For the short scenes inside a level.

const HIGH := 38.0

var _on := 0.0
var _want := 0.0
var _title := ""
var _sub := ""
var _show := 0.0      # seconds the name stays
var _line := ""
var _stay := 0.0      # the same for what somebody says


func _init() -> void:
	size = Vector2(640, 360)
	mouse_filter = Control.MOUSE_FILTER_IGNORE


func roll(on: bool) -> void:
	_want = 1.0 if on else 0.0


func title(text: String, sub: String, stay := 2.6) -> void:
	_title = text
	_sub = sub
	_show = stay


## One line in the lower bar, without a key press.
func say(text: String, stay: float) -> void:
	_line = text
	_stay = stay


func _process(delta: float) -> void:
	_stay = maxf(0.0, _stay - delta)
	_on = move_toward(_on, _want, delta * 2.6)
	_show = maxf(0.0, _show - delta)
	visible = _on > 0.0 or _show > 0.0
	queue_redraw()


func _draw() -> void:
	var h := roundf(HIGH * smoothstep(0.0, 1.0, _on))
	draw_rect(Rect2(0, 0, 640, h), Color("120e1c"))
	draw_rect(Rect2(0, 360 - h, 640, h), Color("120e1c"))
	if _stay > 0.0:
		var wide := UiKit.HEADING.get_string_size(_line, HORIZONTAL_ALIGNMENT_LEFT, -1, 20).x
		draw_string(UiKit.HEADING, Vector2(roundf(320.0 - wide / 2.0), 347), _line, HORIZONTAL_ALIGNMENT_LEFT, -1, 20, Color("f4e8dc", clampf(_stay * 3.0, 0.0, 1.0)))
	if _show <= 0.0:
		return
	var a := clampf(_show * 2.0, 0.0, 1.0)
	for row: Array in [[_title, UiKit.HEADING, 48, 262.0, UiKit.ACCENT], [_sub, UiKit.BODY, 16, 284.0, UiKit.INK]]:
		var w: float = row[1].get_string_size(row[0], HORIZONTAL_ALIGNMENT_LEFT, -1, row[2]).x
		var at := Vector2(roundf(320.0 - w / 2.0), row[3])
		draw_string_outline(row[1], at, row[0], HORIZONTAL_ALIGNMENT_LEFT, -1, row[2], 6, Color("120e1c", a))
		draw_string(row[1], at, row[0], HORIZONTAL_ALIGNMENT_LEFT, -1, row[2], Color(row[4], a))
