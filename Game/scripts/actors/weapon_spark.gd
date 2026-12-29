class_name WeaponSpark
extends Node2D
## Small things that come loose from a weapon during a blow: "leaf", "star", "ash", "ember", "spark".

const LOOK := {
	"leaf": {"colors": [Color("b8d67a"), Color("6fae5a"), Color("3f7a52")], "life": 0.9, "fall": 26.0, "sway": 26.0},
	"light": {"colors": [Color("fffdf0"), Color("ffe6ac"), Color("e0b060")], "life": 0.8, "fall": -14.0, "sway": 8.0},
	"star": {"colors": [Color("f6eaff"), Color("c79bff"), Color("7b4fd0")], "life": 0.7, "fall": -8.0, "sway": 6.0},
	"ash": {"colors": [Color("efe9f5"), Color("b3a8c4"), Color("766b8c")], "life": 0.8, "fall": -20.0, "sway": 16.0},
	"ember": {"colors": [Color("ffe9a8"), Color("ff9a3c"), Color("c8402a")], "life": 0.6, "fall": -34.0, "sway": 12.0},
	"spark": {"colors": [Color("fff3cf"), Color("f3b85e"), Color("c4693f")], "life": 0.32, "fall": 150.0, "sway": 0.0},
}
var _look: Dictionary
var _kind := ""
var _bits: Array = []
var _t := 0.0


## `way` is where the weapon goes: most of them fly along.
static func spawn(parent: Node, at: Vector2, kind: String, way: Vector2, many := 6, wide := 10.0) -> void:
	var s := WeaponSpark.new()
	s.position = at
	s._kind = kind
	s._look = LOOK[kind]
	s.z_index = 3
	for i in many:
		s._bits.append([Vector2(randf_range(-wide, wide), randf_range(-wide, wide) * 0.6), way * randf_range(0.3, 1.1) + Vector2.from_angle(randf() * TAU) * randf_range(8, 34), randf() * TAU, float(s._look.life) * randf_range(0.55, 1.1), s._look.colors[randi() % 3]])
	parent.add_child(s)


func _process(delta: float) -> void:
	_t += delta
	for b in _bits:
		b[1] *= 0.95
		b[1].y += float(_look.fall) * delta
		b[0] += (b[1] + Vector2(cos(_t * 7.0 + b[2]) * float(_look.sway), 0)) * delta
	if _t > float(_look.life) * 1.15:
		queue_free()
	queue_redraw()


func _draw() -> void:
	for b in _bits:
		var k: float = _t / b[3]
		if k >= 1.0:
			continue
		var p: Vector2 = (b[0] as Vector2).round()
		var c := Color(b[4], 1.0 if k < 0.6 else (1.0 - k) / 0.4)
		match _kind:
			"leaf":
				var flat := sin(_t * 9.0 + b[2]) > 0.0
				draw_rect(Rect2(p, Vector2(3, 1) if flat else Vector2(1, 2)), c)
				draw_rect(Rect2(p + (Vector2(1, 1) if flat else Vector2(1, 1)), Vector2.ONE), c.darkened(0.25))
			"star":
				draw_rect(Rect2(p, Vector2.ONE), c)
				if sin(_t * 16.0 + b[2]) > 0.1 and k < 0.7:
					for o in [Vector2(1, 0), Vector2(-1, 0), Vector2(0, 1), Vector2(0, -1)]:
						draw_rect(Rect2(p + o, Vector2.ONE), Color(c, c.a * 0.7))
			"spark":
				draw_line(p, p - (b[1] as Vector2).normalized() * 3.0, c, 1.0)
			_:
				draw_rect(Rect2(p, Vector2.ONE * (2.0 if k < 0.4 else 1.0)), c)
