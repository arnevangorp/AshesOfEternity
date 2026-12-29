class_name AshFoe
extends Ogre
## Shared by everybody who lives on the volcano: the ogre brain, but their legs move as fast as they really go.

var _side := 1.0


func _ready() -> void:
	super()
	_side = 1.0 if randf() < 0.5 else -1.0


func walk_toward(dir: Vector2, speed_scale := 1.0) -> void:
	super(dir, speed_scale)
	visual.speed_scale = clampf(absf(speed_scale), 0.45, 1.3)


func _finish() -> void:
	visual.speed_scale = 1.0
	super()


## Steps around you, now and then to the other side. `far` = the distance he likes.
func circle(dist: float, far: float, delta: float, speed_scale := 1.0) -> void:
	if randf() < delta * 0.45 or is_on_wall():
		_side = -_side
	walk_toward((_dir.orthogonal() * _side + _dir * clampf((dist - far) / 50.0, -1.0, 1.0)).normalized(), speed_scale)
