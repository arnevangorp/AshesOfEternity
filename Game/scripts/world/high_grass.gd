extends Node2D
## Grass that is high enough to hide in. Stealth asks if the player stands in it; it sways when somebody walks through.

const HALF := Vector2(37, 15)
var _t := randf() * 6.0
var _push := 0.0


func _ready() -> void:
	add_to_group("high_grass")


func covers(at: Vector2) -> bool:
	var d := at - global_position
	return absf(d.x) < HALF.x and d.y > -HALF.y - 10.0 and d.y < HALF.y + 5.0


## Somebody moves in here.
func rustle() -> void:
	_push = 1.0


func _process(delta: float) -> void:
	_t += delta
	_push = move_toward(_push, 0.0, delta * 1.6)
	skew = snappedf(sin(_t * 1.1) * 0.03 + sin(_t * 13.0) * 0.09 * _push, 0.015)
