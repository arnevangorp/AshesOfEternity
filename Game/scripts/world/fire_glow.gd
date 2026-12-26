extends Node2D
## Flickering light and sparks for a painted fire.

const GLOW := preload("res://assets/effects/fx_glow.png")
var _t := randf() * 9.0
var _spark := 0.0


func _ready() -> void:
	material = CanvasItemMaterial.new()
	material.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD


func _process(delta: float) -> void:
	_t += delta
	_spark -= delta
	if _spark <= 0.0:
		_spark = randf_range(0.25, 0.6)
		Burst.spawn(self, Vector2(randf_range(-5, 5), 0), Color("ffb45c"), 2, 16.0, true)
	queue_redraw()


func _draw() -> void:
	var s := 3.0 + 0.18 * sin(_t * 9.0) + 0.12 * sin(_t * 23.0)
	var size := GLOW.get_size() * s
	draw_texture_rect(GLOW, Rect2(-size / 2, size), false, Color(0.95, 0.5, 0.22, 0.34 + 0.05 * sin(_t * 13.0)))
