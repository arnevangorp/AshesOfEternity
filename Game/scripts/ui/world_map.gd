class_name WorldMap
extends Control
## The world map, over a paused level or over the start screen. From here you can go back to earlier levels.
## Whole map: choose an island. Island: choose a level. Picture and places: Tools/pixel_kit/world_map.py, data/world.json.

signal chosen(level: Dictionary)
signal closed

const KeyCaps := preload("res://scripts/ui/controls_help.gd")
const DIR := "res://assets/maps/"
const SCREEN := Vector2(640, 360)
const INK := Color("1b1628")
const WAYS := {"move_left": Vector2.LEFT, "move_right": Vector2.RIGHT, "move_up": Vector2.UP, "move_down": Vector2.DOWN}
enum Stone { CLOSED, NOW, DONE, BOSS, SECRET }

## Level the player is in at the moment, "" on the start screen.
var here := ""
var near := false                  # true = one island fills the screen
var island := 0
var spot := 0
var note := ""

var _data: Dictionary = {}
var _art: Dictionary = {}
var _zoom := 0.0                   # 0 whole map, 1 island
var _from := Vector2.ZERO          # top left corner of the island view, in map pixels
var _t := 0.0
var _shake := 0.0


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	size = SCREEN
	focus_mode = Control.FOCUS_ALL
	mouse_filter = Control.MOUSE_FILTER_STOP
	_data = Game.read_json("res://data/world.json")
	for n in ["world", "stones", "boat", "city"]:
		_art[n] = load(DIR + n + ".png")
	for i in 8:
		_art["cloud_%d" % i] = load(DIR + "cloud_%d.png" % i)
	for row: Dictionary in Game.islands:
		if not row.get("hidden", false):
			_art["closed_" + row.id] = load(DIR + "closed_%s.png" % row.id)
	hide()


## Opens on the island where the next level is.
func open(at_level := "", message := "") -> void:
	here = at_level
	note = message
	var focus: String = Game.next_level().get("id", here)
	if note == "" and here != "":
		focus = here
	if note == "" and Game.level_row(focus).get("scene", "") == "":      # nothing to go on to yet: show where you were last
		for n: Dictionary in Game.story():
			if Game.is_done(n.id):
				focus = n.id
	for i in Game.islands.size():
		for k in Game.islands[i].nodes.size():
			if Game.islands[i].nodes[k].id == focus:
				island = i
				spot = k
	near = true
	_zoom = 1.0
	_from = _view(island)
	show()
	grab_focus()
	get_tree().paused = true
	Audio.play("ui_select")


func close() -> void:
	hide()
	get_tree().paused = false
	Audio.play("ui_move")
	closed.emit()


func _view(i: int) -> Vector2:
	return Vector2(Game.islands[i].view[0], Game.islands[i].view[1])


func _node_pos(n: Dictionary) -> Vector2:
	return Vector2(n.pos[0], n.pos[1])


## Hidden places stay off the map until they are there.
func is_shown(row: Dictionary) -> bool:
	return not row.get("hidden", false) or Game.is_island_open(row)


func level() -> Dictionary:
	return Game.islands[island].nodes[spot]


func _process(delta: float) -> void:
	if not visible:
		return
	_t += delta
	_shake = maxf(0.0, _shake - delta * 4.0)
	_zoom = move_toward(_zoom, 1.0 if near else 0.0, delta * 4.5)
	queue_redraw()


## Before everything else, so the menu behind the map does not react to the same key.
func _input(event: InputEvent) -> void:
	if not visible or event is InputEventMouse:
		return
	if event.is_action_pressed("full_map"):
		close()
	elif event.is_action_pressed("pause") or event.is_action_pressed("ui_cancel"):
		if near:
			near = false
			Audio.play("ui_move")
		else:
			close()
	elif event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		_accept()
	else:
		for way: String in WAYS:
			if event.is_action_pressed(way):
				_step(WAYS[way])
	get_viewport().set_input_as_handled()


func _gui_input(event: InputEvent) -> void:
	if event is InputEventMouseMotion or (event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT):
		var hit := _under(event.position)
		if hit >= 0:
			if near and hit != spot:
				spot = hit
				Audio.play("ui_move", 0.0)
			elif not near and hit != island:
				island = hit
				Audio.play("ui_move", 0.0)
			if event is InputEventMouseButton:
				_accept()
		accept_event()


## Level stone (island view) or island (whole map) under the mouse, -1 for none.
func _under(at: Vector2) -> int:
	if near:
		var nodes: Array = Game.islands[island].nodes
		for k in nodes.size():
			if Rect2(_to_screen(_node_pos(nodes[k])) - Vector2(12, 24), Vector2(24, 36)).has_point(at):
				return k
		return -1
	for i in Game.islands.size():
		if is_shown(Game.islands[i]) and Rect2(_label_pos(i) - Vector2(100, 10), Vector2(200, 20)).has_point(at):
			return i
	var best := -1
	var far := 100.0
	for i in Game.islands.size():
		var d := _middle(i).distance_to(at)
		if is_shown(Game.islands[i]) and d < far:
			far = d
			best = i
	return best


func _accept() -> void:
	if not near:
		if not Game.is_island_open(Game.islands[island]):
			_deny()
			return
		near = true
		_from = _view(island)
		var next: String = Game.next_level().get("id", "")
		spot = 0
		for k in Game.islands[island].nodes.size():
			if Game.islands[island].nodes[k].id == next:
				spot = k
		Audio.play("ui_select")
	elif Game.can_play(level()):
		Audio.play("ui_select")
		chosen.emit(level())
	else:
		_deny()


func _deny() -> void:
	Audio.play("deny")
	_shake = 1.0


func _middle(i: int) -> Vector2:
	var row: Dictionary = Game.islands[i]
	if row.get("hidden", false):
		return _node_pos(row.nodes[0])
	return Vector2(row.closed[0], row.closed[1]) + _art["closed_" + row.id].get_size() / 2.0


func _step(way: Vector2) -> void:
	var places := []
	if near:
		places = Game.islands[island].nodes.map(_node_pos)
	else:
		for i in Game.islands.size():
			places.append(_middle(i) if is_shown(Game.islands[i]) else Vector2.INF)
	var to := nearest(places, spot if near else island, way)
	if to < 0:
		return
	if near:
		spot = to
	else:
		island = to
	Audio.play("ui_move", 0.0)


## The place you mean when you press a direction key: close by and not too far to the side.
static func nearest(places: Array, from: int, way: Vector2) -> int:
	var best := -1
	var least := INF
	for k in places.size():
		if k == from or places[k] == Vector2.INF:
			continue
		var d: Vector2 = places[k] - places[from]
		var ahead := d.dot(way)
		var side := absf(d.dot(way.orthogonal()))
		if ahead > 0.0 and side <= ahead * 2.2 and ahead + side * 2.0 < least:
			least = ahead + side * 2.0
			best = k
	return best


## A secret keeps its own colour, also when you have been there: dark = not found yet.
func stone_of(n: Dictionary) -> Stone:
	if n.kind == "secret":
		return Stone.SECRET
	if Game.is_done(n.id):
		return Stone.DONE
	if n.id == Game.next_level().get("id", ""):
		return Stone.NOW
	return Stone.BOSS if n.kind == "boss" else Stone.CLOSED


# --- drawing ----------------------------------------------------------------

func _scale() -> float:
	return 1.0 + ease(_zoom, -2.0)


func _corner() -> Vector2:
	return _from * ease(_zoom, -2.0)


func _to_screen(at: Vector2) -> Vector2:
	return (at - _corner()) * _scale()


func _label_pos(i: int) -> Vector2:
	return Vector2(Game.islands[i].label[0], Game.islands[i].label[1])


func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO, SCREEN), INK)
	draw_set_transform(-(_corner() * _scale()).round(), 0.0, Vector2.ONE * _scale())
	draw_texture(_art.world, Vector2.ZERO)
	for i in _data.boats.size():
		draw_texture_rect(_art.boat, Rect2(Vector2(_data.boats[i][0], _data.boats[i][1] + int(sin(_t * 1.6 + i * 2.0) > 0.0)), Vector2(17, 18) * Vector2(1 - 2 * (i % 2), 1)), false)
	for i in Game.islands.size():
		var row: Dictionary = Game.islands[i]
		var open_now := Game.is_island_open(row)
		if row.get("hidden", false):
			if not open_now:
				continue
			draw_texture(_art.city, Vector2(row.closed[0], row.closed[1]))
		elif not open_now:
			draw_texture(_art["closed_" + row.id], Vector2(row.closed[0], row.closed[1]))
			_clouds(row.clouds, i * 3.0)
			continue
		_stones(row, i == island)
	_clouds(_data.sea_clouds, 1.0)
	draw_set_transform(Vector2.ZERO)
	if near and _zoom >= 1.0:
		_draw_island()
	elif not near and _zoom <= 0.0:
		_draw_world()


func _clouds(list: Array, start: float) -> void:
	for k in list.size():
		var c: Array = list[k]
		var at := Vector2(c[1] + roundf(sin(_t * 0.25 + start + k * 1.7) * 4.0), c[2])
		draw_texture(_art["cloud_%d" % int(c[0])], at + Vector2(4, 7), Color(0.1, 0.08, 0.27, 0.28))
		draw_texture(_art["cloud_%d" % int(c[0])], at)


func _stones(row: Dictionary, selected: bool) -> void:
	const GLOW := preload("res://assets/effects/fx_glow.png")
	var tint := [Color.TRANSPARENT, Color("6fdcd0"), Color("ffb860"), Color("ff7a78"), Color("e59ae0")]
	for k: int in row.nodes.size():
		var n: Dictionary = row.nodes[k]
		var at := _node_pos(n) + Vector2(-4, -10)
		var kind := stone_of(n)
		if kind == Stone.NOW or (selected and near and k == spot and kind != Stone.CLOSED):
			var c: Color = tint[kind]
			c.a = 0.35 + 0.15 * sin(_t * 3.0)
			draw_texture_rect(GLOW, Rect2(at + Vector2(4, 7) - Vector2(16, 16), Vector2(32, 32)), false, c)
		draw_texture_rect_region(_art.stones, Rect2(at, Vector2(9, 14)), Rect2(kind * 9, 0, 9, 14), Color(0.62, 0.55, 0.72) if kind == Stone.SECRET and not Game.is_done(n.id) else Color.WHITE)


func _pointer(at: Vector2, color: Color) -> void:
	at.y -= 2.0 * float(int(_t * 3.0) % 2)
	for i in 6:
		draw_rect(Rect2(at + Vector2(-6 + i, i - 1), Vector2(13 - i * 2, 3)), INK)
	for i in 5:
		draw_rect(Rect2(at + Vector2(-5 + i, i), Vector2(11 - i * 2, 1)), color)


func _plate(rect: Rect2, border: Color) -> void:
	draw_rect(rect, border)
	draw_rect(rect.grow(-1.0), INK)


func _write(text: String, middle: Vector2, font: Font, px: int, color: Color) -> void:
	var w := font.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, px).x
	draw_string(font, Vector2(roundf(middle.x - w / 2.0), middle.y), text, HORIZONTAL_ALIGNMENT_LEFT, -1, px, color)


## Small bar: how far you are on this island. Gold when nothing is left to do.
func _far(row: Dictionary, at: Vector2, w: float) -> void:
	var k := Game.island_progress(row)
	var words := "%d%%" % int(floorf(k * 100.0 + 0.001))
	var tw := UiKit.SMALL.get_string_size("100%", HORIZONTAL_ALIGNMENT_LEFT, -1, 8).x
	var bar := Rect2(at, Vector2(w - tw - 5.0, 5))
	var c := Color("f2c868") if k >= 1.0 else Color("6fdcd0")
	draw_rect(bar, UiKit.LINE)
	draw_rect(bar.grow(-1.0), Color("2b2340"))
	var full := roundf((bar.size.x - 2.0) * k)
	if full > 0.0:
		draw_rect(Rect2(bar.position + Vector2.ONE, Vector2(full, 3)), c.darkened(0.25))
		draw_rect(Rect2(bar.position + Vector2.ONE, Vector2(full, 1)), c.lightened(0.25))
	draw_string(UiKit.SMALL, bar.end + Vector2(5, 1), words, HORIZONTAL_ALIGNMENT_LEFT, -1, 8, c if k > 0.0 else UiKit.MUTED)


func _head(text: String, row: Dictionary) -> void:
	var w := UiKit.HEADING.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, 18).x
	_plate(Rect2(8, 8, w + 20, 35), UiKit.ACCENT)
	_far(row, Vector2(18, 32), w)
	draw_string(UiKit.HEADING, Vector2(18, 26), text, HORIZONTAL_ALIGNMENT_LEFT, -1, 18, UiKit.INK)


## Keys at the bottom, on a dark strip so they can be read on every island.
func _keys(list: Array, centered := false) -> void:
	var w := 6.0
	for k: Array in list:
		w += UiKit.SMALL.get_string_size(Game.key_name(k[0]), HORIZONTAL_ALIGNMENT_LEFT, -1, 8).x + UiKit.BODY.get_string_size(k[1], HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x + 20.0
	var x := roundf(320.0 - w / 2.0) if centered else 8.0
	_plate(Rect2(x, 336, w, 18), UiKit.LINE)
	x += 6.0
	for k: Array in list:
		x = KeyCaps.draw_key(self, Vector2(x, 340), Game.key_name(k[0])) + 4.0
		draw_string(UiKit.BODY, Vector2(x, 350), k[1], HORIZONTAL_ALIGNMENT_LEFT, -1, 16, UiKit.INK)
		x += UiKit.BODY.get_string_size(k[1], HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x + 11.0


func _draw_world() -> void:
	for i in Game.islands.size():
		var row: Dictionary = Game.islands[i]
		if not is_shown(row):
			continue
		var w := maxf(116.0, UiKit.HEADING.get_string_size(row.name, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x + 16.0)
		var at := _label_pos(i) + Vector2(roundf(sin(_shake * 20.0) * 3.0 * _shake) if i == island else 0.0, 0)
		var open_now := Game.is_island_open(row)
		_plate(Rect2((at - Vector2(w / 2.0, 19)).round(), Vector2(roundf(w), 29)), UiKit.ACCENT if i == island else UiKit.LINE)
		_write(row.name, at + Vector2(0, -4), UiKit.HEADING, 16, UiKit.INK if open_now else UiKit.MUTED)
		_far(row, (at + Vector2(-w / 2.0 + 8.0, 1.0)).round(), roundf(w) - 16.0)
		if i == island:
			_pointer(at + Vector2(0, -29), UiKit.ACCENT)
	_keys([["interact", "look closer"], ["full_map", "close"]], true)


func _draw_island() -> void:
	var row: Dictionary = Game.islands[island]
	var n := level()
	var at := _to_screen(_node_pos(n))
	_pointer(at + Vector2(1, -30), UiKit.ACCENT)
	_head(row.name, row)
	var line := card_line(n)
	# the card moves to the top when the chosen level is at the bottom
	var y := 304.0 if at.y < 290.0 else 8.0
	var w := maxf(248.0, maxf(UiKit.HEADING.get_string_size(Game.level_title(n), HORIZONTAL_ALIGNMENT_LEFT, -1, 18).x, UiKit.BODY.get_string_size(line, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x + 16.0) + 24.0)
	var x := roundf(320.0 - w / 2.0 + sin(_shake * 20.0) * 4.0 * _shake)
	_plate(Rect2(x, y, w, 48), UiKit.ACCENT)
	_write(Game.level_title(n), Vector2(x + w / 2.0, y + 21), UiKit.HEADING, 18, UiKit.INK)
	if Game.can_play(n):
		var tw := UiKit.BODY.get_string_size(line, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x
		var kx := KeyCaps.draw_key(self, Vector2(roundf(x + (w - tw - 14.0) / 2.0), y + 30), Game.key_name("interact"))
		draw_string(UiKit.BODY, Vector2(kx + 4, y + 40), line, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, UiKit.INK)
	else:
		_write(line, Vector2(x + w / 2.0, y + 40), UiKit.BODY, 16, UiKit.MUTED)
	_keys([["pause", "all islands"], ["full_map", "close"]])


func card_line(n: Dictionary) -> String:
	if Game.is_beta() and n.scene == "":
		return Game.beta.later
	if n.kind == "secret" and not Game.is_done(n.id):
		return "Not found yet"
	if not Game.is_reached(n):
		return "Not reached yet"
	if n.scene == "":
		return note if note != "" else "This island comes later"
	var part := ", a secret of %s" % Game.level_row(n.near).name if n.has("near") else "" if int(n.level) == 0 else ", place %d of %d" % [n.place, Game.places_of(n).size()]
	if n.id == here:
		return "You are here" + part
	return ("Go back there" if Game.is_done(n.id) else "Go there") + part
