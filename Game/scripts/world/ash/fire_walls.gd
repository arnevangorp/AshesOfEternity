extends Node2D
## All the ways into the hall of the Magma Knight are shut at the same moment: passes set_shut() on to the fires that are its children.


func set_shut(on: bool, at_once := false) -> void:
	for wall: Node in get_children():
		if wall.has_method("set_shut"):      # sparks also lie here for a moment
			wall.set_shut(on, at_once)
