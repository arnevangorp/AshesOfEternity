extends StaticBody2D
## A wall of fire out of the pit, across the narrow part of the gallery. It is fed by the bucket: no bucket, no fire.

const TEX := preload("res://assets/effects/fx_groundfire.png")
const FLAMES := 5

var burning := true
var _t := 0.0
var _size := 1.0


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "Much too hot. The big bucket feeds this fire" if burning else ""


func interact(_room: Node) -> void:
	if burning:
		Audio.play("deny")


func switch_off(quiet: bool) -> void:
	burning = false
	$Shape.set_deferred("disabled", true)
	if quiet:
		_size = 0.0
	else:
		Audio.play("fire_hit")
		Burst.spawn(get_parent(), position + Vector2(0, -30), Color("a9a2b8"), 40, 90.0, true)


func _process(delta: float) -> void:
	_t += delta
	if not burning:
		_size = move_toward(_size, 0.0, delta * 1.6)
	queue_redraw()


func _draw() -> void:
	if _size <= 0.0:
		return
	var w := TEX.get_width() / 6
	var h := TEX.get_height()
	for i in FLAMES:
		var y := -58.0 + i * 14.0
		for side in 2:
			var f := (int(_t * 9.0) + i * 2 + side) % 4 if _size > 0.5 else 4 + int(_t * 9.0) % 2
			draw_texture_rect_region(TEX, Rect2(side * 26 - 13 - w + (i % 2) * 6, y - h * 2, w * 2, h * 2), Rect2(f * w, 0, w, h), Color(1, 1, 1, 0.94))
