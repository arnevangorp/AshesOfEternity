extends Node2D
## Door of a house. Walk up into it to go in. The room is a scene of its own, see scenes/world/houses.

@export var room: PackedScene
@export var title := ""
var _wait := 0.0


func _process(delta: float) -> void:
	_wait = maxf(0.0, _wait - delta)
	var level := get_tree().current_scene as Level
	if level == null or level.inside or _wait > 0.0:
		return
	var p := level.player
	if p.state != Player.State.MOVE or not p.controls_enabled:
		return
	var d := p.position - position
	if absf(d.x) < 15.0 and d.y > -14.0 and d.y < 11.0 and Input.is_action_pressed("move_up"):
		_wait = 1.0
		level.enter_house(self)
