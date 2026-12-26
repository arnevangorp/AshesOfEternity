class_name Inventory
extends Control
## What you carry: page one is the weapon in your hand, page two your clothes. Also shows your potions. The game stands still meanwhile.

signal closed

const KeyCaps := preload("res://scripts/ui/controls_help.gd")
const COLUMNS := 4
const ROWS := 3
const CELL := Vector2(48, 58)
const GRID := Vector2(56, 82)
const BOX := Rect2(40, 34, 560, 292)
const WAYS := {"move_left": Vector2i.LEFT, "move_right": Vector2i.RIGHT, "move_up": Vector2i.UP, "move_down": Vector2i.DOWN}

var player: Player
var cursor := 0
## 0 weapons, 1 armor
var page := 0
var _t := 0.0
var _flash := 0.0
var _potions: Array[Texture2D] = []
## Pictures stay loaded here: a texture that is only used for one drawing would be gone before it is on screen.
var _pictures: Dictionary = {}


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


func count() -> int:
	return player.owned.size() if page == 0 else player.outfits.size()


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
		for k in count():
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
	return Rect2(GRID + Vector2(k % COLUMNS, k / COLUMNS) * (CELL + Vector2(6, 6)), CELL)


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
	for k in COLUMNS * ROWS:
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
	if page == 0:
		_details()
	else:
		_clothes()
	_supplies()


func _weapon_cell(k: int, r: Rect2) -> void:
	var w: Dictionary = Game.weapons[player.owned[k]]
	var tall: Vector2 = _tex(w.id).get_size()
	_picture(w.id, r.get_center() - Vector2(6 if w.has("off_hand") else 0, 0), 1.0 if tall.y <= 54.0 else 54.0 / tall.y)
	if w.has("off_hand"):
		_picture(w.off_hand, r.get_center() + Vector2(8, 0), 1.0)


## The traveler in these clothes, seen from the front (view 0), the back (1) or the side (2).
func _figure(id: String, r: Rect2, times: float, view := 0) -> void:
	var folder: String = Game.outfit(id).folder
	if not _pictures.has(folder):
		_pictures[folder] = load("res://assets/characters/%s/player.png" % folder)
	var part := Rect2(16, [0, 7, 14][view] * 64 + 5, 32, 58)
	var s := part.size * times
	draw_texture_rect_region(_pictures[folder], Rect2((r.get_center() - s / 2.0).round(), s), part)


func _clothes() -> void:
	var o := Game.outfit(player.outfits[cursor])
	var x := 292.0
	draw_rect(Rect2(x, 82, 292, 186), Color("272039").lerp(Color("5a4a7c"), _flash * 0.6))
	_text(Vector2(x + 10, 103), o.name, UiKit.HEADING, 18, UiKit.INK)
	for i in 3:
		var r := Rect2(x + 8 + i * 70, 114, 66, 124)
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
	_picture(w.id, pic - Vector2(14 if w.has("off_hand") else 0, 0), times)
	if w.has("off_hand"):
		_picture(w.off_hand, pic + Vector2(16, 0), times)
	_text(Vector2(x + 10, 103), w.name, UiKit.HEADING, 18, Color("ffd577") if w.get("high_class", false) else UiKit.INK)
	if w.get("high_class", false):
		_text(Vector2(x + 212, 258), "High class", UiKit.BODY, 16, Color("ffd577"))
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
		out.append("Two weapons, every blow hits twice")
	if w.get("heavy", false):
		out.append("Breaks the guard of big ogres")
	if w.get("quake", false):
		out.append("Shakes the ground")
	if w.get("ability", "") == "spikes":
		out.append("%s raises rocks (%d mana)" % [Game.key_name("ability"), int(w.ability_mana)])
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
