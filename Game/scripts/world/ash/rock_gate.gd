extends StaticBody2D
## Rocks that lie across the road. Behind them the island goes on, but not today: the level behind this one is not there yet.

var is_open := false
var reach := 84.0


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "The rocks are still too hot to climb over."


func interact(_room: Node) -> void:
	Audio.play("deny")


func open() -> void:
	pass
