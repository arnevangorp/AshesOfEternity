class_name IntroSpecks
extends Node2D
## Small things that float through a picture of the opening scene: ash, golden dust, souls or petals.

const LOOK := {
	"ash": [Color("cfc4dc"), Color("8d7f96"), Color("ffb070")], "gold": [Color("ffe9a8"), Color("ffc85c"), Color("fff8dc")],
	"soul": [Color("d8f4ff"), Color("9fd8ee"), Color("ffffff")], "petal": [Color("ffffff"), Color("e6d8f4"), Color("c9b4e4")],
	"dust": [Color("8f86bd"), Color("b3aad4"), Color("6f67a0")], "ember": [Color("ffd25c"), Color("ff9a3c"), Color("d85a34")], "spray": [Color("dff4ff"), Color("9fcbe8"), Color("ffffff")],
}
var kind := "ash"
var amount := 30
var _p: Array = []          # position, speed, colour, size, phase
var _t := 0.0


func _ready() -> void:
	for i in amount:
		_p.append(_new(Vector2(randf_range(0, 640), randf_range(0, 276))))


func _new(at: Vector2) -> Array:
	var speed: Vector2 = {"ash": Vector2(randf_range(-14, 6), randf_range(-22, -8)), "gold": Vector2(randf_range(-5, 5), randf_range(-14, -4)), "soul": Vector2(randf_range(4, 14), randf_range(-26, -12)), "petal": Vector2(randf_range(-40, -18), randf_range(6, 20)),
		"dust": Vector2(randf_range(-6, 6), randf_range(-5, 7)), "ember": Vector2(randf_range(-16, 26), randf_range(-70, -26)), "spray": Vector2(randf_range(-70, -30), randf_range(-6, 14))}[kind]
	return [at, speed, LOOK[kind].pick_random(), 2, randf() * TAU]


## A cloud of ash bursts out of Death. In other films: so many specks are thrown up from the middle.
func burst(count := 0) -> void:
	for i in count:
		var q := _new(Vector2(randf_range(200, 440), randf_range(150, 270)))
		q[1] = Vector2(randf_range(-190, 190), randf_range(-230, -20))
		_p.append(q)
	if count > 0:
		return
	for i in 260:
		var p := _new(Vector2(randf_range(320, 580), randf_range(10, 250)))
		p[1] = Vector2(randf_range(-10, 70), randf_range(-60, 10))
		p[2] = [Color("efe6ff"), Color("a48ccc"), Color("4a3a66")].pick_random()
		_p.append(p)


func _process(delta: float) -> void:
	_t += delta
	for i in range(_p.size() - 1, -1, -1):
		var p: Array = _p[i]
		p[0] += (p[1] + Vector2(sin(_t * 1.3 + p[4]) * 7.0, 0)) * delta
		if p[0].y < -6 or p[0].y > 284 or p[0].x < -8 or p[0].x > 648:
			if _p.size() > amount:
				_p.remove_at(i)
			else:
				_p[i] = _new(Vector2(randf_range(0, 640), 280) if p[1].y < 0 else Vector2(646, randf_range(-60, 200)))
	queue_redraw()


func _draw() -> void:
	for p: Array in _p:
		var c: Color = p[2]
		c.a = 0.55 + 0.4 * sin(_t * 2.0 + p[4])
		var at: Vector2 = p[0].round()
		if kind == "soul":
			draw_rect(Rect2(at - Vector2(2, 2), Vector2(6, 6)), Color(c, c.a * 0.22))
		draw_rect(Rect2(at, Vector2(p[3], p[3])), c)
