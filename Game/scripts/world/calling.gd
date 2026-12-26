extends Node2D
## Small cold flames with fingers: Death beckons. They burn along a way that matters.

const TEX := preload("res://assets/effects/fx_calling.png")
const GLOW := preload("res://assets/effects/fx_glow.png")
## Only while the player carries this thing ("" = always) ...
@export var needs := ""
## ... and has not finished this place yet.
@export var until := ""
## ... and only as long as this thing was not found.
@export var gone_with := ""
var _t := randf() * 6.0
var _seen := 0.0


func _process(delta: float) -> void:
	_t += delta
	var on: bool = (needs == "" or needs in Game.progress.things) and (until == "" or not Game.is_done(until)) and gone_with not in Game.progress.things
	_seen = move_toward(_seen, 1.0 if on else 0.0, delta * 1.5)
	visible = _seen > 0.0
	if visible:
		queue_redraw()


func _draw() -> void:
	var up := Vector2(0, -18.0 + roundf(sin(_t * 1.6) * 2.0) * 2.0)
	var s := 1.6 + 0.12 * sin(_t * 3.1)
	draw_texture_rect(GLOW, Rect2(up - GLOW.get_size() * s / 2.0, GLOW.get_size() * s), false, Color(0.55, 0.5, 1.0, 0.42 * _seen))
	var w := TEX.get_width() / 6.0
	var h := float(TEX.get_height())
	draw_texture_rect_region(TEX, Rect2(up + Vector2(-w, -h - 6.0), Vector2(w, h) * 2.0), Rect2(int(_t * 7.0) % 6 * w, 0, w, h), Color(1, 1, 1, _seen))
