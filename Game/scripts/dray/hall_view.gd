class_name HallView
extends Node2D
## The pictures of the last hall: sky far away, the hall in both lives, water, floating stones, clouds. One pixel of the pictures = 2 of the game.

const DIR := "res://assets/environment/void/"
var info: Dictionary = Game.read_json(DIR + "void.json")
## Only the first life of the hall (the scene after the forge). The public version does not have the pictures of the second.
var asleep := false
var _sky: Sprite2D
var _sky_two: Sprite2D
var _two: Sprite2D
var _falls: Array[Sprite2D] = []
var _clouds: Array[Sprite2D] = []
var _rocks: Array = []
var _dust: Array = []
var _turned := 0.0       # 0 = the hall, 1 = the sky
var _want := 0.0
var _t := 0.0


func _pic(name_: String, at: Vector2, z: int) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = load(DIR + name_ + ".png")
	s.centered = false
	s.scale = Vector2(2, 2)
	s.position = at
	s.z_index = z
	add_child(s)
	return s


func _ready() -> void:
	z_index = -20
	_sky = _pic("sky", Vector2.ZERO, -4)
	if not asleep:
		_sky_two = _pic("sky_two", Vector2.ZERO, -4)
		_sky_two.modulate.a = 0.0
	for i in 26:
		var k := i % 3
		var s := _pic("rock%d" % k, Vector2(randf_range(-60, 2140), randf_range(-40, 1360)), -3)
		s.modulate = Color(0.8, 0.8, 0.9)
		_rocks.append([s, s.position, randf() * TAU, randf_range(4, 12)])
	_pic("base", Vector2.ZERO, 0)
	if not asleep:
		_two = _pic("base_sky", Vector2.ZERO, 0)
		_two.modulate = Color(0.76, 0.74, 0.82, 0.0)      # a little darker, so that he stands out
	for f: Array in info.falls:
		var w := _pic("fall", Vector2(f[0], f[1]) * 2.0, 0)
		w.hframes = 4
		_falls.append(w)
	for i in 5:
		var c := _pic("clouds%d" % (i % 2), Vector2(-300 + i * 620, 1110 + (i % 2) * 40), 1)
		_clouds.append(c)
	for i in 90:
		_dust.append([Vector2(randf_range(0, 2080), randf_range(300, 1200)), randf() * TAU, randf_range(4, 16)])
	var front := Node2D.new()
	front.z_index = 40
	front.name = "Dust"
	front.draw.connect(_draw_dust.bind(front))
	add_child(front)


func turn(to_sky: bool, at_once := false) -> void:
	_want = 1.0 if to_sky else 0.0
	if at_once:
		_turned = _want


func _process(delta: float) -> void:
	_t += delta
	_turned = move_toward(_turned, _want, delta * 0.7)
	var step := roundf(_turned * 16.0) / 16.0
	if not asleep:
		_two.modulate.a = step
		_sky_two.modulate.a = step
	var cam := get_viewport().get_camera_2d()
	if cam:      # far things move with you
		var c := cam.get_screen_center_position()
		var far := (Vector2(-200, -120) + (c - Vector2(1040, 680)) * 0.62).round()
		_sky.position = far + Vector2(fmod(_t * 1.5, 2.0), 0).round()
		if not asleep:
			_sky_two.position = far + Vector2(sin(_t * 0.12) * 60.0, cos(_t * 0.1) * 40.0).round()
	for r: Array in _rocks:
		r[0].position = (r[1] + Vector2(sin(_t * 0.3 + r[2]) * 12.0, sin(_t * 0.5 + r[2]) * r[3] - _turned * 26.0)).round()
	for i in _falls.size():
		_falls[i].frame = int(_t * 9.0 + i) % 4
		_falls[i].modulate.a = 1.0 - step
	for i in _clouds.size():
		var c := _clouds[i]
		c.position.x -= delta * (7.0 + 4.0 * (i % 2))
		if c.position.x < -1900:
			c.position.x += 3100.0
		c.modulate = Color(1, 1, 1).lerp(Color(1.1, 0.8, 1.3), step)
	$Dust.queue_redraw()


func _draw_dust(on: Node2D) -> void:
	for d: Array in _dust:
		var p: Vector2 = d[0] + Vector2(sin(_t * 0.6 + d[1]) * 14.0, -fmod(_t * d[2] + d[1] * 60.0, 260.0))
		var a := 0.25 + 0.35 * sin(_t * 1.6 + d[1])
		if a > 0.05:
			on.draw_rect(Rect2(p.round(), Vector2(2, 2)), Color(0.86, 0.76, 1.0, a))
