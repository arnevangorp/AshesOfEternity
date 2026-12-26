extends Node2D
## Smoke from a chimney.

var _wait := 0.0


func _process(delta: float) -> void:
	_wait -= delta
	if _wait <= 0.0:
		_wait = 0.35
		Burst.spawn(self, Vector2.ZERO, Color("a9a2b8"), 3, 14.0, true)
