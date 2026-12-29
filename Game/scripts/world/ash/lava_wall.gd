extends StaticBody2D
## Fire that jumps out of the ground across the way into Sylval's hall. Works like the bars of the other arenas: set_shut().

const TEX := preload("res://assets/effects/fx_groundfire.png")

@export var wide := 180.0
var is_shut := false
var _t := 0.0
var _size := 0.0
@onready var shape: CollisionShape2D = $Shape


func set_shut(on: bool, at_once := false) -> void:
	if on == is_shut and not at_once:
		return
	is_shut = on
	shape.set_deferred("disabled", not on)
	if at_once:
		_size = 1.0 if on else 0.0
	else:
		Audio.play("fire" if on else "fire_hit")
		Burst.spawn(get_parent(), position, Color("ff9a3c") if on else Color("a9a2b8"), 30, 100.0, true)


func _process(delta: float) -> void:
	_t += delta
	_size = move_toward(_size, 1.0 if is_shut else 0.0, delta * 3.0)
	queue_redraw()


func _draw() -> void:
	if _size <= 0.0:
		return
	var w := TEX.get_width() / 6
	var h := TEX.get_height()
	var n := int(wide / 18.0)
	for row in 2:
		for i in n:
			var f := (int(_t * 10.0) + i * 3 + row * 2) % 4 if _size > 0.6 else 4 + int(_t * 9.0) % 2
			var x := -wide / 2.0 + (i + 0.5 + row * 0.5) * wide / n
			draw_texture_rect_region(TEX, Rect2(roundf(x - w), row * 10 - 8 - h * 2, w * 2, h * 2), Rect2(f * w, 0, w, h))
