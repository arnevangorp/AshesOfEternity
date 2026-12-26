extends Node2D
## A bed of your own: you sleep until the morning and feel better.

@export var reach := 54.0


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "Sleep"


func interact(room: Node) -> void:
	var level := room as Level
	level.player.controls_enabled = false
	level.fade.close_on(level.player_screen_position, func() -> void:
		level.player.restore_all()
		await level.get_tree().create_timer(1.1, false).timeout
		Audio.play("heal", 0.0)
		level.fade.open_on(level.player_screen_position)
		level.player.controls_enabled = true
		level.show_dialogue("", ["You slept without a dream. The bed creaks as if it had missed somebody.", "You slept well. Outside a chicken thinks it is a rooster."].pick_random()))
