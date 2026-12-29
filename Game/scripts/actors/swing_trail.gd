class_name SwingTrail
extends Node2D
## The streak behind a weapon. It is drawn from where the weapon really was in the last moments, so it always lies on the path of the blade:
## wide at the blade, thin at the tail, in three flat colours.

const LIFE := 0.10
var colors: Array = SlashEffect.COLORS.steel
var width := 0.5              # part of the weapon that leaves a streak
var _was: Array = []          # [hand, angle, length, time]
var _t := 0.0


func add(hand: Vector2, angle: float, length: float) -> void:
	if not _was.is_empty():      # in between, or a fast blow shows corners
		var last: Array = _was.back()
		var turn := wrapf(angle - last[1], -PI, PI)
		var n := int(absf(turn) / 0.09)
		for i in range(1, n):
			var k := float(i) / n
			_was.append([(last[0] as Vector2).lerp(hand, k), last[1] + turn * k, lerpf(last[2], length, k), lerpf(last[3], _t, k)])
		angle = last[1] + turn
	_was.append([hand, angle, length, _t])


func _process(delta: float) -> void:
	_t += delta
	while not _was.is_empty() and _t - float(_was[0][3]) > LIFE:
		_was.pop_front()
	if _was.size() < 2 and _t > LIFE:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var n := _was.size()
	if n < 3:
		return
	for band in 3:
		var from: float = [1.0, 0.62, 0.3][band]       # how deep this colour reaches: dark first, light on the edge
		var outer := PackedVector2Array()
		var inner := PackedVector2Array()
		for i in n:
			var w: Array = _was[i]
			var u := float(i) / (n - 1)
			var way := Vector2.from_angle(w[1])
			outer.append((w[0] + way * (float(w[2]) + 1.0)).round())
			inner.append((w[0] + way * (float(w[2]) + 1.0 - float(w[2]) * width * pow(u, 0.7) * from - 0.6)).round())
		var c: Color = colors[2 - band]
		c.a = [0.55, 0.75, 0.95][band]
		for i in n - 1:
			for tri: Array in [[outer[i], outer[i + 1], inner[i + 1]], [outer[i], inner[i + 1], inner[i]]]:
				if absf((tri[1] - tri[0]).cross(tri[2] - tri[0])) > 0.9:
					draw_colored_polygon(PackedVector2Array(tri), c)
