class_name QuestArrow
extends Control
## Shows the way: an arrow at the edge of the screen while the target is far, a small pointer above it when it is near.
## Also the mark above the person who has something to ask.

const DARK := Color("1b1628")
const GOLD := Color("f2c868")
const INSET := Rect2(34, 58, 572, 236)

var quest: Quest
var room: Level
var _t := 0.0


func _init() -> void:
	size = Vector2(640, 360)
	mouse_filter = Control.MOUSE_FILTER_IGNORE


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	if quest == null or room.inside or room.finished or room.dialogue.visible:
		return
	var view := room.get_viewport().get_canvas_transform()
	if quest.step == Quest.Step.MEET:
		_mark(view * quest.person.global_position)
		return
	var goal := quest.target()
	if goal == Vector2.INF:
		return
	var at := view * goal
	if INSET.grow(18.0).has_point(at):
		_pointer(at + Vector2(0, -74 if quest.step != Quest.Step.DONE else -58))
	else:
		var middle := INSET.get_center()
		var d := at - middle
		var k := minf(INSET.size.x / 2.0 / maxf(absf(d.x), 0.01), INSET.size.y / 2.0 / maxf(absf(d.y), 0.01))
		_arrow(middle + d * k, snappedf(d.angle(), PI / 8.0))


func _mark(at: Vector2) -> void:
	at = (at + Vector2(0, -78 - 2 * int(fmod(_t, 1.0) > 0.5))).round()
	draw_rect(Rect2(at + Vector2(-4, -2), Vector2(8, 18)), DARK)
	draw_rect(Rect2(at + Vector2(-2, 0), Vector2(4, 8)), GOLD)
	draw_rect(Rect2(at + Vector2(-2, 10), Vector2(4, 4)), GOLD)


func _pointer(at: Vector2) -> void:
	at = (at - Vector2(0, 3 * int(fmod(_t, 0.8) > 0.4))).round()
	for i in 6:
		draw_rect(Rect2(at + Vector2(-12 + i * 2, i * 2 - 2), Vector2(24 - i * 4, 6)), DARK)
	for i in 5:
		draw_rect(Rect2(at + Vector2(-10 + i * 2, i * 2), Vector2(20 - i * 4, 2)), GOLD)


func _arrow(at: Vector2, angle: float) -> void:
	var push := Vector2.from_angle(angle) * (3.0 * float(fmod(_t, 0.8) > 0.4))
	draw_set_transform((at + push).round(), angle)
	draw_colored_polygon(PackedVector2Array([Vector2(16, 0), Vector2(-2, -15), Vector2(-2, -7), Vector2(-16, -7), Vector2(-16, 7), Vector2(-2, 7), Vector2(-2, 15)]), DARK)
	draw_colored_polygon(PackedVector2Array([Vector2(12, 0), Vector2(1, -9), Vector2(1, -4), Vector2(-13, -4), Vector2(-13, 4), Vector2(1, 4), Vector2(1, 9)]), GOLD)
	draw_set_transform(Vector2.ZERO)
