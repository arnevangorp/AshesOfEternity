extends Node2D
## Door of a house. Walk up into it to go in. The room is a scene of its own, see scenes/world/houses.

@export var room: PackedScene
@export var title := ""
## The house stays shut until this step of the missions after the King (see Errands). -1 = always open.
@export var opens_at := -1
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
		if opens_at >= 0 and (not Errands.is_on() or Errands.step() < opens_at):
			_wait = 4.0
			Audio.play("deny")
			Errands.row()
			level.goal.announce(Errands.words.locked_king if Errands.is_on() else Errands.words.locked, false, 5.0)
			return
		level.enter_house(self)
