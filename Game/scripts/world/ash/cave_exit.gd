extends Node2D
## The pool under the lavafall in the wanderer's cave: the way up to the bridge. Belongs to the level like every gate.

var reach := 44.0


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "Climb up through the lavafall"


func open() -> void:
	pass


func interact(room: Node) -> void:
	(room as Level).wanderer.climb_out()
