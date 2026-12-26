class_name Travel
extends Node2D
## A way to another place that is not the next one of the story: the boat, the golden door, the cave behind the lilies.
## The place you leave stays as it is, see Level.travel().

## Thing the player needs for it ("" = nothing), see Game.progress.things.
@export var needs := ""
@export var label := ""
## What the prompt says, and what you read, as long as the thing is missing.
@export var shut_label := ""
@export_multiline var shut_text := ""
@export_file("*.tscn") var to := ""
## Name of the marker in the World of the other place.
@export var arrive := ""
@export var reach := 48.0
@export var sound := "unlock"


func _ready() -> void:
	add_to_group("interactable")


func is_open() -> bool:
	return needs == "" or needs in Game.progress.things


func prompt() -> String:
	return label if is_open() else shut_label


func interact(room: Node) -> void:
	if not is_open():
		Audio.play("deny")
		room.show_dialogue("", shut_text)
		return
	Audio.play(sound)
	Burst.spawn(get_parent(), position + Vector2(0, -40), Color("c8c0ff"), 26, 90.0, true)
	(room as Level).travel(to, arrive)
