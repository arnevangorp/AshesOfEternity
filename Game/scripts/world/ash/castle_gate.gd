extends "res://scripts/world/village_gate.gd"
## The gate of the King of the Volcano: bars in front of a burning light. Nobody has to be beaten for it: it goes up when you come close.

const NEAR := 330.0


func _process(delta: float) -> void:
	super(delta)
	var level := get_tree().current_scene as Level
	if is_open or level == null or level.player == null:
		return
	if level.player.position.distance_to(position) < NEAR and level.player.controls_enabled:
		level.open_exit()


func prompt() -> String:
	return ""


func open() -> void:
	if is_open:
		return
	is_open = true
	Audio.play("chain")
	door.set_deferred("disabled", true)
	for f in range(1, sprite.hframes):
		sprite.frame = f
		await get_tree().create_timer(0.14).timeout
	Audio.play("slam")
