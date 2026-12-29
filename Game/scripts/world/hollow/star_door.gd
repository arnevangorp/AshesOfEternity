class_name StarDoor
extends Node2D
## A door of light in the cosmos: walk into it and you stand on the long road again.

signal used

var _t := 0.0
var _done := false


func _ready() -> void:
	Audio.play("shrine", 0.0)


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()
	var you: Player = get_tree().get_first_node_in_group("player")
	if not _done and _t > 1.0 and you and you.controls_enabled and you.position.distance_to(position) < 26.0:
		_done = true
		used.emit()


func _draw() -> void:
	var k := clampf(_t / 0.8, 0.0, 1.0)
	PixelShapes.disc(self, Vector2.ZERO, 40.0 * k, Color(0.8, 0.6, 1.0, 0.25))
	PixelShapes.ring(self, Vector2.ZERO, 40.0 * k + 2.0 * sin(_t * 3.0), Color("f4dcff"), 2.0)
	for b: Array in [[24.0, 0.16], [17.0, 0.26], [9.0, 0.6], [4.0, 0.95]]:
		var w: float = roundf((b[0] + 1.5 * sin(_t * 5.0 + b[0])) * k)
		draw_rect(Rect2(-w, -150.0 * k, w * 2.0, 150.0 * k), Color(0.92, 0.82, 1.0, b[1]))
	for i in 12:
		var y := fmod(_t * 40.0 + i * 17.0, 140.0)
		draw_rect(Rect2(roundf(sin(i * 2.4 + _t) * 26.0), -roundf(y), 2, 2), Color(1, 1, 1, k * (1.0 - y / 140.0)))
