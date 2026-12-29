extends StaticBody2D
## A curtain of violet light across the way into an arena. Works like the bars and fires of the other arenas: set_shut().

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
		Audio.play("shrine" if on else "souls")
		Burst.spawn(get_parent(), position, Color("b070ee"), 30, 100.0, true)


func _process(delta: float) -> void:
	_t += delta
	_size = move_toward(_size, 1.0 if is_shut else 0.0, delta * 3.0)
	queue_redraw()


func _draw() -> void:
	if _size <= 0.0:
		return
	var n := int(wide / 6.0)
	for i in n:
		var x := -wide / 2.0 + i * 6.0
		var k := 0.62 + 0.38 * sin(i * 0.9 + _t * 5.0) * sin(i * 0.37 - _t * 2.3)
		var h := roundf(78.0 * _size * k / 2.0) * 2.0
		draw_rect(Rect2(roundf(x), -h, 6, h), Color(0.42, 0.18, 0.78, 0.30))
		draw_rect(Rect2(roundf(x) + 2.0, -h * 0.8, 2, h * 0.8), Color(0.78, 0.52, 1.0, 0.55))
		draw_rect(Rect2(roundf(x), -h, 6, 2), Color(0.95, 0.85, 1.0, 0.9))
	draw_rect(Rect2(-wide / 2.0, -2, wide, 4), Color(0.9, 0.78, 1.0, 0.8 * _size))
