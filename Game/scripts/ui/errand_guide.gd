class_name ErrandGuide
extends QuestArrow
## The missions after the King show no way. Only somebody who is waiting for you gets a gold mark, once you can see him.

var errands: Errands


func _draw() -> void:
	if errands == null or room.inside or room.finished or room.dialogue.visible:
		return
	var goal := errands.target()
	if goal == Vector2.INF:
		return
	var at := room.get_viewport().get_canvas_transform() * goal
	if INSET.grow(18.0).has_point(at):
		_mark(at)
