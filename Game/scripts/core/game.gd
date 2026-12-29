extends Node
## Global state: input map, data tables, save file and scene changes.

## The beta has a save of its own, so it never touches the one of the full game.
const SAVE_FULL := "user://save.json"
const SAVE_BETA := "user://save_beta.json"
var SAVE_PATH := SAVE_BETA if OS.has_feature("beta") else SAVE_FULL
const MENU_SCENE := "res://scenes/ui/main_menu.tscn"
const TEST_ROOM_SCENE := "res://scenes/world/test_room.tscn"
const INTRO_SCENE := "res://scenes/ui/intro.tscn"
const SAVE_VERSION := 2
const DISCORD := "https://discord.gg/mspCU63H3"

## action -> physical keys (US positions, so AZERTY and QWERTY keyboards use the same fingers), mouse button, gamepad button
const ACTIONS := {
	"move_left": [[KEY_A, KEY_LEFT], 0, -1], "move_right": [[KEY_D, KEY_RIGHT], 0, -1],
	"move_up": [[KEY_W, KEY_UP], 0, -1], "move_down": [[KEY_S, KEY_DOWN], 0, -1],
	"sprint": [[KEY_SHIFT], 0, JOY_BUTTON_LEFT_STICK],
	"attack": [[KEY_J], MOUSE_BUTTON_LEFT, JOY_BUTTON_X], "ability": [[KEY_K], MOUSE_BUTTON_RIGHT, JOY_BUTTON_Y],
	"potion_health": [[KEY_1], 0, JOY_BUTTON_LEFT_SHOULDER], "potion_mana": [[KEY_2], 0, JOY_BUTTON_RIGHT_SHOULDER],
	"interact": [[KEY_E], 0, JOY_BUTTON_A], "full_map": [[KEY_M, KEY_SEMICOLON], 0, JOY_BUTTON_DPAD_DOWN], "next_weapon": [[KEY_Q], 0, JOY_BUTTON_B],
	"inventory": [[KEY_I], 0, JOY_BUTTON_DPAD_UP],
	"enemy_menu": [[KEY_TAB], 0, JOY_BUTTON_BACK], "next_enemy": [[KEY_N], 0, -1],
	"reset_room": [[KEY_R], 0, JOY_BUTTON_RIGHT_STICK], "toggle_ai": [[KEY_T], 0, -1],
	"lineup": [[KEY_L], 0, -1], "hurt_self": [[KEY_H], 0, -1], "refill": [[KEY_G], 0, -1],
	"next_hud": [[KEY_V], 0, -1], "next_weather": [[KEY_Y], 0, -1], "toggle_help": [[KEY_F1], 0, -1], "pause": [[KEY_ESCAPE, KEY_P], 0, JOY_BUTTON_START],
}

var regions: Array = []
var enemies: Dictionary = {}      # id -> data row
var enemy_order: Array[String] = []
var weapons: Array = []
var ability: Dictionary = {}
var weapon_sprites: Dictionary = {}
var npcs: Dictionary = {}
var hud_plates: Array = []
## Islands of the world map with their levels, in the order of the story (data/world.json).
var islands: Array = []
## Quests (data/quests.json) and clothes (data/outfits.json).
var quests: Dictionary = {}
var outfits: Array = []
## Only in the beta: where it ends, and what it says there.
var beta: Dictionary = {}
## Story progress: what is saved. weapon ids carried, the one in hand, finished levels, HUD design.
var progress: Dictionary = {}
## Marker where the player appears in the next place, for ways that are not the road. Empty = at the start.
var arrival := ""


## The public version: only the first island, no test room, nothing of the ending.
func is_release() -> bool:
	return OS.has_feature("island1")


## The beta that goes round, on the website and as its own exe: only up to the first boss (data/beta.json).
func is_beta() -> bool:
	return OS.has_feature("beta")


## Who played the beta goes on in the full game where the beta stopped. Never the other way round.
func _take_over_save() -> void:
	if not is_beta() and not FileAccess.file_exists(SAVE_PATH) and FileAccess.file_exists(SAVE_BETA):
		DirAccess.copy_absolute(SAVE_BETA, SAVE_PATH)


## The places behind the last one stay on the map, but the beta does not have them.
func _end_of_beta() -> void:
	beta = read_json("res://data/beta.json")
	var there := true
	for island: Dictionary in islands:
		for n: Dictionary in island.nodes:
			if not there or n.kind == "secret":
				n.scene = ""
			there = there and n.id != beta.last


func _enter_tree() -> void:
	_take_over_save()
	if is_beta():
		get_tree().root.title = "Ashes of Eternity (beta)"
	_build_input_map()
	var table: Dictionary = read_json("res://data/enemies.json")
	regions = table.regions
	for row: Dictionary in table.enemies:
		enemies[row.id] = row
		enemy_order.append(row.id)
	var w: Dictionary = read_json("res://data/weapons.json")
	weapons = w.playable
	ability = w.ability
	weapon_sprites = read_json("res://assets/weapons/weapon_sprites.json")
	npcs = read_json("res://data/npcs.json")
	hud_plates = read_json("res://assets/ui/hud/hud_plates.json")
	quests = read_json("res://data/quests.json")
	outfits = read_json("res://data/outfits.json")
	islands = read_json("res://data/world.json").islands
	if is_beta():
		_end_of_beta()
	if FileAccess.file_exists("res://data/ending.json"):      # left out of the public version
		var last: Dictionary = read_json("res://data/ending.json")
		for row: Dictionary in last.enemies:
			enemies[row.id] = row
			enemy_order.append(row.id)
		weapons.append_array(last.weapons)
		outfits.append_array(last.outfits)
		npcs.merge(last.npcs)
	progress = fresh_progress()
	if OS.has_feature("web"):
		_ask_web_keys()


static func read_json(path: String) -> Variant:
	return JSON.parse_string(FileAccess.get_file_as_string(path))


func _build_input_map() -> void:
	for action: String in ACTIONS:
		if InputMap.has_action(action):
			continue
		InputMap.add_action(action, 0.3)
		var def: Array = ACTIONS[action]
		for key: Key in def[0]:
			var ev := InputEventKey.new()
			ev.physical_keycode = key
			InputMap.action_add_event(action, ev)
		if def[1] != 0:
			var mb := InputEventMouseButton.new()
			mb.button_index = def[1]
			InputMap.action_add_event(action, mb)
		if def[2] != -1:
			var jb := InputEventJoypadButton.new()
			jb.button_index = def[2]
			InputMap.action_add_event(action, jb)
	for pair in [["move_left", JOY_AXIS_LEFT_X, -1.0], ["move_right", JOY_AXIS_LEFT_X, 1.0], ["move_up", JOY_AXIS_LEFT_Y, -1.0], ["move_down", JOY_AXIS_LEFT_Y, 1.0]]:
		var jm := InputEventJoypadMotion.new()
		jm.axis = pair[1]
		jm.axis_value = pair[2]
		InputMap.action_add_event(pair[0], jm)


## Name of the key as printed on the player's own keyboard (Z on AZERTY, W on QWERTY).
func key_name(action: String) -> String:
	var physical: Key = ACTIONS[action][0][0]
	if physical >= KEY_0 and physical <= KEY_9:
		return OS.get_keycode_string(physical)
	var code := physical
	if OS.has_feature("web"):
		code = _web_keys.get(physical, physical)
	elif DisplayServer.get_name() != "headless":
		var mapped := DisplayServer.keyboard_get_keycode_from_physical(physical)
		if mapped != KEY_NONE:
			code = mapped
	if physical == KEY_M and (code < KEY_A or code > KEY_Z):      # on AZERTY the M is where QWERTY has the semicolon, both work
		return "M"
	return {"Escape": "Esc"}.get(OS.get_keycode_string(code), OS.get_keycode_string(code))


## A browser does not say which letters are on the keys. The page asks for it where it can (window.gameKeys), and every key that is pressed tells its own.
var _web_keys := {}


func _ask_web_keys() -> void:
	var told: Variant = JavaScriptBridge.eval("JSON.stringify(window.gameKeys || {})", true)
	var list: Variant = JSON.parse_string(str(told)) if told != null else null
	if list is Dictionary:
		for k: String in list:
			_web_keys[OS.find_keycode_from_string(k)] = OS.find_keycode_from_string(list[k])


func _input(event: InputEvent) -> void:
	if event is InputEventKey and OS.has_feature("web") and event.keycode >= KEY_A and event.keycode <= KEY_Z:
		_web_keys[event.physical_keycode] = event.keycode


# --- save file -------------------------------------------------------------

func fresh_progress() -> Dictionary:
	return {"version": SAVE_VERSION, "weapons": ["sword_basic"], "weapon": "sword_basic", "completed": [], "hud_tier": 0, "outfits": ["traveler"], "outfit": "traveler", "room": {}, "potions": [3, 3], "tally": {}, "things": [], "kept": {}, "drops": {}, "wanderer": 0, "ash_helm": false, "azrael": 0, "landing": 0, "letters": 0, "letter_a": 0, "letter_b": 0, "letter_c": 0, "letter_d": 0, "reader": "", "factory": "", "house": 0}


func outfit(id: String) -> Dictionary:
	for o: Dictionary in outfits:
		if o.id == id:
			return o
	return outfits[0]


## Two clothes change with the story: the Ashbound Armor gets its helmet, and the wanderer's garb loses its key ("more" in data/outfits.json).
func dress_up() -> void:
	for o: Dictionary in outfits:
		if not o.has("more"):
			continue
		if not o.has("first"):
			o.first = {"folder": o.folder, "text": o.text}
		var on: bool = progress.get("ash_helm", false) if o.id == "ashbound" else int(progress.get("wanderer", 0)) >= 2
		o.merge(o.more if on else o.first, true)


func has_save() -> bool:
	return not read_save().is_empty()


func read_save() -> Dictionary:
	if not FileAccess.file_exists(SAVE_PATH):
		return {}
	var data: Variant = JSON.parse_string(FileAccess.get_file_as_string(SAVE_PATH))
	if not data is Dictionary or int(data.get("version", 0)) != SAVE_VERSION:
		return {}
	return data


func save_progress() -> void:
	var f := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if f:
		f.store_string(JSON.stringify(progress, "  "))


func new_game() -> void:
	progress = fresh_progress()
	dress_up()
	save_progress()
	change_scene(INTRO_SCENE)


## You stopped in the middle of a long quest: Continue brings you back to that place. "" = go on with the story.
func quest_place() -> String:
	var id := String(progress.room.get("level", ""))
	var busy := false
	if not is_beta():
		match id:
			"garden", "old_house": busy = HouseQuest.is_on() and HouseQuest.step() < HouseQuest.Step.DONE
			"lost_letters": busy = LettersQuest.is_on() and LettersQuest.step() < LettersQuest.Step.READ
			"cold_floor": busy = LettersQuest.is_on() and not LettersQuest.delivered("b")
	return "res://scenes/world/%s.tscn" % id if busy else ""


func continue_game() -> void:
	load_progress()
	if quest_place() != "":
		change_scene(quest_place())
		return
	var next := next_level()
	if can_play(next):
		change_scene(next.scene)


## Progress as it is in the save file, without starting the game. The start screen uses it for the map.
func load_progress() -> void:
	progress = fresh_progress()
	progress.merge(read_save(), true)
	# up to 0.16 the Star Eater was yours after the forge. Now it sleeps until the third island.
	if "star_eater" in progress.weapons and not progress.get("star_awake", false):
		progress.weapons = progress.weapons.map(func(id: String) -> String: return "star_asleep" if id == "star_eater" else id)
	if progress.weapon not in progress.weapons:
		progress.weapon = "star_asleep" if "star_asleep" in progress.weapons else progress.weapons[0]
	if progress.outfit not in progress.outfits:      # stopped in the middle of a scene
		progress.outfit = progress.outfits[-1]
	dress_up()


# --- order of the levels ----------------------------------------------------

## Every level and boss in story order. Secret places are not part of the road.
func story() -> Array:
	var all := []
	for island: Dictionary in islands:
		all.append_array(island.nodes.filter(func(n: Dictionary) -> bool: return n.kind != "secret"))
	return all


func level_row(id: String) -> Dictionary:
	for island: Dictionary in islands:
		for n: Dictionary in island.nodes:
			if n.id == id:
				return n
	return {}


func island_of(id: String) -> Dictionary:
	for island: Dictionary in islands:
		if island.nodes.any(func(n: Dictionary) -> bool: return n.id == id):
			return island
	return islands[0]


func is_done(id: String) -> bool:
	return id in progress.completed


## First level that is not finished yet: this is where Continue goes. Empty when the whole story is done.
func next_level() -> Dictionary:
	for n: Dictionary in story():
		if not is_done(n.id):
			return n
	return {}


## The level that follows this one. Empty after the last one.
func level_after(id: String) -> Dictionary:
	var all := story()
	for i in all.size() - 1:
		if all[i].id == id:
			return all[i + 1]
	return {}


## The one before it. Empty for the first.
func level_before(id: String) -> Dictionary:
	var all := story()
	for i in range(1, all.size()):
		if all[i].id == id:
			return all[i - 1]
	return {}


## Reached and really built.
func can_play(n: Dictionary) -> bool:
	return is_reached(n) and n.scene != ""


## King Gorath has been beaten: from now on everybody on his island talks about it.
func is_king_beaten() -> bool:
	if is_done("palace"):
		return true
	var here := get_tree().current_scene as Level
	return here != null and here.fight is KingFight and here.fight.is_won()


func is_reached(n: Dictionary) -> bool:
	return not n.is_empty() and (is_done(n.id) or n.id == next_level().get("id", ""))


## An island opens when everything on the islands before it is finished.
func is_island_open(island: Dictionary) -> bool:
	if is_beta() and island.id != "ironfang":
		return false
	var next := next_level()
	return next.is_empty() or island.nodes.any(func(n: Dictionary) -> bool: return is_done(n.id) or n.id == next.id)


## How far you are on an island, 0 to 1: every place, the hidden one and every mission counts the same. A mission grows with its steps.
func island_progress(island: Dictionary) -> float:
	var all := 0.0
	var got := 0.0
	for n: Dictionary in island.nodes:
		all += 1.0
		got += float(is_done(n.id))
	if island.id == "ironfang":
		var at := Errands.step() if Errands.is_on() else 0
		for m: Array in Errands.MISSIONS:
			all += 1.0
			got += clampf(float(at - m[0]) / float(m[1] - m[0]), 0.0, 1.0)
	return got / maxf(1.0, all)


func level_title(n: Dictionary) -> String:
	if n.kind == "secret" and not is_done(n.id):
		return "Hidden place"
	if int(n.level) == 0:
		return n.name
	if n.name == "":
		return "Level %d, place %d" % [n.level, n.place]
	return "Level %d: %s" % [n.level, n.name]


## A level is three places on an island. Only after the third one it is finished.
func places_of(n: Dictionary) -> Array:
	for island: Dictionary in islands:
		if n in island.nodes:
			return island.nodes.filter(func(o: Dictionary) -> bool: return o.level == n.level)
	return []


func is_last_place(n: Dictionary) -> bool:
	return n.is_empty() or int(n.level) == 0 or places_of(n).back().id == n.id


func complete_level(id: String) -> void:
	if id not in progress.completed:
		progress.completed.append(id)
	save_progress()


func weapon_name(id: String) -> String:
	for w: Dictionary in weapons:
		if w.id == id:
			return w.name
	return id


func change_scene(path: String) -> void:
	get_tree().paused = false
	get_tree().change_scene_to_file(path)
