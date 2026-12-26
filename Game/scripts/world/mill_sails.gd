extends Sprite2D
## The turning sails of the old mill.

@export var speed := 3.5
var _t := 0.0


func _process(delta: float) -> void:
	_t += delta * speed
	frame = int(_t) % hframes
