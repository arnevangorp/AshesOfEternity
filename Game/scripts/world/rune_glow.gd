extends Node2D
## Cold light of old runes, slowly brighter and darker.

const GLOW := preload("res://assets/effects/fx_glow.png")
var _t := 0.0


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	draw_texture(GLOW, -GLOW.get_size() / 2.0, Color(0.5, 0.86, 0.82, 0.22 + 0.10 * sin(_t * 1.5)))
