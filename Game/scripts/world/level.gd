class_name Level
extends GameRoom
## A story level. Only what you need is on screen: bars, potions, weapon.
## Falling down puts you back at the entrance; found weapons are kept.

@export var level_id := "level_1"
@export var level_name := ""
## Blocked rectangles from a data file. Leave empty when tiles and props do the blocking.
@export var walls_file := ""
@export var level_size := Vector2i(1280, 720)
## Shown at the start and in the pause menu.
@export var objective := ""
@export var music := "music_room"
## "" = by chance. Places that have their own sky fill in sun, rain, storm or none.
@export var fixed_weather := ""
## Caves you can look into: no rain falls there.
@export var dry: Array[Rect2] = []
## Guards who keep the exit shut until all of them kneel. A quest, if there is one, has to be done as well.
@export var gatekeepers: Array[NodePath] = []

## A film (see Films) that is shown when you walk out at the end.
@export var end_film := ""
## A film that is shown the first time you come in.
@export var start_film := ""

var finished := false
var goal: Objective
var map: WorldMap
## The task of this level (node "Quest"), or null.
var quest: Quest
## Sneaking (node "Stealth"), or null.
var stealth: Stealth
## The boss of this level (node "BossFight"), or null.
var fight: BossFight
## Chosen when you come in, never changes while you are here.
var weather: Weather
## The house the player is in, or null.
var inside: HouseRoom
## What was already taken from drawers and crates in this level.
var found_things := {}
var _back_to := Vector2.ZERO
## The missions after the King, or null.
var errands: Errands
## The secret quest of the old wanderer, or null.
var wanderer: WandererQuest
## The easter egg mission after Vorath, or null.
var landing: LandingQuest
## The two long quests: the letters of Emil, and the house of the old Death. Or null.
var letters: LettersQuest
var house: HouseQuest
var _moving := false
var _here := 0.0      # seconds in this place
var _gate_waits := false      # you came back through this gate and still hold the key: it does not take you through again
## This place was finished before: you are visiting. Nobody fights any more, everything stays as it was.
var visiting := false
var _fresh := false        # true = forget what was done here, the level starts from the beginning
var _guards: Array[Enemy] = []


func _room_ready() -> void:
	Audio.music(music)
	help.queue_free()
	help = null
	_build_walls()
	for id: String in Game.progress.weapons:
		player.give_weapon(id, id == Game.progress.weapon)
	player.outfits.assign(Game.progress.outfits)
	player.set_outfit(Game.progress.outfit)
	hud.set_tier(int(Game.progress.hud_tier))
	player.potions_health = int(Game.progress.potions[0])
	player.potions_mana = int(Game.progress.potions[1])
	_mind_the_lava()
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e.has_meta("room"):
			var r: Rect2 = e.get_meta("room")
			e.arena = r
	goal = Objective.new()
	goal.size = Vector2(640, 360)
	$Hud.add_child(goal)
	$Hud.move_child(goal, 0)
	map = WorldMap.new()
	$Menus.add_child(map)
	map.chosen.connect(_go_to)
	inventory.closed.connect(_store)
	for path in gatekeepers:
		var guard: Enemy = get_node(path)
		_guards.append(guard)
		guard.went_down.connect(_guard_down)
	stealth = get_node_or_null("Stealth")
	if stealth:
		stealth.spotted.connect(_seen)
	visiting = Game.is_done(level_id)
	var saved: Dictionary = Game.progress.room if Game.progress.room.get("level", "") == level_id else Game.progress.kept.get(level_id, {})
	var came_to := Game.arrival
	if Game.arrival != "":
		player.position = _gate_side() if Game.arrival == AT_THE_GATE else $World.get_node(Game.arrival).position
		if Game.arrival == AT_THE_GATE:
			player.aim = Vector2.DOWN
			player._face(Vector2.DOWN)
			_gate_waits = Input.is_action_pressed("move_up")
			$World/Gate.set_process(not _gate_waits)
		player.camera.reset_smoothing()
		Game.arrival = ""
	if visiting:
		var before: Dictionary = saved
		saved = _all_done()
		saved.found = saved.found + before.get("found", [])
	_put_back(saved)
	Drops.put_back(self)
	EruptionDamage.show_on(self)
	weather = Weather.start(self, fixed_weather if fixed_weather != "" else saved.get("weather", Weather.pick()), dry)
	if stealth:
		stealth.hearing = Weather.HEARING[weather.kind]
	if weather.is_wet() and has_node("Petals"):
		$Petals.hide()
	quest = get_node_or_null("Quest")
	if quest:
		var arrow := QuestArrow.new()
		arrow.quest = quest
		arrow.room = self
		$Hud.add_child(arrow)
		$Hud.move_child(arrow, 0)
		quest.begin(self, int(saved.get("quest", 0)))
	elif objective != "" and not visiting:
		goal.announce(objective, false, 9.0)
		pause_menu.set_note(objective)
	fight = get_node_or_null("BossFight")
	if fight:
		fight.begin(self, saved)
		if not visiting and came_to == "" and ((quest and quest.step == Quest.Step.DONE) or (quest == null and (fight.seen or "at_the_door" in found_things))):      # you already know the way: start at the foot of the stairs
			player.position = $World/BossStart.position
			player.camera.reset_smoothing()
	if visiting:
		goal.announce("", true, 0.0)
		pause_menu.set_note("Your work here is done. Walk back the way you came, or use the map (%s)." % Game.key_name("full_map"))
	if came_to == "GoldSpot":
		goal.announce("The golden door. The key grows colder.", true, 8.0)
	if visiting:
		hud.message(level_name, 3.5)
	elif saved.is_empty():
		hud.message(level_name, 3.5)
		if stealth and weather.is_wet():
			_tell_rain()
	try_gate(false)
	if Errands.is_on() and Game.island_of(level_id).id == "ironfang" and not Game.level_row(level_id).is_empty():      # his missions belong to the first island
		errands = Errands.new()
		add_child(errands)
		errands.begin(self)
	if start_film != "" and not visiting and start_film not in found_things:
		found_things[start_film] = true
		save_state.call_deferred()
		Film.play_over(self, start_film, func() -> void: Audio.music(music))
	if level_id in WandererQuest.PLACES and not Game.is_beta():
		wanderer = WandererQuest.new()
		add_child(wanderer)
		wanderer.begin(self)
	if level_id in LandingQuest.PLACES and LandingQuest.is_on():
		landing = LandingQuest.new()
		add_child(landing)
		landing.begin(self)
	if level_id in LettersQuest.PLACES and LettersQuest.is_on():
		letters = LettersQuest.new()
		add_child(letters)
		letters.begin(self)
	if level_id in HouseQuest.PLACES and HouseQuest.is_on():
		house = HouseQuest.new()
		add_child(house)
		house.begin(self)


## Lava is a wall of its own ($Ground/LavaEdge, layer 8), so that somebody with the right armor can walk through it.
func _mind_the_lava() -> void:
	if not has_node("Ground/LavaEdge"):
		return
	player.mind_lava()
	for e: Node in get_tree().get_nodes_in_group("enemies") + get_tree().get_nodes_in_group("fires"):
		if e is CharacterBody2D and not (e is Enemy and e.data.get("lava_proof", false)):
			e.set_collision_mask_value(Player.LAVA_LAYER, true)
	inventory.closed.connect(func() -> void:
		if player.in_lava and not player.is_lava_proof():
			player.set_outfit("ashbound")
			Audio.play("deny")
			hud.message("Not while you stand in lava.", 3.0))


## Falling down or saving in the middle does not undo your work: ogres stay on their knees, freed people stay free.
func _put_back(saved: Dictionary) -> void:
	for id: String in saved.get("down", []):
		var e := $World.get_node_or_null(id) as Enemy
		if e:
			e.lay_down()
	for id: String in saved.get("free", []):
		var p := $World.get_node_or_null(id)
		if p is Prisoner or p is Winch or p is RunawayFire or p is StonePile or p is HollowLantern:
			p.untie()
	for id: String in saved.get("found", []):
		found_things[id] = true


## A place that was finished before and is visited again: everything stays as you left it.
func _all_done() -> Dictionary:
	var names := func(group: String) -> Array: return get_tree().get_nodes_in_group(group).map(func(n: Node) -> String: return String(n.name))
	return {"level": level_id, "quest": Quest.Step.DONE, "seen": true, "down": names.call("enemies"), "free": names.call("prisoners") + names.call("levers") + names.call("fires") + names.call("stones") + names.call("lanterns"),
		"found": get_tree().get_nodes_in_group("keys").map(func(k: KeyPost) -> String: return k.find_id) + ["fort_gate", "palace_gate", "king_change", "magma_change", "eruption_film", "azrael_left", "castle", "king_awake", "volcano_change"]}


## To another place that is not the next one. This one waits as it is now.
func travel(path: String, arrive := "") -> void:
	Game.progress.kept[level_id] = _room_state()
	Game.progress.potions = [maxi(3, player.potions_health), maxi(3, player.potions_mana)]
	Game.arrival = arrive
	leave_to(path)


func _room_state() -> Dictionary:
	if _fresh or finished:
		return {}
	var names := func(group: String, wanted: Callable) -> Array: return get_tree().get_nodes_in_group(group).filter(wanted).map(func(n: Node) -> String: return String(n.name))
	return {"level": level_id, "weather": weather.kind, "quest": quest.step if quest else 0, "found": found_things.keys(), "seen": fight != null and fight.seen,
		"down": names.call("enemies", func(e: Enemy) -> bool: return e.state == Enemy.State.DOWN),
		"free": names.call("prisoners", func(p: Prisoner) -> bool: return not p.tied) + names.call("levers", func(w: Winch) -> bool: return not w.tied) + names.call("fires", func(f: RunawayFire) -> bool: return not f.tied) + names.call("stones", func(p: StonePile) -> bool: return not p.tied) + names.call("lanterns", func(p: HollowLantern) -> bool: return not p.tied)}


func _tell_rain() -> void:
	await get_tree().create_timer(4.2).timeout
	if not finished:
		hud.message("It rains. They hear you less." if weather.kind == "rain" else "Thunder. They hardly hear you.", 3.0)


## The first times an ogre sees you, one line says what to do about it.
func _seen(_ogre: Ogre) -> void:
	if stealth.times_seen <= 2:
		hud.message("They have seen you! Run out of sight, or hide in the high grass.", 3.5)


## Opens the gate when the guards kneel and the quest is done.
func try_gate(tell := true) -> void:
	if (quest == null and _guards.is_empty()) or guards_left() > 0 or (quest and quest.step != Quest.Step.DONE):
		return
	if fight:
		fight.unlock()
	else:
		open_exit()
	if tell:
		goal.announce(quest.data.done if quest else "The gate is open. Go through.", true, 9.0)


func open_exit() -> void:
	$World/Gate.open()


func why_shut() -> String:
	if quest and quest.step != Quest.Step.DONE:
		return quest.why_shut()
	if fight:
		return fight.words.barred
	return "Guards still in the way: %d" % guards_left()


## Where the quest arrow leads when the work is done.
func gate_door() -> Vector2:
	return fight.target() if fight else exit_door()


func exit_door() -> Vector2:
	return $World/Gate.position + Vector2($World/Gate/Door.position.x, 0)


## The way you came in is a way out too: walk off the picture there (or up into the door of the palace) and you stand at the end of the
## place before this one. [where, which way you have to walk]
const WAYS_BACK := {
	"level_2": [Rect2(0, 1640, 38, 152), "move_left"],
	"level_3": [Rect2(40, 1766, 240, 40), "move_down"],
	"level_4": [Rect2(0, 1640, 38, 152), "move_left"],
	"level_5": [Rect2(0, 1610, 38, 150), "move_left"],
	"level_6": [Rect2(0, 1620, 38, 150), "move_left"],
	"level_7": [Rect2(0, 1630, 38, 140), "move_left"],
	"level_8": [Rect2(0, 1630, 38, 140), "move_left"],
	"palace": [Rect2(300, 1706, 42, 34), "move_up"],
	"secret": [Rect2(0, 1660, 38, 130), "move_left"],
	"ashen_2": [Rect2(116, 980, 100, 62), "move_up"],
	"ashen_3": [Rect2(0, 1420, 44, 220), "move_left"],
	"ashen_4": [Rect2(0, 1500, 56, 200), "move_left"],
	"ashen_6": [Rect2(84, 1500, 100, 46), "move_up"],
	"ashen_7": [Rect2(1390, 2896, 190, 48), "move_down"],
	"ashen_8": [Rect2(1560, 5324, 224, 52), "move_down"],
	"ashen_boss": [Rect2(2640, 3290, 240, 60), "move_down"],
	"hollow_2": [Rect2(180, 4800, 260, 64), "move_down"],
}
const AT_THE_GATE := "Gate"      # arrive in front of the way out


func _try_way_back() -> void:
	var way: Array = WAYS_BACK.get(level_id, [])
	if way.is_empty() or player.state != Player.State.MOVE or not player.controls_enabled or not (way[0] as Rect2).has_point(player.position) or not Input.is_action_pressed(way[1]):
		return
	_moving = true
	if Game.level_row(level_id).get("kind", "") == "secret":
		travel("res://scenes/world/level_5.tscn", "BoatSpot")
	else:
		travel(Game.level_before(level_id).scene, AT_THE_GATE)


## In front of the gate at the end, far enough not to walk through it at once.
func _gate_side() -> Vector2:
	return $World/Gate.position + Vector2(-30, -52) if $World/Gate.get_script().resource_path.ends_with("road_gate.gd") else exit_door() + Vector2(0, 52)


const HOUSE_AT := Vector2(12000, 0)      # houses stand far outside the level, so nobody follows


## Through a door: the curtain closes, the room is put in place, the player stands on the mat.
func enter_house(door: Node2D) -> void:
	if _moving:
		return
	_moving = true
	player.controls_enabled = false
	Audio.play("ui_select")
	fade.close_on(player_screen_position, func() -> void:
		inside = door.room.instantiate()
		inside.position = HOUSE_AT
		add_child(inside)
		player.reparent(inside)
		_back_to = door.position + (door.back if "back" in door else Vector2(0, 12))
		_place(HOUSE_AT + inside.exit_point, Rect2(HOUSE_AT, inside.area), inside.look)
		goal.announce(door.title, true, 2.5))


func leave_house() -> void:
	if _moving:
		return
	_moving = true
	player.controls_enabled = false
	fade.close_on(player_screen_position, func() -> void:
		player.reparent($World)
		var out: Vector2 = -inside.look
		inside.queue_free()
		inside = null
		_place(_back_to, Rect2(Vector2.ZERO, level_size), out))


## Through a hole in the rock to another spot of the same level.
func go_through(at: Vector2, look: Vector2) -> void:
	if _moving:
		return
	_moving = true
	player.controls_enabled = false
	Audio.play("ui_select")
	fade.close_on(player_screen_position, func() -> void: _place(at, Rect2(Vector2.ZERO, level_size), look))


func _place(at: Vector2, area: Rect2, look: Vector2) -> void:
	player.global_position = at
	player.reset_physics_interpolation()
	player.velocity = Vector2.ZERO
	player.aim = look
	player._face(look)
	var c := player.camera
	c.limit_left = int(area.position.x)
	c.limit_top = int(area.position.y)
	c.limit_right = int(area.end.x)
	c.limit_bottom = int(area.end.y)
	c.reset_smoothing()
	fade.open_on(player_screen_position)
	player.controls_enabled = true
	_moving = false


func _process(delta: float) -> void:
	super(delta)
	_here += delta
	if _gate_waits and not Input.is_action_pressed("move_up") and player.position.y > exit_door().y + 30.0:
		_gate_waits = false
		$World/Gate.set_process(true)
	if inside and not _moving and inside.wants_out(player):
		leave_house()
	elif not inside and not _moving and not finished and _here > 0.6:      # not at once: you may still hold the key you came in with
		_try_way_back()


func guards_left() -> int:
	return _guards.filter(func(e: Enemy) -> bool: return e.state != Enemy.State.DOWN).size()


func _guard_down(_guard: Enemy) -> void:
	try_gate()
	save_state()


func pause_items() -> Array:
	return [["resume", "Resume"], ["inventory", "Inventory"], ["map", "Map"], ["controls", "Controls"], ["settings", "Settings"], ["menu", "Save and quit"]]


func _on_pause_action(id: String) -> void:
	match id:
		"map":
			map.open(level_id)
		_:
			super(id)


func _room_input(event: InputEvent) -> bool:
	if finished or _moving or player.state == Player.State.DOWN:
		return false
	if event.is_action_pressed("full_map"):
		map.open(level_id)
		return true
	return false


## A place chosen on the map: you go there, and this one waits as it is now. Nothing starts from the beginning.
func _go_to(row: Dictionary) -> void:
	map.close()
	if row.id != level_id:
		travel(row.scene)


## Out at the end of a place that was finished long ago: simply on to the next one. Where the road ends, the map opens.
func _go_on() -> void:
	if Game.level_row(level_id).get("kind", "") == "secret":
		travel("res://scenes/world/level_5.tscn", "BoatSpot")
		return
	var next := Game.level_after(level_id)
	if Game.can_play(next):
		travel(next.scene)
		return
	player.position.y += 56.0
	map.open(level_id)
	await get_tree().create_timer(0.2, false).timeout
	$World/Gate.set_process(true)


func _build_walls() -> void:
	player.camera.limit_right = level_size.x
	player.camera.limit_bottom = level_size.y
	if walls_file == "":
		return
	var d: Dictionary = Game.read_json(walls_file)
	for r: Array in d.walls:
		var c := CollisionShape2D.new()
		var box := RectangleShape2D.new()
		box.size = Vector2(r[2], r[3])
		c.shape = box
		c.position = Vector2(r[0] + r[2] / 2.0, r[1] + r[3] / 2.0)
		$Walls.add_child(c)
	player.camera.limit_right = int(d.size[0])
	player.camera.limit_bottom = int(d.size[1])


func retry() -> void:
	_store()
	if errands:
		errands.remember()
	Game.change_scene(scene_file_path)


func _store() -> void:
	Game.progress.outfit = player.outfit
	Game.progress.outfits = player.outfits.duplicate()
	Game.progress.room = _room_state()
	if _fresh or finished:
		Game.progress.kept.erase(level_id)
	Game.progress.weapon = player.weapon_data().id
	Game.progress.weapons = player.owned.map(func(i: int) -> String: return Game.weapons[i].id)
	Game.save_progress()


func save_state() -> void:
	_store()


func leave_to(path: String) -> void:
	_store()
	super(path)


func found_weapon(id: String) -> void:
	player.give_weapon(id)
	Audio.play("fanfare", 0.0)
	_store()
	hud.message("%s found!   %s opens your inventory" % [Game.weapon_name(id), Game.key_name("inventory")], 4.0)


func found_outfit(id: String) -> void:
	player.outfits.append(id)
	player.set_outfit(id)
	Audio.play("fanfare", 0.0)
	_store()
	hud.message("%s found!   %s opens your inventory" % [Game.outfit(id).name, Game.key_name("inventory")], 4.0)


func finish() -> void:
	if finished:
		return
	if visiting:
		_go_on()
		return
	finished = true
	player.controls_enabled = false
	_store()
	var ogres := get_tree().get_nodes_in_group("enemies")
	Game.progress.tally[level_id] = [ogres.filter(func(e: Enemy) -> bool: return e.state == Enemy.State.DOWN).size(), ogres.size()]
	Game.progress.potions = [maxi(3, player.potions_health), maxi(3, player.potions_mana)]
	Game.complete_level(level_id)
	Audio.play("fanfare", 0.0)
	hud.message("", 0.1)
	goal.announce("", true, 0.0)
	var row := Game.level_row(level_id)
	if row.get("kind", "") == "secret":      # back to where you came from
		await get_tree().create_timer(0.5).timeout
		var back := Game.next_level()
		if back.is_empty() or back.scene == "" or back.id == "level_5":
			back = Game.level_row("level_5")
			Game.arrival = "BoatSpot"
		leave_to(back.scene)
		return
	if (not Game.is_last_place(row) or row.get("straight", false)) and Game.level_after(level_id).scene != "":      # the level goes on in the next place, without stopping
		await get_tree().create_timer(0.5).timeout
		leave_to(Game.level_after(level_id).scene)
		return
	if end_film != "":
		await get_tree().create_timer(0.3).timeout
		await Film.play_over(self, end_film).over
	else:
		await get_tree().create_timer(1.1).timeout
	var down := 0
	var all := 0
	for n: Dictionary in Game.places_of(row):
		var t: Array = Game.progress.tally.get(n.id, [0, 0])
		down += int(t[0])
		all += int(t[1])
	var island := Game.island_of(level_id)
	var note := "%d of %d %s incapacitated.%sNobody can die here." % ([down, all] + (["ogres", " "] if island.id == "ironfang" else ["enemies", "\n"]))
	if all == 0:
		note = "Nobody had to be hit today."
	if Game.is_beta():
		_end_of_beta(note)
		return
	var next := Game.level_after(level_id)
	if next.is_empty() or Game.island_of(next.id) != island:
		note += "\nThe road goes on over the sea."
		if Errands.is_on() and Errands.step() == Errands.Step.CHIEF:
			Errands.row()
			note += "\n" + Errands.words.end_note
	var end := LevelComplete.new()
	$Menus.add_child(end)
	end.chosen.connect(_after_level.bind(end))
	var title := "Level complete" if row.is_empty() else "Level %d complete" % int(row.level) if Game.is_last_place(row) else "%s complete" % row.name
	end.open(title, note, end_choices())


## The beta ends behind the first boss: thank you, and the way to the Discord.
func _end_of_beta(note: String) -> void:
	var end := LevelComplete.new()
	$Menus.add_child(end)
	end.chosen.connect(func(id: String) -> void:
		if id == "discord":
			OS.shell_open(Game.DISCORD)
		else:
			_after_level("save", end))
	end.open(Game.beta.title, note + "\n" + Game.beta.text, [["discord", Game.beta.discord], ["menu", Game.beta.menu]], 460)


## After the last place of a level you go on, or you save and stop.
func end_choices() -> Array:
	var next := Game.level_after(level_id)
	if next.is_empty():
		return [["save", "Save game"]]
	if next.scene == "":
		return [["", "The next %s comes later" % ("level" if Game.island_of(next.id) == Game.island_of(level_id) else "island")], ["save", "Save game"]]
	if Game.island_of(next.id) != Game.island_of(level_id):
		return [["next", "Sail to the next island"], ["save", "Save game"]]
	return [["next", "Next level"], ["save", "Save game"]]


func _after_level(id: String, panel: LevelComplete) -> void:
	panel.queue_free()
	match id:
		"next":
			leave_to(Game.level_after(level_id).scene)
		"save":
			leave_to(Game.MENU_SCENE)
