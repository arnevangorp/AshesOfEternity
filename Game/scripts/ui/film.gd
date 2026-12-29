class_name Film
extends Control
## Plays a film: painted pictures in moving layers between two black bars, short text, no voices.
## One key press goes to the next picture, Pause skips the rest. The opening is one (Intro), the others are in Films.
## Film.play_over() shows one on top of a level; the level stands still until it is over.
##
## A shot: time in seconds, lines [when, text], layers [picture, from, to, options], specks [kind, amount], and if wanted
## burst = [sound or "", ...] at a time, see `events`; title / sub / title_at / low = under the picture; kill (the blow of the opening); join = how it comes in.
## Places are in picture pixels (1 = 2 pixels of the game). Layers in front move faster than those far away.
## Options of a layer
##   cols, rows            the frames lie in more than one row
##   frames, fps, once     moving picture; once = stops at the last frame; start = second at which it begins to move
##   go, by                the way from `from` to `to` starts at second `go` and is there at part `by` of the shot (or second `at`)
##   ease                  "in" falls, "out" lands softly, "line" steady, otherwise both ends are soft (only with by/at)
##   show, hide            seconds at which the layer appears and is gone again; fade = seconds that takes
##   bob, sway, step, tread   floats up and down, swings, walks, walks as a row of tired people
##   beat                  [per second, how bright]: glows like a heart
##   add                   light: is added to what lies below
##   fly                   Vector2 speed: thrown away at second `go`, falls down
##   size                  1 = painted in the fine pixels of the bosses (normal is 2)
##   dies                  turns to ash (opening)
##   on                    index of a layer it is tied to: moves with it
## events: [second, what, value]; what = "sound" name, "shake" strength, "flash" colour, "specks" amount
## join: "burn" the old picture turns to ash, "cut" at once, "dark" through black

signal over

const KeyCaps := preload("res://scripts/ui/controls_help.gd")
const BURN := preload("res://shaders/burn_away.gdshader")
const VIEW := Vector2i(640, 276)       # the picture, between the black bars
const TOP := 26.0
const BURN_TIME := 1.5
const DARK_TIME := 0.9

var shots: Array = []
var dir := "res://assets/films/"
var track := ""
var shot := -1
var leaving := false
var _t := 0.0                    # time inside the shot
var _now: TextureRect
var _before: TextureRect
var _burning := 1.0
var _killed := false
var _shake := 0.0
var _flash := 0.0
var _flash_color := Color.WHITE
var _dark := 0.0                 # 1 = black between two pictures
var _done_events := 0
var _help := 4.0


## Shows a film over a level. The level waits, afterwards `then` is called.
static func play_over(level: Node, id: String, then := Callable()) -> Film:
	var film: Film = load("res://scenes/ui/film.tscn").instantiate()
	var row: Dictionary = Films.LIST[id] if Films.LIST.has(id) else load("res://scripts/ui/dray_films.gd").LIST[id]      # by name: the public version does not have it
	film.shots = row.shots
	film.track = row.music
	if row.get("wind", false):      # whistles under the whole film
		Audio.weather("wind")
	film.process_mode = Node.PROCESS_MODE_ALWAYS
	var layer := CanvasLayer.new()
	layer.layer = 20
	layer.process_mode = Node.PROCESS_MODE_ALWAYS
	level.add_child(layer)
	layer.add_child(film)
	level.get_tree().paused = true
	film.over.connect(func() -> void:
		level.get_tree().paused = false
		if then.is_valid():
			then.call()
		var t := layer.create_tween()
		t.tween_property(film, "modulate:a", 0.0, 0.6)
		t.tween_callback(layer.queue_free))
	return film


func _ready() -> void:
	if track != "":
		Audio.music(track)
	_next()


func _next() -> void:
	if leaving:
		return
	if shot + 1 >= shots.size():
		_leave()
		return
	shot += 1
	_t = 0.0
	_killed = false
	_done_events = 0
	_shake = 0.0
	if _before:
		_before.queue_free()
		_before = null
	var row: Dictionary = shots[shot]
	var join: String = row.get("join", "burn")
	var old := _now
	_now = _build(row)
	$Pictures.add_child(_now)
	$Pictures.move_child(_now, 0)
	_burning = 1.0
	_dark = 0.0
	if old and join == "burn":
		_before = old
		_burning = 0.0
		Audio.play("fire", 0.1)
	elif old:
		old.queue_free()
		_dark = 1.0 if join == "dark" else 0.0
	else:
		_now.modulate = Color.BLACK
		create_tween().tween_property(_now, "modulate", Color.WHITE, float(row.get("open", 2.0)))


## Every shot is drawn in its own small screen, so the whole picture can burn away as one.
func _build(row: Dictionary) -> TextureRect:
	var room := SubViewport.new()
	room.size = VIEW
	room.disable_3d = true
	room.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	room.canvas_item_default_texture_filter = Viewport.DEFAULT_CANVAS_ITEM_TEXTURE_FILTER_NEAREST
	var back := ColorRect.new()
	back.color = Color("0d0a14")
	back.size = VIEW
	room.add_child(back)
	var sprites: Array = []
	for l: Array in row.layers:
		var o: Dictionary = l[3] if l.size() > 3 else {}
		var s := Sprite2D.new()
		s.texture = load(dir + l[0] + ".png")
		s.centered = false
		s.scale = Vector2.ONE * float(o.get("size", 2))
		s.hframes = o.get("cols", o.get("frames", 1))
		s.vframes = o.get("rows", 1)
		if o.get("dies", false):
			s.material = _burn_material(Color("ffb070"), 0.0)
		elif o.get("add", false):
			s.material = CanvasItemMaterial.new()
			s.material.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
		room.add_child(s)
		sprites.append(s)
	var specks := IntroSpecks.new()
	specks.kind = row.specks[0]
	specks.amount = row.specks[1]
	room.add_child(specks)
	var pic := TextureRect.new()
	pic.add_child(room)
	pic.texture = room.get_texture()
	pic.position = Vector2(0, TOP)
	pic.size = VIEW
	pic.material = _burn_material(Color("ff9e48"), 0.35)
	pic.set_meta("row", row)
	pic.set_meta("sprites", sprites)
	pic.set_meta("specks", specks)
	pic.set_meta("time", 0.0)
	return pic


func _burn_material(ember: Color, lift: float) -> ShaderMaterial:
	var m := ShaderMaterial.new()
	m.shader = BURN
	m.set_shader_parameter("ember", ember)
	m.set_shader_parameter("lift", lift)
	return m


func _process(delta: float) -> void:
	_t += delta
	_help = maxf(0.0, _help - delta)
	_flash = maxf(0.0, _flash - delta * 1.6)
	_shake = maxf(0.0, _shake - delta * 1.5)
	_dark = maxf(0.0, _dark - delta / DARK_TIME)
	if _before:
		_burning += delta / BURN_TIME
		_before.material.set_shader_parameter("progress", clampf(_burning, 0.001, 1.0))
		_move(_before, delta)
		if _burning >= 1.0:
			_before.queue_free()
			_before = null
	_move(_now, delta)
	var row: Dictionary = shots[shot]
	_do_events(row.get("events", []))
	if row.has("kill"):
		_kill(row.kill)
	if not leaving and _t >= row.time:
		_next()
	queue_redraw()


func _do_events(events: Array) -> void:
	while _done_events < events.size() and _t >= float(events[_done_events][0]):
		var e: Array = events[_done_events]
		_done_events += 1
		match e[1]:
			"sound":
				Audio.play(e[2], 0.0)
			"shake":
				_shake = maxf(_shake, float(e[2]))
			"flash":
				_flash = 1.0
				_flash_color = e[2]
			"specks":
				_now.get_meta("specks").burst(int(e[2]))


func _move(pic: TextureRect, delta: float) -> void:
	var row: Dictionary = pic.get_meta("row")
	var t: float = pic.get_meta("time") + delta
	pic.set_meta("time", t)
	var whole: float = row.time + BURN_TIME
	var k := clampf(t / whole, 0.0, 1.0)
	var i := 0
	var places: Array[Vector2] = []
	for l: Array in row.layers:
		var s: Sprite2D = pic.get_meta("sprites")[i]
		i += 1
		var o: Dictionary = l[3] if l.size() > 3 else {}
		var part := k
		if o.has("by") or o.has("at"):
			var go: float = o.get("go", 0.0)
			var end: float = o.at if o.has("at") else o.by * whole
			part = clampf((t - go) / maxf(0.01, end - go), 0.0, 1.0)
			match o.get("ease", ""):
				"in":
					part = part * part
				"out":
					part = 1.0 - (1.0 - part) * (1.0 - part)
				"line":
					pass
				_:
					part = smoothstep(0.0, 1.0, part)
		var at: Vector2 = l[1].lerp(l[2], part) * 2.0
		var alive: float = t - float(o.get("go", 0.0))
		if o.has("fly") and alive > 0.0:
			at += (o.fly * alive + Vector2(0, 150) * alive * alive) * 2.0
			s.rotation = roundf(alive * o.fly.x * 0.03 * 8.0) / 8.0
		at.y += sin(t * 1.7) * o.get("bob", 0.0) * 2.0
		at.x += sin(t * 1.1) * o.get("sway", 0.0) * 2.0
		var since: float = t - float(o.get("show", 0.0))
		var rolls: float = maxf(0.0, t - float(o.get("start", o.get("show", 0.0)))) * float(o.get("fps", 0.0))
		var n: int = o.get("frames", 1)
		s.frame = mini(int(rolls), n - 1) if o.get("once", false) else int(rolls) % n
		if o.has("step") and k < float(o.get("by", 1.0)):      # somebody walks: a little up and down
			at.y -= absf(sin(rolls * PI / 4.0)) * 3.0 * float(o.step)
		if o.has("tread"):                                      # a whole row of tired people
			at.y -= absf(sin(t * 2.2)) * 3.0 * float(o.tread)
		if o.has("on"):
			at += places[o.on]
		places.append(at)
		var a := 1.0
		if o.has("show"):
			a = clampf(since / maxf(0.01, o.get("fade", 0.01)), 0.0, 1.0)
		if o.has("hide"):
			a *= clampf((float(o.hide) - t) / maxf(0.01, o.get("fade", 0.01)), 0.0, 1.0)
		if o.has("beat"):
			var p := fposmod(t * float(o.beat[0]), 1.0)      # two quick blows and a pause
			var blow := maxf(exp(-p * 9.0), exp(-absf(p - 0.24) * 14.0) * 0.8)
			a *= lerpf(1.0 - float(o.beat[1]), 1.0, blow)
		s.modulate.a = roundf(a * 12.0) / 12.0
		if pic == _now and _shake > 0.0:
			at += Vector2(randf_range(-4, 4), randf_range(-3, 3)) * _shake
		s.position = at.round()


## The blow: a white cut across the screen, then Death turns to ash.
func _kill(at: float) -> void:
	if _t < at:
		return
	if not _killed:
		_killed = true
		_flash = 1.0
		_flash_color = Color.WHITE
		_shake = 1.0
		_now.get_meta("specks").burst()
		Audio.play("hit_heavy", 0.0)
		Audio.play("slam", 0.0)
	var s: Sprite2D = _now.get_meta("sprites")[1]
	s.material.set_shader_parameter("progress", clampf((_t - at - 0.35) / 4.2, 0.0, 1.0))


func _unhandled_input(event: InputEvent) -> void:
	if event is InputEventMouseMotion:
		return
	if not leaving and event.is_pressed() and not event.is_echo():
		if event.is_action_pressed("pause"):
			_leave()
		elif event.is_action_pressed("interact") or event.is_action_pressed("attack") or event.is_action_pressed("ui_accept"):
			if _burning >= 0.6 and _t > 0.3:
				_next()
		else:
			_help = 3.0
	if is_inside_tree():
		get_viewport().set_input_as_handled()


func _leave() -> void:
	if leaving:
		return
	leaving = true
	var t := create_tween()
	t.tween_property($Fade, "color:a", 1.0, 0.7)
	t.tween_callback(_after)


## Override: what comes after the last picture.
func _after() -> void:
	over.emit()


func _draw() -> void:
	draw_rect(Rect2(0, 0, 640, 360), Color.BLACK)
	var words: Control = $Words
	words.queue_redraw()


## Text and flash lie over the pictures (called by the Words node).
func draw_words(on: Control) -> void:
	var row: Dictionary = shots[shot]
	if _dark > 0.0:
		on.draw_rect(Rect2(0, TOP, VIEW.x, VIEW.y), Color(0, 0, 0, roundf(_dark * 10.0) / 10.0))
	if row.has("kill") and _killed:
		var since: float = _t - row.kill
		if since < 0.5:
			var thick := 9.0 * (1.0 - since / 0.5)
			on.draw_line(Vector2(150, 250), Vector2(650, 38), Color(0.8, 0.74, 1.0), thick + 4.0)
			on.draw_line(Vector2(150, 250), Vector2(650, 38), Color.WHITE, thick)
	if _flash > 0.0:
		on.draw_rect(Rect2(0, TOP, VIEW.x, VIEW.y), Color(_flash_color, roundf(_flash * 6.0) / 6.0 * 0.85))
	on.draw_rect(Rect2(0, 0, 640, TOP), Color.BLACK)
	on.draw_rect(Rect2(0, TOP + VIEW.y, 640, 360 - TOP - VIEW.y), Color.BLACK)
	var lines: Array = row.lines
	for i in lines.size():
		var from: float = lines[i][0]
		var to: float = lines[i + 1][0] - 0.35 if i + 1 < lines.size() else row.time - 0.25
		var a := minf(clampf((_t - from) / 0.9, 0.0, 1.0), clampf((to - _t) / 0.35, 0.0, 1.0))
		if a > 0.0:
			_center(on, lines[i][1], 334, 18, Color("f1e6d6"), a)
	if row.has("title"):
		var from: float = row.get("title_at", 1.2)
		var y: float = row.get("title_y", 116.0)
		var a := minf(clampf((_t - from) / float(row.get("title_in", 1.6)), 0.0, 1.0), clampf((row.time - _t) / 0.8, 0.0, 1.0))
		if row.get("low", false):      # under the picture, in the black
			_center(on, row.title, 334, 36, Color("f4e8dc"), a)
			_center(on, row.sub, 352, 16, Color("e6c08a"), clampf((_t - from - 0.8) / 0.8, 0.0, 1.0) * a)
			a = 0.0
		_center(on, row.title, y, 48, Color("f4e8dc"), a, true)
		var w := 150.0 * clampf((_t - from - 0.4) / 1.8, 0.0, 1.0)
		on.draw_rect(Rect2(320 - w, y + 16.0, w * 2.0, 2), Color(0.85, 0.7, 0.48, a))
		if row.has("sub") and a > 0.0:
			_center(on, row.sub, y + 42.0, 18, Color("e6c08a"), clampf((_t - from - 1.0) / 1.0, 0.0, 1.0) * a, true)
	if _help > 0.0:
		var c := Color(1, 1, 1, clampf(_help, 0.0, 1.0) * 0.8)
		on.draw_set_transform(Vector2.ZERO)
		var x := KeyCaps.draw_key(on, Vector2(500, 7), Game.key_name("interact"))
		on.draw_string(UiKit.BODY, Vector2(x + 3, 17), "next", HORIZONTAL_ALIGNMENT_LEFT, -1, 16, c)
		x = KeyCaps.draw_key(on, Vector2(564, 7), Game.key_name("pause"))
		on.draw_string(UiKit.BODY, Vector2(x + 3, 17), "skip", HORIZONTAL_ALIGNMENT_LEFT, -1, 16, c)


func _center(on: Control, text: String, y: float, size_px: int, color: Color, a: float, edge := false) -> void:
	var w := UiKit.HEADING.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, size_px).x
	color.a = a
	var at := Vector2(roundf(320 - w / 2.0), y)
	if edge:
		on.draw_string_outline(UiKit.HEADING, at, text, HORIZONTAL_ALIGNMENT_LEFT, -1, size_px, 8, Color("120e1c", a * 0.8))
	on.draw_string(UiKit.HEADING, at, text, HORIZONTAL_ALIGNMENT_LEFT, -1, size_px, color)
