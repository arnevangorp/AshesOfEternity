extends Node2D
## The dark cave behind the lilies: the way back. After the fight it ends the place, before that you just leave.

var is_open := false
var reach := 60.0


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "Go back to the camp"


func open() -> void:
	is_open = true


func interact(room: Node) -> void:
	var level := room as Level
	Audio.play("ui_select")
	if is_open:
		level.finish()
	else:
		level.travel("res://scenes/world/level_5.tscn", "BoatSpot")
