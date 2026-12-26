extends Sprite2D
## A thin layer of mist above the forest: drifts slowly to and fro and breathes.

@export var speed := 5.0
@onready var _home := position
@onready var _alpha := modulate.a
var _t := randf() * 20.0


func _process(delta: float) -> void:
	_t += delta
	position.x = _home.x + roundf(sin(_t * 0.02 * speed) * 45.0) * 2.0
	modulate.a = _alpha * (0.8 + 0.2 * sin(_t * 0.4))
