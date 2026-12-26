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
var _moving := false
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
		player.position = $World.get_node(Game.arrival).position
		player.camera.reset_smoothing()
		Game.arrival = ""
	if visiting:
		var before: Dictionary = saved
		saved = _all_done()
		saved.found = saved.found + before.get("found", [])
	_put_back(saved)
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
		if not visiting and ((quest and quest.step == Quest.Step.DONE) or (quest == null and fight.seen)):      # you already know the way: start at the foot of the stairs
			player.position = $World/BossStart.position
			player.camera.reset_smoothing()
	if visiting:
		goal.announce("", true, 0.0)
		pause_menu.set_note("Your work here is done. The map (%s) takes you to any place you know." % Game.key_name("full_map"))
	if came_to == "GoldSpot":
		goal.announce("The golden door. The key grows colder.", true, 8.0)
	if visiting:
		hud.message(level_name, 3.5)
	elif saved.is_empty():
		hud.message(level_name, 3.5)
		if stealth and weather.is_wet():
			_tell_rain()
	try_gate(false)
	if Errands.is_on():
		errands = Errands.new()
		add_child(errands)
		errands.begin(self)


## Falling down or saving in the middle does not undo your work: ogres stay on their knees, freed people stay free.
func _put_back(saved: Dictionary) -> void:
	for id: String in saved.get("down", []):
		var e := $World.get_node_or_null(id) as Enemy
		if e:
			e.lay_down()
	for id: String in saved.get("free", []):
		var p := $World.get_node_or_null(id)
		if p is Prisoner or p is Winch:
			p.untie()
	for id: String in saved.get("found", []):
		found_things[id] = true


## A place that was finished before and is visited again: everything stays as you left it.
func _all_done() -> Dictionary:
	var names := func(group: String) -> Array: return get_tree().get_nodes_in_group(group).map(func(n: Node) -> String: return String(n.name))
	return {"level": level_id, "quest": Quest.Step.DONE, "seen": true, "down": names.call("enemies"), "free": names.call("prisoners") + names.call("levers"),
		"found": get_tree().get_nodes_in_group("keys").map(func(k: KeyPost) -> String: return k.find_id) + ["fort_gate", "palace_gate", "king_change"]}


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
		"free": names.call("prisoners", func(p: Prisoner) -> bool: return not p.tied) + names.call("levers", func(w: Winch) -> bool: return not w.tied)}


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
		_back_to = door.position + Vector2(0, 12)
		_place(HOUSE_AT + inside.exit_point, Rect2(HOUSE_AT, Vector2(640, 360)), Vector2.UP)
		goal.announce(door.title, true, 2.5))


func leave_house() -> void:
	if _moving:
		return
	_moving = true
	player.controls_enabled = false
	fade.close_on(player_screen_position, func() -> void:
		player.reparent($World)
		inside.queue_free()
		inside = null
		_place(_back_to, Rect2(Vector2.ZERO, level_size), Vector2.DOWN))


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
	if inside and not _moving and inside.wants_out(player):
		leave_house()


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
	if not Game.is_last_place(row) and Game.level_after(level_id).scene != "":      # the level goes on in the next place, without stopping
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
	var note := "%d of %d ogres incapacitated. Nobody can die here." % [down, all]
	if Game.level_after(level_id).get("scene", "") == "":
		note += "\nThank you for playing! The road goes on over the sea, in a later version."
		if Errands.is_on() and Errands.step() == Errands.Step.CHIEF:
			Errands.row()
			note += "\n" + Errands.words.end_note
	var end := LevelComplete.new()
	$Menus.add_child(end)
	end.chosen.connect(_after_level.bind(end))
	var title := "Level complete" if row.is_empty() else "Level %d complete" % int(row.level) if Game.is_last_place(row) else "%s complete" % row.name
	end.open(title, note, end_choices())


## After the last place of a level you go on, or you save and stop.
func end_choices() -> Array:
	var next := Game.level_after(level_id)
	if next.is_empty():
		return [["save", "Save game"]]
	if next.scene == "":
		return [["", "The next island comes later"], ["save", "Save game"]]
	return [["next", "Next level"], ["save", "Save game"]]


func _after_level(id: String, panel: LevelComplete) -> void:
	panel.queue_free()
	match id:
		"next":
			leave_to(Game.level_after(level_id).scene)
		"save":
			leave_to(Game.MENU_SCENE)
