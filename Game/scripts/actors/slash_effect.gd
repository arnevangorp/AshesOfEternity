class_name SlashEffect
extends Node2D
## Crescent sweep drawn pixel by pixel. sweep +1 = clockwise. Every weapon has its own: colours, how thick, and "thrust" for a spear.

const LIFE := 0.17
const COLORS := {
	"steel": [Color("fbf6ff"), Color("cdbfe2"), Color("8b78b0")],
	"moss": [Color("f4ffd9"), Color("a9d68a"), Color("4f8f63")],
	"light": [Color("fffdf0"), Color("ffdf9a"), Color("c08a3a")],
	"star": [Color("fdf4ff"), Color("b98cff"), Color("5a36b8")],
	"iron": [Color("fff4e4"), Color("dcc0b4"), Color("93707f")],
	"fire": [Color("fff2c0"), Color("ffa03c"), Color("c23c28")],
	"ash": [Color("f7f4fa"), Color("a79bb8"), Color("5a4d70")],
}
var thick := 7.0
var thrust := false
var life := LIFE
var _colors: Array = COLORS.steel
var _angle := 0.0
var _arc := 2.0
var _reach := 40.0
var _sweep := 1.0
var _t := 0.0


func setup(angle: float, arc: float, reach: float, sweep: float, look := "steel") -> void:
	_angle = angle
	_arc = arc
	_reach = reach
	_sweep = sweep
	_colors = COLORS.get(look, COLORS.steel)


func _process(delta: float) -> void:
	_t += delta
	if _t >= life:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var k := clampf(_t / life, 0.0, 1.0)
	if thrust:
		_draw_thrust(k)
		return
	var head := lerpf(0.15, 1.0, minf(1.0, k * 1.9))
	var tail := maxf(0.0, k * 1.35 - 0.35)
	var squash := 0.78
	var seen := {}
	var n := int(_reach * 3.2)
	for i in n:
		var u := lerpf(tail, head, float(i) / n)
		var a := _angle + (u - 0.5) * _arc * _sweep
		var body := sin(PI * clampf((u - tail) / maxf(0.01, head - tail), 0.0, 1.0))
		var wide := thick * body * (1.0 - k * 0.6)
		for r in int(wide) + 1:
			var p := (Vector2(cos(a), sin(a) * squash) * (_reach - r)).round()
			if seen.has(p):
				continue
			seen[p] = true
			var c: Color = _colors[0] if r < wide * 0.35 else _colors[1] if r < wide * 0.7 else _colors[2]
			c.a = 0.95 - k * 0.5
			draw_rect(Rect2(p, Vector2.ONE), c)
		# a thin second line runs along, further in
		if thick > 8.0 and i % 5 < 3:
			var p := (Vector2(cos(a), sin(a) * squash) * (_reach - thick - 5.0)).round()
			if not seen.has(p):
				seen[p] = true
				draw_rect(Rect2(p, Vector2.ONE), Color(_colors[1], (0.7 - k * 0.6) * body))


func _draw_thrust(k: float) -> void:
	var way := Vector2.from_angle(_angle)
	var across := way.orthogonal()
	var from := lerpf(6.0, _reach * 0.7, k)
	var to := lerpf(_reach * 0.55, _reach, minf(1.0, k * 2.4))
	for i in int(maxf(0.0, to - from)):
		var u := i / maxf(1.0, to - from)
		var w := int(thick * 0.45 * sin(PI * minf(1.0, u * 0.55 + 0.45)) * (1.0 - k))
		for j in range(-w, w + 1):
			var c: Color = _colors[0] if absi(j) <= w / 3 else _colors[1]
			draw_rect(Rect2((way * (from + i) + across * j).round(), Vector2.ONE), Color(c, 0.9 - k * 0.6))
	# the air opens around the point
	var r := 3.0 + 9.0 * k
	for i in 26:
		var a := TAU * i / 26.0
		draw_rect(Rect2((way * (_reach * 0.86) + way * cos(a) * r * 0.4 + across * sin(a) * r).round(), Vector2.ONE), Color(_colors[1], 0.9 * (1.0 - k)))
