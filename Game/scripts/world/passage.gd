extends Node2D
## A hole in the rock inside one level: walk up into it and you stand at the other end.

@export var to: NodePath
## Where you look when you come out.
@export var look := Vector2.DOWN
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
	if absf(d.x) < 40.0 and d.y > -16.0 and d.y < 10.0 and Input.is_action_pressed("move_up"):
		_wait = 1.5
		level.go_through(get_node(to).position, look)
