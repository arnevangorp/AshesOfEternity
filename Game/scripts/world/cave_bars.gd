extends Grille
## Timber bars in front of the gold cave. The key opens them, see Quest (key_item, opens).


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "The cave is barred" if is_shut else ""


func interact(_room: Node) -> void:
	Audio.play("deny")
