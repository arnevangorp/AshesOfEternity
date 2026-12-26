class_name SlashEffect
extends Node2D
## Crescent sweep drawn pixel by pixel. sweep +1 = clockwise.

const LIFE := 0.17
var _angle := 0.0
var _arc := 2.0
var _reach := 40.0
var _sweep := 1.0
var _t := 0.0


func setup(angle: float, arc: float, reach: float, sweep: float) -> void:
	_angle = angle
	_arc = arc
	_reach = reach
	_sweep = sweep


func _process(delta: float) -> void:
	_t += delta
	if _t >= LIFE:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var k := _t / LIFE
	var head := lerpf(0.15, 1.0, minf(1.0, k * 1.9))
	var tail := maxf(0.0, k * 1.35 - 0.35)
	var squash := 0.78
	var seen := {}
	var n := int(_reach * 3.2)
	for i in n:
		var u := lerpf(tail, head, float(i) / n)
		var a := _angle + (u - 0.5) * _arc * _sweep
		var body := sin(PI * clampf((u - tail) / maxf(0.01, head - tail), 0.0, 1.0))
		var thick := 7.0 * body * (1.0 - k * 0.6)
		for r in int(thick) + 1:
			var p := (Vector2(cos(a), sin(a) * squash) * (_reach - r)).round()
			if seen.has(p):
				continue
			seen[p] = true
			var c := Color("fbf6ff") if r < thick * 0.35 else Color("cdbfe2") if r < thick * 0.7 else Color("8b78b0")
			c.a = 0.95 - k * 0.5
			draw_rect(Rect2(p, Vector2.ONE), c)
