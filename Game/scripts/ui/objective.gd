class_name Objective
extends Control
## The goal of the level: slides in at the top, stays a few seconds and leaves the screen free again.

var _text := ""
var _done := false
var _time := 99.0
var _stay := 7.0


func _init() -> void:
	mouse_filter = Control.MOUSE_FILTER_IGNORE


func announce(text: String, done := false, stay := 7.0) -> void:
	_text = text
	_done = done
	_time = 0.0
	_stay = stay


func _process(delta: float) -> void:
	_time += delta
	queue_redraw()


func _draw() -> void:
	if _text == "" or _time > _stay + 0.5:
		return
	var k := minf(clampf(_time / 0.35, 0.0, 1.0), clampf((_stay + 0.5 - _time) / 0.5, 0.0, 1.0))
	var lines := lines_of(_text)
	var w := 0.0
	for l in lines:
		w = maxf(w, UiKit.BODY.get_string_size(l, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x + 34.0)
	var h := 6.0 + 16.0 * lines.size()
	var at := Vector2(roundf(632.0 - w * k), 10)
	draw_rect(Rect2(at, Vector2(w, h)), Color("1e182a"))
	draw_rect(Rect2(at + Vector2(1, 1), Vector2(w - 2, h - 2)), Color("d9b06a"))
	draw_rect(Rect2(at + Vector2(2, 2), Vector2(w - 4, h - 4)), Color("33273f"))
	var c := at + Vector2(12, 11)
	for i in 4:
		draw_rect(Rect2(c + Vector2(-i, -3 + i), Vector2(i * 2 + 1, 1)), Color("9fe0b0") if _done else Color("f2c868"))
		draw_rect(Rect2(c + Vector2(-i, 3 - i), Vector2(i * 2 + 1, 1)), Color("6fb488") if _done else Color("c8963c"))
	for i in lines.size():
		draw_string(UiKit.BODY, at + Vector2(23, 15 + i * 16), lines[i], HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color("fff0cf"))


## Long lines (the riddles) are written in two.
static func lines_of(text: String) -> PackedStringArray:
	if text.length() <= 58:
		return [text]
	var cut := text.rfind(" ", int(text.length() * 0.58))
	return [text.left(cut), text.substr(cut + 1)]
