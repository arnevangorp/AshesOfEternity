extends Node2D
## Drifting petals and motes in front of a background. Pure pixels, no textures.

@export var count := 26
@export var area := Vector2(640, 360)
@export var colors: PackedColorArray = [Color("efe6fa"), Color("c9b6e4"), Color("d98aa8")]
var _p: Array = []


func _ready() -> void:
	for i in count:
		_p.append([Vector2(randf() * area.x, randf() * area.y), randf_range(8, 22), randf() * TAU, randi() % colors.size(), randi_range(1, 3)])


func _process(delta: float) -> void:
	for q in _p:
		q[2] += delta * 1.3
		q[0] += Vector2(q[1] * 1.3 + sin(q[2]) * 8.0, q[1] * 0.6 + cos(q[2] * 0.7) * 4.0) * delta
		if q[0].x > area.x + 4 or q[0].y > area.y + 4:
			q[0] = Vector2(randf_range(-60, area.x * 0.8), -4) if randf() < 0.6 else Vector2(-4, randf() * area.y)
	queue_redraw()


func _draw() -> void:
	for q in _p:
		var w: int = q[4] if sin(q[2]) > -0.3 else 1
		draw_rect(Rect2(q[0].round(), Vector2(w, 1 if q[4] < 3 else 2)), Color(colors[q[3]], 0.55 + 0.35 * sin(q[2] * 0.8)))
