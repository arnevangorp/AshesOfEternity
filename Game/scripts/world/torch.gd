extends Node2D
## Fire for decoration.

var _t := randf() * 5.0


func _process(delta: float) -> void:
	_t += delta
	$Flame.frame = int(_t * 9.0) % 6
	$Glow.modulate.a = 0.5 + 0.07 * sin(_t * 8.0)
