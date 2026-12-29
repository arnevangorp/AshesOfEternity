class_name SteadyCamera
extends Node
## Keeps the picture quiet. The world, the camera and the player are all drawn on whole pixels; rounded apart from each other they shake by one pixel against each other while you run.
## Here the picture is moved, right before it is drawn, so that the player stays on the same spot of the screen as long as the camera follows him, and the world stands still when the camera stands still.
## Also gives the place of the player between two steps of the physics (60 a second): on a faster screen he and the camera move in every picture.

var player: Player
var _last := Vector2.INF       # origin of the picture without rounding, one picture ago
var _was := Vector2.ZERO       # where the player was then
var _origin := Vector2.ZERO    # what is used
var _spot := Vector2.ZERO      # place of the player on the screen, whole pixels


func _init(p: Player) -> void:
	player = p


func _enter_tree() -> void:
	RenderingServer.frame_pre_draw.connect(_settle)


func _exit_tree() -> void:
	RenderingServer.frame_pre_draw.disconnect(_settle)


static func whole(v: Vector2) -> Vector2:
	return (v + Vector2(0.5, 0.5)).floor()


func _settle() -> void:
	if not is_instance_valid(player) or not player.is_inside_tree():
		return
	var view := get_viewport()
	var t := view.canvas_transform
	if t.x != Vector2.RIGHT or t.y != Vector2.DOWN:      # closer by, in a scene: that glides by itself
		_last = Vector2.INF
		return
	if get_tree().paused:
		if _last != Vector2.INF:
			t.origin = _origin
			view.canvas_transform = t
		return
	var at := player.smooth_position()
	var o := t.origin
	var now := whole(at)
	if _last == Vector2.INF or (o - _last).length() > 60.0:
		_origin = whole(o)
		_spot = _origin + now
	else:
		for i in 2:
			var cam := o[i] - _last[i]
			var him := at[i] - _was[i]
			if absf(him) > 0.05 and absf(cam + him) < absf(him) * 0.6:      # the camera goes with him: he keeps his spot
				var s := o[i] + at[i]
				if absf(s - _spot[i]) > 0.95:
					_spot[i] = _spot[i] + signf(s - _spot[i]) * floorf(absf(s - _spot[i]) + 0.05)
				_origin[i] = _spot[i] - now[i]
			else:      # the world keeps its place
				if absf(o[i] - _origin[i]) > 0.8:
					_origin[i] = floorf(o[i] + 0.5)
				_spot[i] = _origin[i] + now[i]
			if absf(_origin[i] - o[i]) > 2.0:
				_origin[i] = floorf(o[i] + 0.5)
				_spot[i] = _origin[i] + now[i]
	_last = o
	_was = at
	t.origin = _origin
	view.canvas_transform = t
