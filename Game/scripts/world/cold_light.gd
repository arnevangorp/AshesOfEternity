extends Sprite2D
## Bands of cold light that breathe around the stone knight. They go out when he steps down.

var _t := 0.0


func _process(delta: float) -> void:
	_t += delta
	var level := get_tree().current_scene as Level
	var awake := level != null and level.fight != null and level.fight.part >= BossFight.Part.SCENE
	modulate.a = move_toward(modulate.a, 0.0 if awake else 0.72 + 0.28 * sin(_t * 1.7), delta * 1.5)
	position.y = snappedf(position.y, 1.0)
	offset.y = -texture.get_height() / 2.0 + roundf(sin(_t * 1.1) * 1.5)
