class_name Inventory
extends Control
## What you carry: page one is the weapon in your hand, page two your clothes. Also shows your potions. The game stands still meanwhile.

signal closed

const KeyCaps := preload("res://scripts/ui/controls_help.gd")
const COLUMNS := 4
const ROWS := 3          # as many as you see at once, the rest scrolls
const CELL := Vector2(48, 58)
const GRID := Vector2(56, 82)
const BOX := Rect2(40, 34, 560, 292)
const WAYS := {"move_left": Vector2i.LEFT, "move_right": Vector2i.RIGHT, "move_up": Vector2i.UP, "move_down": Vector2i.DOWN}

var player: Player
var cursor := 0
## 0 weapons, 1 armor
var page := 0
## First row that is on screen.
var top := 0
var _bar_held := false
var _t := 0.0
var _flash := 0.0
var _potions: Array[Texture2D] = []
## Pictures stay loaded here: a texture that is only used for one drawing would be gone before it is on screen.
var _pictures: Dictionary = {}
var _frames: Dictionary = {}      # folder -> where he stands on his picture, and how big one picture is


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	size = Vector2(640, 360)
	mouse_filter = Control.MOUSE_FILTER_STOP
	_potions = [load("res://assets/items/potion_health.png"), load("res://assets/items/potion_mana.png")]
	hide()


func open(p: Player) -> void:
	player = p
	player.owned.sort()
	_turn_to(0)
	show()
	get_tree().paused = true
	Audio.play("ui_select")


func _turn_to(p: int) -> void:
	page = p
	cursor = player.owned.find(player.weapon_index) if page == 0 else player.outfits.find(player.outfit)
	top = 0
	_show_cursor()


func count() -> int:
	return player.owned.size() if page == 0 else player.outfits.size()


func _rows() -> int:
	return ceili(count() / float(COLUMNS))


func _scroll(to: int) -> void:
	top = clampi(to, 0, maxi(0, _rows() - ROWS))


## Scrolls just far enough to see the chosen thing.
func _show_cursor() -> void:
	var row := maxi(0, cursor) / COLUMNS
	_scroll(clampi(top, row - ROWS + 1, row))


## The groove beside the cells, and the handle in it.
func _groove() -> Rect2:
	return Rect2(GRID + Vector2(COLUMNS * (CELL.x + 6) - 1, 0), Vector2(6, ROWS * (CELL.y + 6) - 6))


func _handle() -> Rect2:
	var g := _groove()
	var long := roundf(g.size.y * ROWS / _rows())
	return Rect2(g.position + Vector2(0, roundf((g.size.y - long) * top / maxf(1.0, _rows() - ROWS))), Vector2(g.size.x, long))


func _tab(p: int) -> Rect2:
	return Rect2(190 + p * 104, 42, 98, 24)


func close() -> void:
	hide()
	get_tree().paused = false
	Audio.play("ui_move")
	closed.emit()


func _process(delta: float) -> void:
	if visible:
		_t += delta
		_flash = maxf(0.0, _flash - delta * 3.0)
		queue_redraw()


func _input(event: InputEvent) -> void:
	if not visible or event is InputEventMouse:
		return
	if event.is_action_pressed("inventory") or event.is_action_pressed("pause") or event.is_action_pressed("ui_cancel"):
		close()
	elif event.is_action_pressed("next_weapon"):
		_turn_to(1 - page)
		Audio.play("ui_select")
	elif event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		use_chosen()
	else:
		for way: String in WAYS:
			if event.is_action_pressed(way):
				_step(WAYS[way])
	get_viewport().set_input_as_handled()


func _gui_input(event: InputEvent) -> void:
	if event is InputEventMouse:
		var click: bool = event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT
		for p in 2:
			if click and p != page and _tab(p).has_point(event.position):
				_turn_to(p)
				Audio.play("ui_select")
		if event is InputEventMouseButton and event.pressed and event.button_index in [MOUSE_BUTTON_WHEEL_UP, MOUSE_BUTTON_WHEEL_DOWN]:
			var before := top
			_scroll(top + (1 if event.button_index == MOUSE_BUTTON_WHEEL_DOWN else -1))
			if top != before:
				Audio.play("ui_move", 0.0)
		if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT:
			_bar_held = event.pressed and _rows() > ROWS and _groove().grow(4.0).has_point(event.position)
		if _bar_held:
			var g := _groove()
			_scroll(roundi((event.position.y - g.position.y - _handle().size.y / 2.0) / (g.size.y - _handle().size.y) * (_rows() - ROWS)))
			accept_event()
			return
		for k in range(top * COLUMNS, mini(count(), (top + ROWS) * COLUMNS)):
			if _cell(k).has_point(event.position):
				if k != cursor:
					cursor = k
					Audio.play("ui_move", 0.0)
				if click:
					use_chosen()
		accept_event()


## Moves over the things you have. Empty places are skipped.
func _step(way: Vector2i) -> void:
	var to := cursor + way.x + way.y * COLUMNS
	if way.x != 0 and to / COLUMNS != cursor / COLUMNS:
		return
	if way.y > 0 and to >= count() and cursor / COLUMNS < (count() - 1) / COLUMNS:
		to = count() - 1
	if to < 0 or to >= count():
		return
	cursor = to
	_show_cursor()
	Audio.play("ui_move", 0.0)


## Takes the chosen weapon in hand, or puts the chosen clothes on.
func use_chosen() -> void:
	if page == 0:
		player.set_weapon(player.owned[cursor])
	else:
		player.set_outfit(player.outfits[cursor])
	_flash = 1.0
	Audio.play("unlock", 0.0)


func chosen() -> Dictionary:
	return Game.weapons[player.owned[cursor]]


func _cell(k: int) -> Rect2:
	return Rect2(GRID + Vector2(k % COLUMNS, k / COLUMNS - top) * (CELL + Vector2(6, 6)), CELL)


# --- drawing ----------------------------------------------------------------

func _text(at: Vector2, text: String, font: Font, px: int, color: Color) -> void:
	draw_string(font, at, text, HORIZONTAL_ALIGNMENT_LEFT, -1, px, color)


func _tex(id: String) -> Texture2D:
	if not _pictures.has(id):
		_pictures[id] = load("res://assets/weapons/%s.png" % id)
	return _pictures[id]


func _picture(id: String, middle: Vector2, times: float) -> void:
	var tex := _tex(id)
	var s := tex.get_size() * times
	draw_texture_rect(tex, Rect2((middle - s / 2.0).round(), s), false)


func _draw() -> void:
	draw_rect(Rect2(Vector2.ZERO, size), Color(0.06, 0.05, 0.1, 0.62))
	draw_rect(BOX, UiKit.LINE)
	draw_rect(BOX.grow(-1.0), Color("1b1628"))
	_text(Vector2(56, 60), "Inventory", UiKit.HEADING, 24, UiKit.ACCENT)
	draw_rect(Rect2(56, 70, 528, 1), Color("3a3150"))
	for p in 2:
		var tab := _tab(p)
		draw_rect(tab, UiKit.ACCENT if p == page else Color("3a3150"))
		draw_rect(tab.grow(-1.0), Color("3a2f55") if p == page else Color("201a30"))
		var word: String = ["Weapons", "Armor"][p]
		var ww := UiKit.HEADING.get_string_size(word, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x
		_text(Vector2(roundf(tab.get_center().x - ww / 2.0), tab.position.y + 17), word, UiKit.HEADING, 16, UiKit.INK if p == page else UiKit.MUTED)
	var key_x := KeyCaps.draw_key(self, Vector2(400, 48), Game.key_name("next_weapon"))
	_text(Vector2(key_x + 5, 58), "other page", UiKit.BODY, 16, UiKit.MUTED)
	for k in range(top * COLUMNS, (top + ROWS) * COLUMNS):
		var r := _cell(k)
		var has := k < count()
		draw_rect(r, UiKit.ACCENT if has and k == cursor else UiKit.LINE if has else Color("332b48"))
		draw_rect(r.grow(-1.0), Color("3a2f55") if has and k == cursor else Color("272039") if has else Color("201a30"))
		if has and page == 0:
			_weapon_cell(k, r)
		elif has:
			_figure(player.outfits[k], r, 1.0)
		if has and (player.owned[k] == player.weapon_index if page == 0 else player.outfits[k] == player.outfit):
			draw_rect(Rect2(r.position + Vector2(3, 3), Vector2(5, 5)), Color("9fe0b0"))
	if _rows() > ROWS:
		draw_rect(_groove(), Color("272039"))
		draw_rect(_handle(), UiKit.ACCENT if _bar_held else UiKit.LINE)
		draw_rect(_handle().grow(-1.0), Color("8d7fb0"))
	if page == 0:
		_details()
	else:
		_clothes()
	_supplies()


func _weapon_cell(k: int, r: Rect2) -> void:
	var w: Dictionary = Game.weapons[player.owned[k]]
	var tall: Vector2 = _tex(w.id).get_size()
	_picture(w.id, r.get_center() - Vector2(6 if _is_pair(w) else 0, 0), 1.0 if tall.y <= 54.0 else 54.0 / tall.y)
	if _is_pair(w):
		_picture(w.off_hand, r.get_center() + Vector2(8, 0), 1.0)


## Two different pictures, one for each hand. The gauntlets are one picture of both.
func _is_pair(w: Dictionary) -> bool:
	return w.has("off_hand") and w.off_hand != w.id


## The traveler in these clothes, seen from the front (view 0), the back (1) or the side (2).
func _figure(id: String, r: Rect2, times: float, view := 0) -> void:
	var folder: String = Game.outfit(id).folder
	if not _pictures.has(folder):
		_pictures[folder] = load("res://assets/characters/%s/player.png" % folder)
		var info: Dictionary = Game.read_json("res://assets/characters/%s/player.json" % folder)
		_frames[folder] = Rect2(info.foot[0], info.foot[1], info.frame[0], info.frame[1])
	var f: Rect2 = _frames[folder]
	var part := Rect2(f.position.x - 16, [0, 7, 14][view] * f.size.y + f.position.y - 57, 32, 58)
	if f.size.x > 64.0:      # a long cape: as much of it as the frame can hold
		var wide := floorf(minf((r.size.x - 4.0) / times, 100.0))
		part = Rect2(f.position.x + 18 - wide, part.position.y - 4, wide, floorf(minf(62.0, (r.size.y - 2.0) / times)))
	var s := part.size * times
	draw_texture_rect_region(_pictures[folder], Rect2((r.get_center() - s / 2.0).round(), s), part)


func _clothes() -> void:
	var o := Game.outfit(player.outfits[cursor])
	var x := 292.0
	draw_rect(Rect2(x, 82, 292, 186), Color("272039").lerp(Color("5a4a7c"), _flash * 0.6))
	_text(Vector2(x + 10, 103), o.name, UiKit.HEADING, 18, UiKit.INK)
	var long: bool = _frames.has(o.folder) and _frames[o.folder].size.x > 64.0      # one picture with the whole cape instead of three without it
	for i in 1 if long else 3:
		var r := Rect2(x + 8 + i * 70, 114, 206 if long else 66, 126 if long else 124)
		draw_rect(r, Color("201a30"))
		_figure(o.id, r, 2.0, i)
	draw_multiline_string(UiKit.BODY, Vector2(x + 222, 126), o.text, HORIZONTAL_ALIGNMENT_LEFT, 66, 16, -1, UiKit.MUTED)
	if o.id == player.outfit:
		_text(Vector2(x + 10, 258), "You are wearing this", UiKit.BODY, 16, Color("9fe0b0"))
	else:
		var kx := KeyCaps.draw_key(self, Vector2(x + 10, 248), Game.key_name("interact"))
		_text(Vector2(kx + 5, 258), "Put this on", UiKit.BODY, 16, UiKit.INK)


func _details() -> void:
	var w := chosen()
	var held := player.owned[cursor] == player.weapon_index
	var x := 292.0
	draw_rect(Rect2(x, 82, 292, 186), Color("272039").lerp(Color("5a4a7c"), _flash * 0.6))
	var pic := Vector2(x + 44, 176)
	draw_rect(Rect2(x + 8, 114, 72, 124), Color("201a30"))
	var tall: Vector2 = _tex(w.id).get_size()
	var times := 2.0 if tall.y <= 60.0 and tall.x <= 34.0 else 1.0
	_picture(w.id, pic - Vector2(14 if _is_pair(w) else 0, 0), times)
	if _is_pair(w):
		_picture(w.off_hand, pic + Vector2(16, 0), times)
	_text(Vector2(x + 10, 103), w.name, UiKit.HEADING, 18, Color("ffd577") if w.get("high_class", false) else UiKit.INK)
	if w.get("high_class", false):
		_text(Vector2(x + 212, 258), "Legendary" if w.get("legendary", false) else "High class", UiKit.BODY, 16, Color("ffd577"))
	var y := 126.0
	for row: Array in [["Damage", w.damage / 40.0], ["Speed", w.speed / 1.5], ["Reach", (w.reach - 24.0) / 40.0], ["Push", w.knockback / 230.0]]:
		_text(Vector2(x + 92, y + 8), row[0], UiKit.BODY, 16, UiKit.MUTED)
		for i in 10:
			draw_rect(Rect2(x + 146 + i * 13, y, 11, 7), UiKit.ACCENT if i < maxi(1, roundi(clampf(row[1], 0.0, 1.0) * 10.0)) else Color("3a3150"))
		y += 18.0
	y += 4.0
	for line: String in traits(w):
		draw_rect(Rect2(x + 93, y + 1, 5, 5), Color("9fe0b0"))
		_text(Vector2(x + 104, y + 8), line, UiKit.BODY, 16, UiKit.INK)
		y += 15.0
	if held:
		_text(Vector2(x + 10, 258), "In your hand", UiKit.BODY, 16, Color("9fe0b0"))
	else:
		var kx := KeyCaps.draw_key(self, Vector2(x + 10, 248), Game.key_name("interact"))
		_text(Vector2(kx + 5, 258), "Take this weapon", UiKit.BODY, 16, UiKit.INK)


## What makes this weapon different, in plain words.
static func traits(w: Dictionary) -> Array[String]:
	var out: Array[String] = []
	if w.has("off_hand"):
		out.append("Every blow hits twice")
	if w.has("pull"):
		out.append("Pulls small enemies to you")
	if w.get("heavy", false):
		out.append("Breaks the guard of big ogres")
	if float(w.get("breaks", 0.0)) >= 1.0:
		out.append("Shakes the ground")
	if w.get("ability", "") == "spikes":
		out.append("%s raises rocks (%d mana)" % [Game.key_name("ability"), int(w.ability_mana)])
	if w.get("ability", "") == "lava":
		out.append("Right click or %s: a stream of lava" % Game.key_name("ability"))
		out.append("%d mana, straight ahead" % int(w.ability_mana))
	if w.get("ability", "") == "water":
		out.append("Right click or %s: a stream of water" % Game.key_name("ability"))
		out.append("%d mana, pushes them away" % int(w.ability_mana))
		out.append("Fire does not like it")
	if w.get("ability", "") == "souls" and int(w.soul_count) == 1:
		out.append("Right click or %s: calls one ghost" % Game.key_name("ability"))
		out.append("%d mana, it hunts by itself" % int(w.ability_mana))
	if w.get("ability", "") == "open_ground":
		out.append("Right click or %s: opens the ground" % Game.key_name("ability"))
		out.append("%d mana, the shadows hold them" % int(w.ability_mana))
	if w.get("ability", "") == "seal":
		out.append("Right click or %s: a big wax seal" % Game.key_name("ability"))
		out.append("%d mana, who stands on it is stuck" % int(w.ability_mana))
	if w.get("ability", "") == "lily_light":
		out.append("Right click or %s: warm light" % Game.key_name("ability"))
		out.append("%d mana, they fall asleep, you heal" % int(w.ability_mana))
	if w.get("ability", "") == "vines":
		out.append("Right click or %s: vine slam" % Game.key_name("ability"))
		out.append("%d mana, vines hold the enemy" % int(w.ability_mana))
		out.append("No other mana weapon with it")
	return out


func _supplies() -> void:
	var x := 292.0
	for row: Array in [[0, player.potions_health, "potion_health", "healing"], [1, player.potions_mana, "potion_mana", "mana"]]:
		draw_texture(_potions[row[0]], Vector2(x, 316 - _potions[row[0]].get_height()))
		_text(Vector2(x + 28, 300), "%d %s" % [row[1], row[3]], UiKit.BODY, 16, UiKit.INK if row[1] > 0 else UiKit.DIM)
		KeyCaps.draw_key(self, Vector2(x + 28, 304), Game.key_name(row[2]))
		x += 92.0
	var close_x := KeyCaps.draw_key(self, Vector2(536, 304), Game.key_name("inventory"))
	_text(Vector2(close_x + 5, 314), "close", UiKit.BODY, 16, UiKit.MUTED)
