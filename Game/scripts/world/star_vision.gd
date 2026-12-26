class_name StarVision
extends CanvasLayer
## The first thing the Star Eater does: it takes you somewhere. A throne at the end of everything, a man who sleeps on it, one question.
## Then you stand at the anvil again, and what it lent you is gone. Nobody tells this scene, only he speaks (Errands calls it after the forge).

const FACE := "res://assets/films/d4_"
const SEAT := Vector2(1400, 568)
const HERE := Vector2(1400, 704)
const VIOLET := [Color("3a2868"), Color("5a3a94"), Color("8a5cc8"), Color("bf98ec"), Color("f0e0ff")]
var _level: Level
var _screen := TextureRect.new()
var _room := SubViewport.new()
var _cam := Camera2D.new()
var _me: Player
var _sleeper: Sprite2D
var _face := Control.new()
var _eyes: Sprite2D
var _glow: Sprite2D
var _over := Control.new()
var _said := -1.0             # since when he is speaking
var _bars := FilmBars.new()
var _t := 0.0
var _r := 0.0                 # how far the hole is open
var _at := Vector2(320, 180)
var _drift: Array = []        # stars that go to you or leave you: [place, way, age, life]
var _words := ""
var _words_t := 0.0
var _white := 0.0
var _shake := 0.0


func _init() -> void:
	layer = 3


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _hole(to: float, seconds: float) -> void:
	var t := create_tween()
	t.tween_property(self, "_r", to, seconds).set_ease(Tween.EASE_IN if to > _r else Tween.EASE_OUT).set_trans(Tween.TRANS_QUAD)
	await t.finished


func play(level: Level) -> void:
	_level = level
	var worn := level.player.outfit
	_build(worn)
	# the sword takes you
	_at = level.player_screen_position()
	level.player.shake(6.0)
	Audio.music("")
	Audio.play("hole", 0.0)
	await _hole(440.0, 1.1)
	_screen.show()
	_bars.roll(true)
	Audio.weather("wind")
	await _wait(0.7)
	_cam.position = HERE + Vector2(0, -34)
	_cam.zoom = Vector2(2, 2)
	_cam.reset_smoothing()
	_at = Vector2(320, 200)
	_look(Vector2.DOWN)
	await _hole(0.0, 1.0)
	# where is this?
	await _wait(0.5)
	_look(Vector2.LEFT)
	await _wait(0.9)
	_look(Vector2.RIGHT)
	await _wait(0.9)
	_look(Vector2.DOWN)
	await _wait(0.4)
	# the night comes down on your shoulders
	Audio.play("shrine")
	for i in 130:
		var a := randf() * TAU
		var from := Vector2(320, 200) + Vector2.from_angle(a) * randf_range(130.0, 330.0)
		_drift.append([from, Vector2(320, 196) + Vector2(randf_range(-22, 22), randf_range(-40, 46)), -randf() * 0.9, 1.1])
	await _wait(1.75)
	_white = 0.9
	_shake = 5.0
	Audio.play("charge")
	_me.set_outfit("cosmic")
	Burst.spawn(_me.get_parent(), _me.position + Vector2(0, -26), Color("bf98ec"), 46, 170.0)
	await _wait(3.0)
	# behind you somebody sits
	_cam.zoom = Vector2.ONE
	_cam.position = HERE + Vector2(0, -20)
	_cam.reset_smoothing()
	await _wait(0.4)
	var up := create_tween()
	up.tween_property(_cam, "position", Vector2(1400, 566), 2.6).set_ease(Tween.EASE_IN_OUT).set_trans(Tween.TRANS_SINE)
	await up.finished
	_look(Vector2.UP)
	await _wait(1.0)
	_face.show()
	await _wait(1.3)
	Audio.play("thunder_far", 0.0)
	for f in 8:
		_eyes.frame = f
		if f == 4:
			_shake = 6.0
			create_tween().tween_property(_glow, "modulate:a", 1.0, 0.5)
		await _wait(0.13)
	await _wait(0.8)
	_said = 0.0
	await _wait(3.0)
	_face.hide()
	_shake = 4.0
	await _wait(1.0)
	_at = Vector2(320, 292)
	Audio.play("hole", 0.0)
	await _hole(440.0, 0.8)
	# back at the anvil, still in the cloak
	Audio.weather("")
	level.player.set_outfit("cosmic")
	level.player._face(Vector2.DOWN)
	level.player.aim = Vector2.DOWN
	_screen.hide()
	_bars.hide()
	level.look_at_spot = level.player.global_position + Vector2(0, -34)
	level.player.camera.zoom = Vector2(2, 2)
	level.player.camera.reset_smoothing()
	await _wait(0.9)
	_at = level.player_screen_position()
	await _hole(0.0, 0.9)
	await _wait(1.9)
	await _let_go(level, worn)
	var back := create_tween()
	back.tween_property(level.player.camera, "zoom", Vector2.ONE, 0.8).set_ease(Tween.EASE_IN_OUT).set_trans(Tween.TRANS_SINE)
	await back.finished
	_room.queue_free()


## The stars leave the cloak and the sword. What stays is a good purple sword.
func _let_go(level: Level, worn: String) -> void:
	var p := level.player
	Audio.play("souls")
	for i in 130:
		var from := level.player_screen_position() + Vector2(randf_range(-36, 36), randf_range(-60, 60))
		_drift.append([from, from + Vector2(randf_range(-70, 70), randf_range(-220, -110)), -randf() * 1.3, 1.6])
	for i in 7:      # it does not want to go
		p.set_outfit(worn if i % 2 == 0 else "cosmic")
		await _wait([0.07, 0.42, 0.09, 0.3, 0.12, 0.16, 0.1][i])
	_white = 0.7
	Audio.play("hole", 0.0)
	p.set_outfit(worn)
	for i in Game.weapons.size():
		if Game.weapons[i].id == "star_eater":
			p.owned.erase(i)
	p.give_weapon("star_asleep")
	p.shake(5.0)
	await _wait(1.0)
	_words = "You're not ready yet."
	_words_t = 0.0
	await _wait(4.4)
	_words = ""


func _look(way: Vector2) -> void:
	_me.aim = way
	_me._face(way)


func _build(worn: String) -> void:
	_room.size = Vector2i(640, 360)
	_room.disable_3d = true
	_room.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	_room.canvas_item_default_texture_filter = Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_NEAREST
	add_child(_room)
	var hall := HallView.new()
	hall.asleep = true
	hall.modulate = Color(0.5, 0.46, 0.68)      # nobody is awake here
	_room.add_child(hall)
	_sleeper = Sprite2D.new()
	_sleeper.texture = load(HallView.DIR + "asleep.png")
	_sleeper.hframes = 8
	_sleeper.scale = Vector2(2, 2)
	_sleeper.centered = false
	_sleeper.offset = Vector2(-50, -108)
	_sleeper.position = SEAT
	_sleeper.modulate = Color(0.88, 0.86, 0.96)
	_room.add_child(_sleeper)
	_me = load("res://scenes/actors/player.tscn").instantiate()
	_me.controls_enabled = false
	_me.outfit = worn
	_me.position = HERE
	_room.add_child(_me)
	_me.remove_from_group("player")      # there is only one you
	_me.give_weapon("star_eater")
	_room.add_child(_cam)
	_cam.make_current()
	_screen.texture = _room.get_texture()
	_screen.size = Vector2(640, 360)
	_screen.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_screen.hide()
	add_child(_screen)
	_face.hide()
	add_child(_face)
	var black := ColorRect.new()
	black.color = Color("0d0a14")
	black.size = Vector2(640, 360)
	_face.add_child(black)
	for n: String in ["back", "face", "glow"]:
		var s := Sprite2D.new()
		s.texture = load(FACE + n + ".png")
		s.centered = false
		s.scale = Vector2(2, 2)
		s.position = Vector2(-80, -52)
		s.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
		_face.add_child(s)
		if n == "face":
			s.hframes = 8
			_eyes = s
		elif n == "glow":
			s.material = CanvasItemMaterial.new()
			s.material.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
			s.modulate.a = 0.0
			_glow = s
	add_child(_bars)
	_over.size = Vector2(640, 360)
	_over.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_over.draw.connect(_draw_over)
	add_child(_over)


func _process(delta: float) -> void:
	_t += delta
	_words_t += delta
	if _said >= 0.0:
		_said += delta
	_white = move_toward(_white, 0.0, delta * 1.5)
	_shake = move_toward(_shake, 0.0, delta * 9.0)
	if _sleeper:
		_sleeper.frame = int(_t * 4.0) % 8
	for d: Array in _drift:
		d[2] += delta
	_drift = _drift.filter(func(d: Array) -> bool: return d[2] < d[3])
	var jump := Vector2(randf_range(-1, 1), randf_range(-1, 1)) * _shake
	_screen.position = jump.round()
	_face.position = (jump + Vector2(0, -minf(_t * 0.4, 8.0))).round()
	_over.queue_redraw()


func _draw_over() -> void:
	for d: Array in _drift:
		if d[2] < 0.0:
			continue
		var k: float = d[2] / d[3]
		var p: Vector2 = d[0].lerp(d[1], k * k if d[3] < 1.2 else k)
		p += Vector2(sin(k * 5.0 + d[0].x) * 8.0, 0)
		var s := 4.0 if fmod(d[0].x, 3.0) < 1.0 else 2.0
		_over.draw_rect(Rect2((p / 2.0).round() * 2.0, Vector2(s, s)), Color(VIOLET[4] if s > 2.0 else VIOLET[3], minf(1.0, (1.0 - k) * 2.5)))
	if _r > 0.5:
		_over.draw_circle(_at, _r, Color("06040c"))
		for ring in 5:      # what falls in turns around the edge
			var n := int(20.0 + _r * 0.42)
			for i in n:
				var a := TAU * i / n + _t * (3.2 - ring * 0.45) + ring * 0.7
				if fmod(i * 0.37 + ring * 0.21 + _t * 0.5, 1.0) > 0.62:
					continue
				var p := _at + Vector2.from_angle(a) * (_r + ring * 7.0 + 3.0 * sin(a * 3.0 + _t * 6.0))
				var s := 6.0 - ring
				_over.draw_rect(Rect2((p / 2.0).round() * 2.0, Vector2(s, s)), VIOLET[maxi(0, 4 - ring)])
	if _said >= 0.0 and _said < 4.2 and _r < 1.0:
		var line := "“Who are you?”"
		var w := UiKit.HEADING.get_string_size(line, HORIZONTAL_ALIGNMENT_LEFT, -1, 24).x
		_over.draw_string(UiKit.HEADING, Vector2(roundf(320.0 - w / 2.0), 347), line.left(int(_said * 14.0)), HORIZONTAL_ALIGNMENT_LEFT, -1, 24, Color(0.9, 0.82, 1.0, clampf((4.2 - _said) * 3.0, 0.0, 1.0)))
	if _white > 0.0:
		_over.draw_rect(Rect2(0, 0, 640, 360), Color(0.93, 0.86, 1.0, roundf(_white * 8.0) / 8.0 * 0.8))
	if _words != "":
		var a := minf(clampf(_words_t / 0.9, 0.0, 1.0), clampf((4.4 - _words_t) / 0.8, 0.0, 1.0))
		var w := UiKit.HEADING.get_string_size(_words, HORIZONTAL_ALIGNMENT_LEFT, -1, 36).x
		var at := Vector2(roundf(320.0 - w / 2.0), 108.0)
		_over.draw_string_outline(UiKit.HEADING, at, _words, HORIZONTAL_ALIGNMENT_LEFT, -1, 36, 10, Color(0.07, 0.05, 0.13, a * 0.9))
		_over.draw_string(UiKit.HEADING, at, _words, HORIZONTAL_ALIGNMENT_LEFT, -1, 36, Color(0.92, 0.85, 1.0, a))
