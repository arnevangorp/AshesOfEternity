extends Node2D
## Hands that come up out of the ground across the stairs of the Forgotten Landing, as long as The Unclaimed stands. Works like the bars of the other arenas: set_shut().

const WIDE := 168.0
var is_shut := false
var _t := 0.0
var _up := 0.0


func set_shut(on: bool, at_once := false) -> void:
	is_shut = on
	$Block/Shape.set_deferred("disabled", not on)
	if at_once:
		_up = 1.0 if on else 0.0
	else:
		Audio.play("dig" if on else "souls")


func _process(delta: float) -> void:
	_t += delta
	_up = move_toward(_up, 1.0 if is_shut else 0.0, delta * 2.0)
	queue_redraw()


func _draw() -> void:
	if _up <= 0.0:
		return
	for row in 2:
		for i in 8:
			var x := -WIDE / 2.0 + 10.0 + i * 21.0 + row * 9.0
			var y := -8.0 + row * 12.0
			DeadFx.black(self, Vector2(x, y), 14.0 * _up, _t, DeadFx.EDGE, 1.0, float(i))
		for i in 8:
			DeadFx.hand(self, Vector2(-WIDE / 2.0 + 10.0 + i * 21.0 + row * 9.0, -8.0 + row * 12.0), i + row, _t + i * 0.37, clampf(_up * 1.6 - i * 0.07, 0.0, 1.0))
