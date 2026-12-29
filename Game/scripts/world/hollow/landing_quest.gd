class_name LandingQuest
extends Node
## Easter egg mission, only after Vorath, and nothing on the map tells about it. The Knot-Keeper on the big bridge of The Burnt Village -> the chief -> the one boat at Last Hearth, that asks where to go ->
## the Forgotten Landing with The Unclaimed and the Staff of Shadows -> the woman on the hill -> back to the chief. She is his wife; you only find out when she says it.
## The Old Wanderer, the older yous and the boatman talk about it as well. Words: data/landing.json. A level makes one of these in every place of PLACES.

enum Step { NONE, RIVER, CHIEF, BEATEN, ORLA, HOME }

const PLACES := ["ashen_1", "level_1", "level_5", "hollow_1", "landing"]
const PERSON := preload("res://scenes/actors/npc.tscn")
const ISLAND := "res://scenes/world/landing.tscn"
const VILLAGE := "res://scenes/world/level_1.tscn"
const HEARTH := "res://scenes/world/level_5.tscn"
const BRIDGE := Vector2(2572, 1470)

static var words: Dictionary = {}
static var _heard := {}
var level: Level
var _bars := FilmBars.new()
var _busy := false
var _said := {}
var _orla: Npc
var _lies: Sprite2D
var _boat: Node2D


static func step() -> int:
	return int(Game.progress.get("landing", 0))


static func is_on() -> bool:
	return Game.is_done("hollow_secret") and not Game.is_beta()


static func go(in_level: Level, to: int) -> void:
	Game.progress.landing = maxi(step(), to)
	in_level.save_state()


func begin(in_level: Level) -> void:
	level = in_level
	if words.is_empty():
		words = Game.read_json("res://data/landing.json")
	Game.npcs.npc_orla.name = "Orla" if step() >= Step.HOME else words.nobody      # you only hear her name when the chief says it
	level.get_node("Hud").add_child(_bars)
	level.get_node("Hud").move_child(_bars, 0)
	match level.level_id:
		"ashen_1":
			_person("npc_knots", "KnotKeeper", BRIDGE)
		"level_1":
			if step() == Step.ORLA:
				_come_home.call_deferred()
			elif step() >= Step.HOME:
				_orla = _person("npc_orla", "Orla", _chief().position + Vector2(-38, 5))
		"level_5":
			if step() >= Step.CHIEF:
				_boat = level.world.get_node("Boat")
				_boat.remove_from_group("interactable")
				StorySpot.put(level.world, _boat.position, 56.0, func() -> String: return "" if _busy else words.boat, _where_to)
		"landing":
			_begin_island()


func _person(id: String, node: String, at: Vector2) -> Npc:
	var n: Npc = PERSON.instantiate()
	n.npc_id = id
	n.name = node
	n.position = at
	level.world.add_child(n)
	return n


func _chief() -> Npc:
	return level.world.get_node("Chief")


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _scene(on: bool) -> void:
	_busy = on
	_bars.roll(on)
	level.player.controls_enabled = not on
	level.player.velocity = Vector2.ZERO
	level.hud.set_quiet(on)
	if not on:
		level.look_at_spot = Vector2.INF


## The lines of somebody for where you are in the story: the last step that has some. Everybody says it once, then goes on with his own things; `stay` people keep to it.
func _lines(who: Npc) -> Array:
	var mine: Dictionary = words.people.get(who.npc_id, {})
	for s in range(step(), -1, -1):
		var key := String(Step.keys()[s]).to_lower()
		if mine.has(key):
			return [key, mine[key]]
	return []


func wants(who: Npc) -> bool:
	if _busy:
		return true
	var l := _lines(who)
	return not l.is_empty() and (who.npc_id in words.stay or not _heard.has(who.npc_id + l[0]))


func talk(who: Npc) -> void:
	if _busy:
		return
	var l := _lines(who)
	var key: String = who.npc_id + l[0]
	if _heard.has(key) and who.npc_id in words.stay:      # afterwards one line at a time
		var more: Array = words.after.get(key, [l[1][-1]])
		_said[key] = int(_said.get(key, -1)) + 1
		level.talk(who, [more[_said[key] % more.size()]])
		return
	level.talk(who, l[1], func() -> void:
		_heard[key] = true
		if who.npc_id == "npc_knots" and step() == Step.NONE:
			go(level, Step.RIVER)
		elif who.npc_id == "npc_chief" and step() == Step.RIVER:
			go(level, Step.CHIEF)
			Audio.play("pickup")
			level.goal.announce(words.quest, false, 10.0))


# --- the boat ----------------------------------------------------------------------------

func _where_to() -> void:
	_busy = true
	level.player.controls_enabled = false
	level.player.velocity = Vector2.ZERO
	var ask := LevelComplete.new()
	level.get_node("Menus").add_child(ask)
	ask.chosen.connect(_chosen.bind(ask))
	ask.open(words.where, words.where_note if step() == Step.CHIEF else "", [["cave", "The Gold Cave"], ["island", "The Forgotten Landing" if step() >= Step.BEATEN else "? ? ?"], ["stay", "Stay here"]], 420)


func _chosen(id: String, ask: LevelComplete) -> void:
	ask.queue_free()
	_busy = false
	level.player.controls_enabled = true
	if id == "cave":
		_boat.interact(level)
	elif id == "island":
		_sail(ISLAND, "BoatSpot")


func _sail(to: String, arrive: String) -> void:
	Audio.play("unlock")
	Burst.spawn(level.world, level.player.position + Vector2(0, -30), Color("c8c0ff"), 26, 90.0, true)
	level.travel(to, arrive)


# --- the island --------------------------------------------------------------------------

func _begin_island() -> void:
	var w := level.world
	Audio.weather.call_deferred("wind")
	var boat := Sprite2D.new()
	boat.texture = DeadFx.BOATS
	boat.region_enabled = true
	boat.region_rect = Rect2(260, 0, 65, 55)
	boat.scale = Vector2(2, 2)
	boat.flip_h = true
	boat.position = w.get_node("YourBoat").position
	boat.offset.y = -27.0
	w.add_child(boat)
	StorySpot.put(w, w.get_node("BoatSpot").position + Vector2(26, 34), 62.0, _boat_label, _boat_act)
	var at: Vector2 = w.get_node("OrlaSpot").position
	if step() < Step.ORLA:
		_lies = Sprite2D.new()
		_lies.texture = load("res://assets/environment/landing/orla_lies.png")
		_lies.position = at
		_lies.offset.y = -21.0
		w.add_child(_lies)
		StorySpot.put(w, at + Vector2(0, 12), 60.0, func() -> String: return words.look if step() == Step.BEATEN and not _busy else "", _wake)
	elif step() == Step.ORLA:
		_orla = _person("npc_orla", "Orla", w.get_node("BoatSpot").position + Vector2(-26, 16))
	if step() == Step.CHIEF and not level.fight.seen:
		level.goal.announce(words.arrive, false, 6.0)


func _boat_label() -> String:
	if _busy or level.fight.part in [BossFight.Part.SCENE, BossFight.Part.FIGHT]:
		return ""
	return words.bring if step() == Step.ORLA else words.back


func _boat_act() -> void:
	if step() == Step.BEATEN and level.fight._reward_left():
		level.show_dialogue("", words.staff_left)
	elif step() == Step.ORLA:
		if level.fight._reward_left():
			level.show_dialogue("", words.staff_left)
			return
		_busy = true
		level.player.controls_enabled = false
		level.talk(_orla, words.sail, func() -> void: _sail(VILLAGE, ""))
	else:
		_sail(HEARTH, "BoatSpot")


## You think she is dead. Then she asks something.
func _wake() -> void:
	_scene(true)
	level.goal.announce("", true, 0.0)
	level.look_at_spot = _lies.position + Vector2(0, -16)
	var p := level.player
	p.aim = (_lies.position - p.position).normalized()
	p._face(p.aim)
	Audio.music("")
	await _wait(1.6)
	var voice := Voice.new()
	voice.called = words.nobody
	voice.position = _lies.position
	level.world.add_child(voice)
	level.talk(voice, words.wake, func() -> void:
		Audio.music("music_orla")
		await _wait(0.7)
		_orla = _person("npc_orla", "Orla", _lies.position + Vector2(-6, 14))
		_orla.modulate.a = 0.0
		Audio.play("heal", 0.0)
		create_tween().tween_property(_orla, "modulate:a", 1.0, 0.9)
		create_tween().tween_property(_lies, "modulate:a", 0.0, 0.9)
		await _wait(1.8)
		level.talk(_orla, words.up, _down_to_the_boat))


## She goes ahead, slowly. When it is light again she stands beside the boat.
func _down_to_the_boat() -> void:
	go(level, Step.ORLA)
	_scene(true)
	level.fade.close_on(level.player_screen_position, func() -> void:
		_orla.position = level.world.get_node("BoatSpot").position + Vector2(-26, 16)
		level.player.position = level.world.get_node("BoatSpot").position + Vector2(-4, -46)
		level.look_at_spot = Vector2.INF
		level.player.camera.reset_smoothing()
		level.fade.open_on(level.player_screen_position)
		_scene(false)
		level.goal.announce(words.home, false, 9.0))


# --- home --------------------------------------------------------------------------------

## She walks past you, straight to him.
func _come_home() -> void:
	var c := _chief()
	var p := level.player
	level.goal.announce("", true, 0.0)
	_scene(true)
	for n: Node in get_tree().get_nodes_in_group("interactable"):      # nobody shouts now
		if n is Npc:
			n._called = true
	p.position = c.position + Vector2(-64, 34)
	p.aim = Vector2.RIGHT
	p._face(Vector2.RIGHT)
	level.look_at_spot = c.position + Vector2(-40, -26)
	p.camera.reset_smoothing()
	Audio.music("")
	_orla = _person("npc_orla", "Orla", c.position + Vector2(-236, 44))
	await _wait(1.2)
	await _say(c, words.scene[0])
	await _wait(0.5)
	_orla.visual.play("walk_side")
	var step_by := create_tween()
	step_by.tween_property(_orla, "position", c.position + Vector2(-112, 6), 2.6)
	step_by.tween_property(_orla, "position", c.position + Vector2(-38, 5), 1.9)
	await _wait(2.4)
	p.aim = Vector2.UP
	p._face(Vector2.UP)
	await _wait(2.2)
	_orla.visual.play("idle_side")
	Audio.music("music_orla")
	c.visual.flip_h = true
	c.visual.offset.x = c.visual.foot.x - c.visual.meta.frame[0]
	await _wait(2.4)
	for i in range(1, words.scene.size()):
		if words.scene[i][0] == "orla":
			Game.npcs.npc_orla.name = "Orla"
		await _say(_orla if words.scene[i][0] == "orla" else c, words.scene[i])
		await _wait(0.5)
	await _wait(1.2)
	Game.progress.landing = Step.HOME
	Game.complete_level("landing")
	_heard["npc_chieforla"] = true
	level.save_state()
	_scene(false)
	await _wait(20.0)
	if is_inside_tree():
		Audio.music(level.music)


func _say(who: Npc, row: Array) -> void:
	var read := [false]
	level.talk(who, row.slice(1), func() -> void: read[0] = true)
	while not read[0]:
		await get_tree().process_frame


## Somebody who only talks, and is a picture for the rest.
class Voice extends Node2D:
	var called := ""

	func speaker() -> String:
		return called

	func set_talking(on: bool) -> void:
		if not on:
			queue_free()
