extends Node
## Automatic play-through of the first playable. Run:
##   godot --path Game res://tests/self_test.tscn
## Presses the real input actions, checks the result, saves screenshots to user://self_test and prints a report.
## It backs up and restores the player's own save file and settings.

const SHOTS := "user://self_test/"
var _passed := 0
var _failed: Array[String] = []
var _backup: Dictionary = {}


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	if get_parent() != get_tree().root:
		return
	_detach.call_deferred()


func _detach() -> void:
	# survive the scene changes the test makes
	get_tree().current_scene = null
	for p in [Game.SAVE_PATH, Settings.PATH]:
		if FileAccess.file_exists(p):
			_backup[p] = FileAccess.get_file_as_string(p)
	DirAccess.make_dir_recursive_absolute(SHOTS)
	seed(7)
	Weather.forced = "sun"      # the weather has its own test
	await _run()
	for p in [Game.SAVE_PATH, Settings.PATH]:
		if _backup.has(p):
			var f := FileAccess.open(p, FileAccess.WRITE)
			f.store_string(_backup[p])
			f.close()
		elif FileAccess.file_exists(p):
			DirAccess.remove_absolute(p)
	print("SELF TEST: %d passed, %d failed" % [_passed, _failed.size()])
	for f in _failed:
		print("  FAILED: ", f)
	get_tree().quit(1 if _failed.size() > 0 else 0)


func check(what: String, ok: bool) -> void:
	if ok:
		_passed += 1
		print("  ok    ", what)
	else:
		_failed.append(what)
		print("  FAIL  ", what)


func wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, true).timeout


func tap(action: String) -> void:
	var ev := InputEventAction.new()
	ev.action = action
	ev.pressed = true
	Input.parse_input_event(ev)
	await get_tree().process_frame
	await get_tree().process_frame
	await get_tree().physics_frame
	await get_tree().physics_frame
	var up := InputEventAction.new()
	up.action = action
	Input.parse_input_event(up)
	await get_tree().physics_frame


func hold(action: String, seconds: float) -> void:
	Input.action_press(action)
	await wait(seconds)
	Input.action_release(action)
	await get_tree().physics_frame


func shot(shot_name: String) -> void:
	if DisplayServer.get_name() == "headless":
		return
	await RenderingServer.frame_post_draw
	get_viewport().get_texture().get_image().save_png(SHOTS + shot_name + ".png")


func scene() -> Node:
	return get_tree().current_scene


func wait_scene(node_name: String) -> void:
	for i in 200:
		if scene() and scene().name == node_name:
			break
		await wait(0.05)
	await wait(0.9)


func _run() -> void:
	# --- home screen
	if FileAccess.file_exists(Game.SAVE_PATH):
		DirAccess.remove_absolute(Game.SAVE_PATH)
	get_tree().change_scene_to_file(Game.MENU_SCENE)
	await wait_scene("MainMenu")
	var menu := scene()
	check("home screen opens", menu.name == "MainMenu")
	check("Continue is unavailable without a save", menu._buttons["continue"].disabled)
	check("New Game has focus", menu._buttons["new_game"].has_focus())
	await shot("01_menu")
	await tap("ui_down")
	check("without a save there is no map yet", menu._buttons["map"].disabled)
	check("Down skips the unavailable Continue", menu._buttons["test_room"].has_focus())
	await tap("ui_down")
	await tap("ui_accept")
	check("Settings opens", menu.settings_panel.visible)
	var old: float = Settings.master_volume
	await tap("ui_down")
	await tap("ui_left")
	check("volume slider changes the audio bus", Settings.master_volume < old and is_equal_approx(AudioServer.get_bus_volume_db(0), linear_to_db(Settings.master_volume)))
	await shot("02_settings")
	await tap("ui_cancel")
	check("Settings closes", not menu.settings_panel.visible)
	await _map_and_level(menu)
	menu = scene()
	check("the test room has its own menu entry", menu._buttons.has("test_room"))
	var story := Game.read_save()
	menu._buttons["test_room"].grab_focus()
	await tap("ui_accept")
	await wait_scene("TestRoom")

	# --- movement and collision
	var room: TestRoom = scene()
	var p := room.player
	check("Test Room opens", room.name == "TestRoom")
	check("an enemy is waiting", get_tree().get_nodes_in_group("enemies").size() == 1)
	await shot("03_room")
	var slow := p.position.x
	await hold("move_right", 0.4)
	slow = p.position.x - slow
	var fast := p.position.x
	Input.action_press("sprint")
	await hold("move_right", 0.4)
	Input.action_release("sprint")
	fast = p.position.x - fast
	check("sprinting is clearly faster (%d against %d px)" % [fast, slow], fast > slow * 1.4)
	p.position = Vector2(200, 420)
	for d in [["move_right", "right", Vector2.RIGHT], ["move_left", "left", Vector2.LEFT], ["move_up", "up", Vector2.UP], ["move_down", "down", Vector2.DOWN]]:
		var from := p.position
		await hold(d[0], 0.25)
		check("%s moves and faces %s" % [d[0], d[1]], (p.position - from).dot(d[2]) > 15.0 and p.facing == d[1])
	p.position = Vector2(60, 420)
	await hold("move_left", 0.6)
	check("left wall stops the player", p.position.x > 40.0)
	p.position = Vector2(250, 600)
	await hold("move_up", 0.8)
	check("props block the player", p.position.y > 560.0)

	# --- sword on the dummy
	p.position = Vector2(222, 560)
	p.aim = Vector2.RIGHT
	p._face(Vector2.RIGHT)
	var dummy := room.get_node("World/TrainingDummy")
	var hp: float = dummy.health
	await tap("attack")
	await wait(0.07)
	await shot("04_attack")
	await wait(0.4)
	check("sword hits the training dummy", dummy.health < hp)

	# --- mana ability
	hp = dummy.health
	p.position = Vector2(160, 560)
	await tap("ability")
	await wait(0.16)
	await shot("05_fire")
	await wait(0.7)
	check("fire gauntlet costs 15 mana", is_equal_approx(p.mana, 85.0))
	check("fire hits the training dummy", dummy.health < hp)
	p.mana = 5.0
	await tap("ability")
	await wait(0.1)
	check("no fire without mana", is_equal_approx(p.mana, 5.0))

	# --- potions and hud
	await tap("hurt_self")
	await wait(1.0)
	await tap("hurt_self")
	await wait(1.0)
	check("safe damage key hurts", is_equal_approx(p.health, 80.0))
	check("health bar follows", absf(room.hud._shown_health - 0.8) < 0.02)
	await shot("06_hurt")
	await tap("potion_health")
	await tap("potion_mana")
	check("healing potion restores health and is used up", is_equal_approx(p.health, 100.0) and p.potions_health == 2)
	check("mana potion restores mana and is used up", is_equal_approx(p.mana, 55.0) and p.potions_mana == 2)
	await wait(0.4)
	await tap("potion_health")
	check("no potion wasted at full health", p.potions_health == 2)

	# --- rest area
	p.position = Vector2(94, 488)
	await wait(0.1)
	await tap("interact")
	check("pedestal gives a potion", p.potions_health == 3)
	p.position = Vector2(272, 262)
	await wait(0.1)
	await tap("interact")
	check("brazier hurts", is_equal_approx(p.health, 85.0))
	await wait(1.0)
	p.position = Vector2(190, 246)
	await wait(0.1)
	await tap("interact")
	check("lily font restores and saves", is_equal_approx(p.health, 100.0) and Game.has_save())
	p.position = Vector2(180, 642)
	await wait(0.1)
	await tap("interact")
	check("villager talks", room.dialogue.visible)
	await wait(0.3)
	await shot("07_npc")
	await tap("interact")
	check("dialogue closes", not room.dialogue.visible)
	check("villagers cannot be attacked", not room.get_node("World/YoungWoman").is_in_group("hittable"))

	# --- weapons, hud designs
	for i in Game.weapons.size():
		p.aim = Vector2.RIGHT
		p._face(Vector2.RIGHT)
		await tap("attack")
		await wait(0.2)
		await shot("weapon_%s" % p.weapon_data().id)
		await wait(1.1)
		await tap("next_weapon")
	check("weapon cycle returns to the sword", p.weapon_data().id == "sword_basic")
	for i in 4:
		await tap("next_hud")
		await wait(0.1)
		await shot("08_hud_design_%d" % (room.hud.tier + 1))
	check("HUD designs cycle", room.hud.tier == 0)

	# --- enemy menu
	await tap("enemy_menu")
	check("enemy menu opens and pauses", room.enemy_menu.visible and get_tree().paused)
	await shot("09_enemy_menu")
	for i in 4:
		await tap("ui_right")
	await shot("10_enemy_menu_shadows")
	await tap("ui_right")
	await tap("ui_right")
	await tap("ui_accept")
	check("menu spawns an enemy and resumes", not room.enemy_menu.visible and not get_tree().paused and room.last_enemy == "ogre_raider")

	# --- every enemy: it fights, takes damage, kneels, stays in the room
	for id in Game.enemy_order:
		var e := room.spawn(id)
		p.rise()
		p.health = 100.0
		p.position = TestRoom.SPAWN_POINT + Vector2(-e.radius - 34.0, 6)
		p.camera.reset_smoothing()
		var attacked := false
		var hurt := false
		for i in 160:
			await wait(0.05)
			attacked = attacked or e.state in [Enemy.State.WINDUP, Enemy.State.STRIKE]
			hurt = hurt or p.health < 100.0
			if e is Ogre:
				if e.act != "" and e.act_time > 0.45 and not has_meta(id):
					set_meta(id, true)
					await shot("enemy_%s_a_windup" % id)
			elif e.state == Enemy.State.WINDUP and e._time > e._move.windup * 0.6 and not has_meta(id):
				set_meta(id, true)
				await shot("enemy_%s_a_windup" % id)
			if attacked and hurt:
				break
		var before := e.health
		p.rise()
		e.passive = true
		for i in 120:                     # let a running move end first
			if not e is Ogre or e.act == "":
				break
			await wait(0.05)
		before = e.health
		p.position = e.position + Vector2(-e.radius - 24.0, 2)
		p.aim = Vector2.RIGHT
		p._face(Vector2.RIGHT)
		await tap("attack")
		await wait(0.45)
		var took := e.health < before
		for i in 80:
			if e.state == Enemy.State.DOWN:
				break
			e.take_hit(60.0)
			await wait(0.02)
		p.rise()
		await wait(1.2)
		var still_there := is_instance_valid(e) and e.state == Enemy.State.DOWN and String(e.visual.animation).begins_with("down")
		await shot("enemy_%s_b_incapacitated" % id)
		var hits_nothing := not e.take_hit(10.0)
		check("%s: attacks %s, hurts player %s, takes sword damage %s, incapacitated and still present %s" % [id, attacked, hurt, took, still_there and hits_nothing], attacked and hurt and took and still_there and hits_nothing)

	await _ogre_moves(room, p)

	# --- line-ups for scale
	for r: Dictionary in Game.regions:
		if r.has("note"):
			continue
		room.line_up(r.id)
		p.position = Vector2(370, 420)
		p.rise()
		room.get_node("Hud").hide()
		p.camera.enabled = false
		var cam := Camera2D.new()
		cam.zoom = Vector2(0.9, 0.9)
		room.add_child(cam)
		cam.position = Vector2(740, 370)
		cam.make_current()
		await wait(0.4)
		await shot("lineup_%s" % r.id)
		cam.queue_free()
		p.camera.enabled = true
		p.camera.make_current()
		room.get_node("Hud").show()

	# --- the player's own defeat
	room.spawn("ogre_raider")
	p.position = Vector2(200, 420)
	p.camera.reset_smoothing()
	p.rise()
	p._invulnerable = 0.0
	p.take_hit(500.0)
	await wait(1.0)
	check("player is incapacitated, not removed", p.state == Player.State.DOWN and room.down_panel.visible)
	await shot("11_player_incapacitated")
	await tap("reset_room")
	check("reset stands the player up", p.state == Player.State.MOVE and p.health == 100.0 and not room.down_panel.visible)

	# --- pause and back
	await tap("pause")
	check("pause menu opens", room.pause_menu.visible and get_tree().paused)
	await shot("12_pause")
	room.pause_menu._pressed("menu")
	await wait_scene("MainMenu")
	var now := Game.read_save()
	for k: String in ["weapons", "weapon", "completed", "outfit", "things"]:
		if now.get(k) != story.get(k) or k == "weapons":
			print("        %s: %s / %s" % [k, story.get(k), now.get(k)])
	check("the test room left the story save alone", ["weapons", "weapon", "completed", "outfit", "things"].all(func(k: String) -> bool: return now.get(k) == story.get(k)))


func _map_and_level(menu: Node) -> void:
	menu._buttons["new_game"].grab_focus()
	await tap("ui_accept")
	await wait_scene("Intro")
	var intro: Intro = scene()
	check("New Game starts with the opening scene", intro.name == "Intro" and intro.shot == 0)
	for i in Intro.SHOTS.size() - 1:
		await wait(1.7)
		await tap("interact")
	check("every picture of the opening can be reached with one key", intro.shot == Intro.SHOTS.size() - 1)
	await wait(1.2)
	await tap("pause")
	await wait_scene("Level1")
	check("after the opening you are in level 1 straight away", scene().name == "Level1")
	await _village()
	await wait_scene("Level2")
	check("the village goes straight on into the ruins", scene().name == "Level2" and Game.read_save().completed == ["level_1"])
	await _ruins()
	await wait_scene("Level3")
	check("the ruins go straight on into the keep", scene().name == "Level3")
	await _keep()
	await wait_scene("Level4")
	check("Next level goes straight on to the gold cave", scene().name == "Level4" and Game.read_save().completed == ["level_1", "level_2", "level_3"])
	await _cave()
	await wait_scene("Level5")
	check("the road out of the gold cave leads into the ogre camp", scene().name == "Level5" and Game.is_done("level_4"))
	await _camp()
	await wait_scene("Level6")
	check("Next level goes on to the field of the great sword", scene().name == "Level6" and Game.is_done("level_5"))
	await _field()
	await wait_scene("Level7")
	check("the old gate leads to the fortress", scene().name == "Level7" and Game.is_done("level_6"))
	await _fort()
	await _bridge()
	await _palace()
	check("Save game keeps the progress and goes to the start screen", Game.read_save().completed == ["level_1", "level_2", "level_3", "level_4", "secret", "level_5", "level_6", "level_7", "level_8", "palace"])
	check("Continue and Map are available after saving", not scene()._buttons["continue"].disabled and not scene()._buttons["map"].disabled)
	await shot("13_menu_saved")
	await _world_map(scene())
	await _weather()
	Game.change_scene(Game.MENU_SCENE)
	await wait_scene("MainMenu")


## The map from the start screen: choosing islands and levels, going back to an old level, and Continue.
func _world_map(menu: Node) -> void:
	var in_hand: String = Game.read_save().weapon
	var map: WorldMap = menu.map
	menu._buttons["continue"].grab_focus()
	await tap("ui_accept")
	await wait(0.2)
	check("Continue to a level that is not made yet opens the map there and says so", map.visible and map.level().id == "ashen_1" and map.card_line(map.level()) == "Not made yet. Every other place is open to you")
	await shot("20_map_next")
	await tap("interact")
	check("a level that is not made yet cannot be entered", map.visible and scene().name == "MainMenu")
	await tap("move_down")
	check("keys on the map do not move the menu behind it", map.has_focus())
	# every place on every island can be chosen with the direction keys
	var stuck := []
	for row: Dictionary in Game.islands:
		var places: Array = row.nodes.map(map._node_pos)
		if _reach_all(places) < places.size():
			stuck.append(row.id)
	check("every level on every island can be chosen with the keys %s" % [stuck], stuck.is_empty())
	check("a level is three places, every island has levels 1 to 3", Game.islands.slice(1, 5).all(func(r: Dictionary) -> bool: return [1, 2, 3].all(func(l: int) -> bool: return r.nodes.filter(func(n: Dictionary) -> bool: return int(n.level) == l).size() == 3)) and Game.level_title(Game.level_row("level_2")) == "Level 1: The Old Ruins")
	check("level 2 of the ogres is two places, the secret place belongs to no level", Game.places_of(Game.level_row("level_4")).map(func(n: Dictionary) -> String: return n.id) == ["level_4", "level_5"] and Game.is_last_place(Game.level_row("level_5")) and not Game.is_last_place(Game.level_row("level_4")) and Game.level_title(Game.level_row("secret")) == "The Lily Grave")
	check("5 islands of 8 levels, 1 secret and a boss", Game.islands.slice(0, 5).all(func(r: Dictionary) -> bool: return r.nodes.filter(func(n: Dictionary) -> bool: return n.kind == "level").size() == 8 and r.nodes.size() == 10))
	await tap("pause")
	await wait(0.5)
	check("one step back shows all islands", map.visible and not map.near)
	await shot("21_map_world")
	check("with the King done the second island is open, the others are not, the last city is hidden", Game.is_island_open(Game.islands[0]) and Game.is_island_open(Game.islands[1]) and not Game.is_island_open(Game.islands[2]) and not map.is_shown(Game.islands[5]))
	check("all five islands can be chosen with the keys", _reach_all(range(5).map(map._middle)) == 5)
	await tap("move_right")
	check("right goes to another island", map.island != 0)
	map.island = 2
	await tap("interact")
	check("an island under the clouds stays shut", not map.near)
	await tap("full_map")
	check("the map closes and the menu has the focus again", not map.visible and menu._buttons["continue"].has_focus())
	# the whole story done: the city appears
	var keep: Array = Game.progress.completed.duplicate()
	for n: Dictionary in Game.story().slice(0, 45):
		Game.progress.completed.append(n.id)
	map.open()
	map.near = false
	await wait(0.6)
	check("after the five islands the last city appears", map.is_shown(Game.islands[5]) and Game.next_level().id == "city")
	await shot("22_map_end")
	for i in [1, 2, 3, 4]:
		map.island = i
		map.spot = 0
		map._from = map._view(i)
		map.near = true
		await wait(0.4)
		await shot("23_island_%s" % Game.islands[i].id)
		map.near = false
		await wait(0.4)
	Game.progress.completed = keep
	map.close()
	# going back to an earlier level
	menu._buttons["map"].grab_focus()
	await tap("ui_accept")
	await wait(0.2)
	map.island = 0
	map.spot = 0
	check("a finished place can be visited again", map.level().id == "level_1" and map.card_line(map.level()) == "Go back there, place 1 of 3")
	await shot("24_map_again")
	await tap("interact")
	await wait_scene("Level1")
	var lv: Level = scene()
	check("an earlier level can be played again from the map, with the weapon you had", lv.name == "Level1" and lv.player.weapon_data().id == in_hand and "greatsword_earth" in Game.progress.weapons and lv.player.owned.size() == Game.progress.weapons.size() and lv.player.outfit == Game.read_save().outfit and lv.player.outfit == "king" and lv.quest.step == Quest.Step.DONE)
	await _visit(lv)
	# Continue: the next place borrows the scene of level 1 for a moment
	var row5: Dictionary = Game.level_row("ashen_1")
	row5.scene = Game.level_row("level_1").scene
	Game.change_scene(Game.MENU_SCENE)
	await wait_scene("MainMenu")
	scene()._on_pressed("continue")
	await wait_scene("Level1")
	check("Continue goes straight into the next level, without a map", scene().name == "Level1" and Game.progress.weapon == in_hand)
	row5.scene = ""


## Back in a place that was finished, after the King was beaten: nobody fights, everybody has something to say, the map leads anywhere.
func _visit(lv: Level) -> void:
	var p := lv.player
	check("visiting: nothing starts again, all ogres kneel, the gate is open, no arrow", lv.visiting and get_tree().get_nodes_in_group("enemies").all(func(e: Enemy) -> bool: return e.state == Enemy.State.DOWN) and lv.get_node("World/Gate").is_open and lv.quest.target() == Vector2.INF)
	check("no level can be started again from the pause menu", lv.pause_items().all(func(i: Array) -> bool: return i[0] != "retry"))
	var chief: Npc = lv.quest.person
	p.position = chief.position + Vector2(26, 12)
	p.camera.reset_smoothing()
	await wait(0.5)
	await shot("25_visit_chief")
	await tap("interact")
	check("the chief congratulates you", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Line").text == Game.npcs.npc_chief.king[0])
	await shot("26_visit_thanks")
	await tap("interact")
	check("everybody who can talk has something to say about the King", Game.npcs.values().all(func(n: Dictionary) -> bool: return n.get("king", []).size() >= 2))
	await tap("full_map")
	for k in Game.islands[0].nodes.size():
		if Game.islands[0].nodes[k].id == "level_7":
			lv.map.spot = k
	await tap("interact")
	await wait_scene("Level7")
	lv = scene()
	check("the map leads from the village straight to the fortress", lv.name == "Level7" and lv.visiting and lv.player.position.y > 1500.0 and lv.fight.is_won())
	Game.change_scene("res://scenes/world/palace.tscn")
	await wait_scene("Palace")
	lv = scene()
	var king: Ogre = lv.get_node("World/King")
	check("the King still kneels in his hall and can be spoken to", lv.visiting and king.state == Enemy.State.DOWN and king.burning and king.prompt() == "Talk")
	lv.player.position = lv.get_node("World/Gate").position + Vector2(0, 30)
	await wait(0.2)
	await hold("move_up", 0.6)
	await wait(0.4)
	check("the gate to the sea opens the map, there is no second ending", lv.map.visible and not lv.finished)
	await tap("full_map")
	await wait(0.4)


## How many of these places the direction keys can get to from the first one.
func _reach_all(places: Array) -> int:
	var seen := {0: true}
	var todo := [0]
	while not todo.is_empty():
		var at: int = todo.pop_back()
		for way: Vector2 in WorldMap.WAYS.values():
			var to := WorldMap.nearest(places, at, way)
			if to >= 0 and not seen.has(to):
				seen[to] = true
				todo.append(to)
	return seen.size()


## Inventory in the level: open, choose the other weapon, close.
func _inventory(lv: Level) -> void:
	var p := lv.player
	var bag := lv.inventory
	await tap("inventory")
	check("the inventory opens and the game stands still", bag.visible and get_tree().paused)
	check("the weapon in hand is chosen first", bag.chosen().id == p.weapon_data().id and p.owned.size() == 2)
	await shot("44_inventory")
	await tap("move_left")
	check("another weapon can be looked at without taking it", bag.chosen().id == "sword_basic" and p.weapon_data().id == "battle_axe")
	await tap("interact")
	check("the chosen weapon goes in your hand", p.weapon_data().id == "sword_basic")
	await wait(0.4)
	await shot("45_inventory_sword")
	await tap("move_right")
	await tap("interact")
	await tap("inventory")
	check("the inventory closes, the choice is saved", not bag.visible and not get_tree().paused and p.weapon_data().id == "battle_axe" and Game.read_save().weapon == "battle_axe")
	var all := p.owned.duplicate()
	for w: Dictionary in Game.weapons:
		if w.chapter != "test":
			p.give_weapon(w.id, false)
	bag.open(p)
	bag.cursor = 6
	await wait(0.1)
	await shot("46_inventory_full")
	bag.close()
	p.owned.assign(all)
	Game.progress.weapons = ["sword_basic", "battle_axe"]
	Game.save_progress()
	# the map from inside a level
	await tap("full_map")
	check("the map opens inside a level", lv.map.visible and get_tree().paused and lv.map.card_line(lv.map.level()) == "You are here, place 1 of 3")
	await tap("full_map")
	check("and closes again", not lv.map.visible and not get_tree().paused and lv.is_inside_tree())


func steer(p: Player, to: Vector2, near := 14.0, tries := 260) -> bool:
	for i in tries:
		var d := to - p.position
		if d.length() < near:
			break
		for a: Array in [["move_left", d.x < -5], ["move_right", d.x > 5], ["move_up", d.y < -5], ["move_down", d.y > 5]]:
			if a[1]:
				Input.action_press(a[0])
			else:
				Input.action_release(a[0])
		await wait(0.02)
	for a: String in ["move_left", "move_right", "move_up", "move_down"]:
		Input.action_release(a)
	await get_tree().physics_frame
	return p.position.distance_to(to) < near + 8.0


## Every spot of the level the player's body can get to from a start point, on an 8 px grid.
func reachable(lv: Level, from: Vector2) -> Dictionary:
	var space := lv.get_world_2d().direct_space_state
	var q := PhysicsShapeQueryParameters2D.new()
	var body := CircleShape2D.new()
	body.radius = 7.0
	q.shape = body
	q.collision_mask = 1
	var seen := {}
	var todo: Array[Vector2i] = [Vector2i(from / 8.0)]
	seen[todo[0]] = true
	while not todo.is_empty():
		var c: Vector2i = todo.pop_back()
		for n: Vector2i in [c + Vector2i.LEFT, c + Vector2i.RIGHT, c + Vector2i.UP, c + Vector2i.DOWN]:
			if seen.has(n):
				continue
			q.transform = Transform2D(0.0, Vector2(n) * 8.0)
			if space.intersect_shape(q, 1).is_empty():
				seen[n] = true
				todo.append(n)
	return seen


func can_reach(area: Dictionary, at: Vector2, within := 26.0) -> bool:
	for c: Vector2i in area:
		if (Vector2(c) * 8.0).distance_to(at) < within:
			return true
	return false


const HOUSES := ["LongHouse", "BackHouse", "GardenHouse", "Shop", "FarmHouse", "Cottage", "Mill"]


func _houses(lv: Level) -> void:
	var p := lv.player
	var talked := 0
	var searched := 0
	for n: String in HOUSES:
		var door: Node2D = lv.get_node("World/%sDoor" % n)
		p.position = door.position + Vector2(0, 22)
		p.camera.reset_smoothing()
		await wait(0.1)
		if n == "LongHouse":
			await shot("41_house_door")
		Input.action_press("move_up")
		for i in 40:
			await wait(0.05)
			if lv.inside:
				break
		Input.action_release("move_up")
		check("%s: walking into the door brings you inside" % n, lv.inside != null)
		if lv.inside == null:
			continue
		await wait(1.0)
		await shot("42_inside_%s" % n)
		var room := lv.inside
		check("%s: the room fills the screen" % n, p.camera.get_screen_center_position().distance_to(room.position + Vector2(320, 180)) < 2.0)
		var inner := reachable(lv, p.global_position)
		var all := inner.size() > 200 and inner.size() < 3000
		for c: Node in room.get_children():
			if c.is_in_group("interactable"):
				all = all and can_reach(inner, c.global_position, 34.0 if c is Npc else c.reach - 4.0)
				talked += 1 if c is Npc else 0
				searched += 0 if c is Npc else 1
		check("%s: closed room, everything in it can be reached (%d spots)" % [n, inner.size()], all)
		if n == "LongHouse":
			var had := p.potions_health
			p.potions_health = 1
			p.global_position = room.get_node("DrawersLook").global_position + Vector2(-34, 6)
			await wait(0.1)
			await tap("interact")
			check("the drawers hide a potion", p.potions_health == 2 and lv.dialogue.visible)
			await wait(0.2)
			await shot("43_drawers")
			await tap("interact")
			await tap("interact")
			check("only once", p.potions_health == 2)
			await tap("interact")
			p.potions_health = had
		p.global_position = room.global_position + room.exit_point + Vector2(0, -20)
		Input.action_press("move_down")
		for i in 50:
			await wait(0.05)
			if lv.inside == null:
				break
		Input.action_release("move_down")
		await wait(0.9)
		check("%s: stepping on the mat brings you back to the door" % n, lv.inside == null and p.position.distance_to(door.position) < 40.0)
	check("two villagers live inside, and there is something to look at in every house", talked == 2 and searched >= 14)


func _village() -> void:
	const S := 1.9
	var lv: Level = scene()
	var p := lv.player
	var ogres := get_tree().get_nodes_in_group("enemies")
	check("level 1 starts in the clearing at the bottom left", lv.name == "Level1" and p.position.distance_to(Vector2(370, 1600)) < 8.0)
	check("level screen is clean: no help, no test keys", lv.help == null and p.ability_id() == "" and p.owned.size() == 1)
	check("the goal is shown", lv.goal._text == "Talk to the village chief at the well." and lv.quest.step == Quest.Step.MEET)
	await wait(0.3)
	await shot("30_level_start")
	# patrol
	var scout: Ogre = lv.get_node("World/Scout1")
	var seen_at := scout.position
	await wait(3.0)
	check("ogres patrol while they have not seen you", scout.position.distance_to(seen_at) > 20.0 and scout.state == Enemy.State.IDLE)
	for e: Enemy in ogres:
		e.passive = true
	# what can be reached at all
	await get_tree().physics_frame
	var area := reachable(lv, p.position)
	print("        reachable spots: ", area.size())
	var goals := {"well": Vector2(690, 520) * S, "bridge": Vector2(1105, 478) * S, "camp": Vector2(1230, 300) * S, "gate": Vector2(1558, 128) * S, "ruins and lily font": lv.get_node("World/LilyFont").position, "cave chest": lv.get_node("World/Chest").position}
	for n: String in ["PotionNook", "PotionCamp", "PotionEast", "PotionStart", "OldMan", "Elder", "Chief"]:
		goals[n] = lv.get_node("World/" + n).position
	for n: String in goals:
		check("can be reached on foot: %s" % n, can_reach(area, goals[n]))
	for n: String in HOUSES:
		check("the door can be reached: %s" % n, can_reach(area, lv.get_node("World/%sDoor" % n).position + Vector2(0, 6), 12.0))
	var out := 0
	for c: Vector2i in area:
		var at := Vector2(c) * 8.0
		if at.x < 0 or at.y < 0 or at.x > lv.level_size.x or at.y > lv.level_size.y:
			out += 1
	check("nothing outside the level can be reached", out == 0)
	check("the gate shuts off what lies behind it", not can_reach(area, Vector2(1558, 80) * S, 10.0))
	var inside := 0
	for e: Enemy in ogres:
		if can_reach(area, e.position, 14.0):
			inside += 1
	check("all %d ogres stand on open ground" % ogres.size(), inside == ogres.size() and ogres.size() == 17)
	# the main road, walked with the keys (the patrols stand aside, they are solid)
	scout.position = Vector2(330, 672) * S
	lv.get_node("World/Scout2").position = Vector2(440, 512) * S
	lv.get_node("World/Bully1").position = Vector2(880, 512) * S
	lv.get_node("World/Bully2").position = Vector2(990, 512) * S
	p._invulnerable = 999.0
	Input.action_press("sprint")
	var all := true
	for q: Vector2 in [Vector2(200, 780), Vector2(214, 722), Vector2(272, 668), Vector2(335, 612), Vector2(400, 566), Vector2(560, 532), Vector2(700, 530), Vector2(830, 484), Vector2(960, 480), Vector2(1030, 480), Vector2(1105, 479), Vector2(1180, 477), Vector2(1225, 430), Vector2(1290, 388), Vector2(1345, 352), Vector2(1430, 304), Vector2(1492, 268), Vector2(1532, 222), Vector2(1526, 182), Vector2(1556, 140)]:
		var ok := await steer(p, q * S)
		if not ok:
			print("        stopped at ", p.position / S, " on the way to ", q)
		all = all and ok
		if q.x == 1105.0:
			await shot("31_level_bridge")
			check("the camera follows and stays inside the level", p.camera.get_screen_center_position().distance_to(p.position) < 60.0)
	Input.action_release("sprint")
	check("the whole main road can be walked, over the bridge and up to the gate", all)
	await hold("move_up", 0.6)
	var gate := lv.get_node("World/Gate")
	check("the gate is shut and says why", p.position.y > gate.position.y and not lv.finished and gate.prompt().contains("village chief"))
	await shot("36_level_gate")
	# solid things
	for t: Array in [["house", Vector2(425, 520), "move_up", "y", 486.0], ["well", Vector2(684, 530), "move_up", "y", 503.0], ["river", Vector2(1000, 520), "move_right", "x", 1140.0], ["fence", Vector2(490, 760), "move_up", "y", 740.0], ["forest", Vector2(300, 850), "move_down", "y", 940.0]]:
		p.position = t[1] * S
		await hold(t[2], 0.9)
		var v: float = p.position[t[3]] / S
		check("the %s is solid" % t[0], v > t[4] if t[2] == "move_up" else v < t[4])
	# people
	p.position = lv.get_node("World/Elder").position + Vector2(-26, 8)
	p.camera.reset_smoothing()
	await wait(0.2)
	await tap("interact")
	check("the Elder sends you to the chief", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Line").text.contains("The chief"))
	await shot("37_level_elder")
	check("the talk box stays on the screen", lv.dialogue.get_global_rect().end.y <= 356.0)
	await tap("interact")
	check("villagers cannot be hit", lv.get_node("World/Elder").is_in_group("hittable") == false)
	await _chief(lv)
	await _houses(lv)
	# hidden places
	p.position = lv.get_node("World/Chest").position + Vector2(4, 26)
	p.camera.reset_smoothing()
	await wait(0.2)
	await tap("interact")
	check("the chest in the cave holds the battle axe", p.weapon_data().id == "battle_axe" and "battle_axe" in Game.progress.weapons)
	await wait(0.5)
	await shot("33_level_chest")
	await _inventory(lv)
	p.health = 50.0
	p.position = lv.get_node("World/LilyFont").position + Vector2(0, 26)
	p.camera.reset_smoothing()
	await wait(0.2)
	await tap("interact")
	check("the lily font in the ruins heals", is_equal_approx(p.health, 100.0))
	await shot("34_level_ruins")
	p.health = 40.0
	await tap("potion_health")
	check("a healing potion works in the level", p.health > 40.0)
	# a real fight with sword blows against the first ogre
	p._invulnerable = 0.0
	p.health = 100.0
	p.position = Vector2(200, 760) * S
	p.camera.reset_smoothing()
	for e: Enemy in ogres:
		e.passive = false
	var hurt := 100.0
	for i in 900:
		if scout.state == Enemy.State.DOWN or p.state == Player.State.DOWN:
			break
		var d := scout.position - p.position
		p.aim = d.normalized()
		p._face(d)
		if d.length() < 46.0:
			await tap("attack")
		else:
			await steer(p, p.position + d.limit_length(24.0), 6.0, 10)
		hurt = minf(hurt, p.health)
	check("the first ogre can be fought and incapacitated with normal blows (lowest health %d)" % int(hurt), scout.state == Enemy.State.DOWN and p.state != Player.State.DOWN)
	await shot("32_level_fight")
	var far := ogres.filter(func(e: Enemy) -> bool: return e.position.x > 1000.0 * S and e.state != Enemy.State.IDLE)
	check("ogres of other encounters stay where they are", far.is_empty())
	var spot := scout.position
	await steer(p, spot + Vector2(0, -30), 10.0)
	await steer(p, spot + Vector2(0, 30), 10.0, 120)
	check("an incapacitated ogre does not block the way or attack", p.position.distance_to(spot + Vector2(0, 30)) < 20.0 and scout.state == Enemy.State.DOWN)
	# camp
	p.rise()
	p.position = Vector2(1240, 345) * S
	p.camera.reset_smoothing()
	var most := 0
	for i in 60:
		await wait(0.05)
		most = maxi(most, ogres.filter(func(e: Ogre) -> bool: return e.act != "").size())
		p.health = 100.0
	await shot("35_level_camp")
	check("camp ogres attack, never more than three at once (%d)" % most, most >= 1 and most <= 3)
	# falling down
	p._invulnerable = 0.0
	p.take_hit(900.0)
	await wait(0.6)
	await tap("reset_room")
	await wait_scene("Level1")
	lv = scene()
	p = lv.player
	check("after falling you start in the clearing and keep the axe", p.position.distance_to(Vector2(370, 1600)) < 40.0 and p.weapon_data().id == "battle_axe" and p.health == 100.0)
	check("the chest stays open", lv.get_node("World/Chest").is_open)
	check("what you did is kept: the scout is still on his knees, the chief still waits", lv.get_node("World/Scout1").state == Enemy.State.DOWN and lv.quest.step == Quest.Step.BUSY and lv.quest.count() >= 1)
	# the end: all ogres
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		e.passive = true
	gate = lv.get_node("World/Gate")
	p.position = Vector2(1000, 600) * S
	p.camera.reset_smoothing()
	for n: String in ["GuardWest", "GuardEast"]:
		lv.get_node("World/" + n).take_hit(900.0)
	await wait(0.2)
	check("both guards down is not enough, the gate stays shut", not gate.is_open and gate.prompt().contains("Ogres still hold"))
	while lv.quest.left().size() > 3:
		lv.quest.left()[0].take_hit(900.0)
	await wait(0.2)
	check("the last three ogres are pointed out", lv.quest.target() != Vector2.INF and lv.goal._text == "Ogres incapacitated: 14 of 17")
	await wait(0.5)
	await shot("60_quest_last_ogres")
	while not lv.quest.left().is_empty():
		lv.quest.left()[0].take_hit(900.0)
	await wait(0.6)
	var chief: Npc = lv.get_node("World/Chief")
	check("all ogres down: an arrow back to the chief, the gate still shut", lv.quest.step == Quest.Step.BACK and lv.quest.target() == chief.global_position and not gate.is_open)
	await shot("61_quest_arrow")
	for n: String in ["Elder", "OldMan"]:
		p.position = lv.get_node("World/" + n).position + Vector2(-26, 8)
		await wait(0.2)
		await tap("interact")
		check("%s thanks you" % n, lv.get_node("Hud/Dialogue/Text/Line").text.to_lower().contains("thank"))
		await tap("interact")
	p.position = chief.position + Vector2(-28, 10)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("62_quest_back")
	await tap("interact")
	check("the chief thanks you, the gate is not open during the talk", lv.dialogue.visible and lv._more.visible and not gate.is_open)
	await tap("interact")
	await wait(0.2)
	await shot("63_quest_thanks")
	await tap("interact")
	check("last page", lv.dialogue.visible and not lv._more.visible and not gate.is_open)
	await tap("interact")
	check("after the talk the gate opens", gate.is_open and lv.quest.step == Quest.Step.DONE and not lv.finished)
	p.position = Vector2(1558, 150) * S
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("38_level_open_gate")
	await hold("move_up", 0.7)
	check("walking through the gate finishes this place, the level goes on without a panel", Game.is_done("level_1") and (not is_instance_valid(lv) or not lv.get_node("Menus").get_child(-1) is LevelComplete))


## The quest starts: four pages, walking away in the middle agrees to nothing.
func _chief(lv: Level) -> void:
	var p := lv.player
	var chief: Npc = lv.get_node("World/Chief")
	p.position = chief.position + Vector2(-28, 10)
	p.camera.reset_smoothing()
	await wait(0.3)
	await shot("64_quest_chief")
	await tap("interact")
	await tap("interact")
	check("the chief tells his story in pages", lv.dialogue.visible and lv._more.visible and lv.quest.step == Quest.Step.MEET)
	await hold("move_left", 0.4)
	check("walking away stops the talk and the quest has not started", not lv.dialogue.visible and lv.quest.step == Quest.Step.MEET)
	p.position = chief.position + Vector2(-28, 10)
	await wait(0.2)
	await tap("interact")
	check("he asks from the beginning again", lv.get_node("Hud/Dialogue/Text/Line").text.contains("I am the chief"))
	await tap("interact")
	await wait(0.1)
	check("he speaks of the torture chamber", lv.get_node("Hud/Dialogue/Text/Line").text.contains("torture chamber"))
	await shot("65_quest_talk")
	for i in 3:
		await tap("interact")
	check("after the last page the quest runs", lv.quest.step == Quest.Step.BUSY and not lv.dialogue.visible and lv.goal._text.contains("every ogre"))
	await tap("interact")
	check("while it runs he has something else to say", lv.dialogue.visible and not lv._more.visible)
	await tap("interact")


## Level 2: everything can be reached, both roads can be walked, the big guard can be beaten, the gate ends the level.
func _ruins() -> void:
	const S := 1.9
	var lv: Level = scene()
	var p := lv.player
	var ogres := get_tree().get_nodes_in_group("enemies")
	check("the ruins starts at the bottom left with the weapons from level 1", p.position.distance_to(Vector2(150, 880) * S) < 8.0 and p.owned.size() == 2 and p.weapon_data().id == "battle_axe")
	check("the ruins shows its goal", lv.goal._text == "Talk to the woman by the road.")
	await wait(0.4)
	await shot("50_ruins_start")
	for e: Enemy in ogres:
		e.passive = true
	await get_tree().physics_frame
	var area := reachable(lv, p.position)
	print("        reachable spots: ", area.size())
	var goals := {"great square": Vector2(860, 590) * S, "gate": Vector2(1508, 136) * S, "arch with the steps": Vector2(1226, 330) * S, "left ring": Vector2(330, 262) * S, "end of the southern road": Vector2(1345, 735) * S}
	for n: String in ["Chest", "LilyFont", "PotionStart", "PotionLoop", "PotionPillar", "PotionDeadEnd", "RuneText", "PillarText", "Runaway", "Carpenter", "Grandmother", "Miller", "ArmorStand"]:
		goals[n] = lv.get_node("World/" + n).position
	for n: String in goals:
		check("ruins, can be reached on foot: %s" % n, can_reach(area, goals[n]))
	var out := 0
	for c: Vector2i in area:
		var at := Vector2(c) * 8.0
		if at.x < 0 or at.y < 0 or at.x > lv.level_size.x or at.y > lv.level_size.y:
			out += 1
	check("ruins: nothing outside the level can be reached", out == 0)
	check("ruins: the forest below the cliffs cannot be reached", not can_reach(area, Vector2(900, 850) * S, 40.0) and not can_reach(area, Vector2(200, 520) * S, 40.0) and not can_reach(area, Vector2(1420, 520) * S, 20.0) and not can_reach(area, Vector2(900, 250) * S, 20.0))
	check("ruins: the gate shuts off what lies behind it", not can_reach(area, Vector2(1508, 80) * S, 10.0))
	var inside := ogres.filter(func(e: Enemy) -> bool: return can_reach(area, e.position, 14.0)).size()
	check("ruins: all %d ogres stand on open ground" % ogres.size(), inside == ogres.size() and ogres.size() == 13)
	# walk both roads with the keys, past the ogres (they are solid, so not for this walk)
	var layers := {}
	for e: Enemy in ogres:
		layers[e] = e.collision_layer
		e.collision_layer = 0
	p._invulnerable = 999.0
	Input.action_press("sprint")
	var all := true
	for q: Vector2 in [Vector2(225, 828), Vector2(330, 808), Vector2(410, 780), Vector2(448, 722), Vector2(520, 660), Vector2(620, 580), Vector2(740, 560), Vector2(900, 580), Vector2(1010, 570), Vector2(1070, 480), Vector2(1190, 440), Vector2(1250, 412), Vector2(1335, 394), Vector2(1408, 350), Vector2(1430, 300), Vector2(1420, 238), Vector2(1470, 196), Vector2(1508, 150)]:
		var ok := await steer(p, q * S)
		if not ok:
			print("        stopped at ", p.position / S, " on the way to ", q)
		all = all and ok
		if q.x == 900.0:
			await shot("51_ruins_square")
	check("ruins: the main road can be walked, over the square and up to the gate", all)
	var gate := lv.get_node("World/Gate")
	check("ruins: the gate is shut and says why", not lv.finished and gate.prompt().contains("key"))
	all = true
	for q: Vector2 in [Vector2(1420, 232), Vector2(1330, 198), Vector2(1250, 166), Vector2(1140, 160), Vector2(1040, 142), Vector2(900, 144), Vector2(780, 160), Vector2(676, 198), Vector2(626, 250), Vector2(598, 318), Vector2(530, 360), Vector2(440, 380), Vector2(352, 364), Vector2(300, 326), Vector2(222, 292), Vector2(182, 246), Vector2(212, 210), Vector2(302, 222), Vector2(330, 262)]:
		var ok := await steer(p, q * S)
		if not ok:
			print("        stopped at ", p.position / S, " on the way to ", q)
		all = all and ok
	check("ruins: the high road to the left ring can be walked too, through the arch", all)
	Input.action_release("sprint")
	await shot("52_ruins_ring")
	for t: Array in [["cliff", Vector2(800, 700), "move_down", "y", 790.0], ["great pillar", Vector2(956, 560), "move_up", "y", 500.0], ["pillar", Vector2(554, 610), "move_up", "y", 566.0], ["edge of the high road", Vector2(900, 160), "move_down", "y", 215.0]]:
		p.position = t[1] * S
		await hold(t[2], 0.9)
		var v: float = p.position[t[3]] / S
		check("ruins: the %s is solid" % t[0], v > t[4] if t[2] == "move_up" else v < t[4])
	p.position = lv.get_node("World/RuneText").position + Vector2(4, 22)
	p.camera.reset_smoothing()
	await wait(0.2)
	await tap("interact")
	check("the rune stone can be read", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Line").text.contains("carving names"))
	await wait(0.1)
	await shot("53_ruins_stone")
	await tap("interact")
	p.position = lv.get_node("World/Chest").position + Vector2(-6, 26)
	p.camera.reset_smoothing()
	await wait(0.2)
	await tap("interact")
	check("the chest in the ring of stones holds the twin hand axes", p.weapon_data().id == "hand_axe_b" and "hand_axe_b" in Game.progress.weapons)
	await wait(0.6)
	await shot("54_ruins_chest")
	# the easter egg: armor behind the great pillar
	p.position = lv.get_node("World/ArmorStand").position + Vector2(0, 26)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("66_armor_found")
	await tap("interact")
	check("the hidden armor is put on and saved", p.outfit == "ironfang" and Game.progress.outfit == "ironfang" and p.visual.sprite_frames.resource_path.contains("player_ironfang"))
	await wait(0.5)
	await shot("67_armor_on")
	await tap("inventory")
	var bag := lv.inventory
	await tap("next_weapon")
	check("the inventory has a page for armor", bag.page == 1 and bag.count() == 2 and bag.cursor == 1)
	await wait(0.3)
	await shot("68_inventory_armor")
	await tap("move_left")
	await tap("interact")
	check("you can put your old clothes back on", p.outfit == "traveler" and p.visual.sprite_frames.resource_path.contains("/player/"))
	await tap("move_right")
	await tap("interact")
	await tap("inventory")
	check("the choice is saved", not bag.visible and Game.read_save().outfit == "ironfang")
	# the quest
	var runaway: Npc = lv.get_node("World/Runaway")
	p.position = runaway.position + Vector2(-28, 10)
	p.camera.reset_smoothing()
	await wait(0.3)
	await shot("69_runaway")
	for i in 5:
		await tap("interact")
	check("the runaway asks you to free three villagers", lv.quest.step == Quest.Step.BUSY and lv.quest._things.size() == 3)
	var carpenter: Prisoner = lv.get_node("World/Carpenter")
	p.position = carpenter.position + Vector2(-26, 10)
	p.camera.reset_smoothing()
	await wait(0.3)
	await tap("interact")
	check("a prisoner cannot be untied while an ogre watches", carpenter.tied and lv.dialogue.visible)
	await shot("70_prisoner")
	await tap("interact")
	# the square: three ogres
	for e: Enemy in ogres:
		e.collision_layer = layers[e]
		e.passive = false
	p._invulnerable = 0.0
	p.position = Vector2(820, 535) * S
	p.camera.reset_smoothing()
	var most := 0
	for i in 60:
		await wait(0.05)
		most = maxi(most, ogres.filter(func(e: Ogre) -> bool: return e.act != "").size())
		p.health = 100.0
	await shot("55_ruins_fight")
	check("ruins: the ogres on the square attack, at most three at once (%d)" % most, most >= 1 and most <= 3)
	for e: Enemy in ogres:
		e.passive = e.name != "GateGuard"
		if e.passive:
			e.act = ""
			e.take_hit(900.0)
	p._invulnerable = 0.0
	for n: String in ["Carpenter", "Grandmother", "Miller"]:
		var who: Prisoner = lv.get_node("World/" + n)
		p.position = who.position + Vector2(-26, 10)
		p.camera.reset_smoothing()
		await wait(0.2)
		await tap("interact")
		check("%s can be untied when the guards are down" % n, not who.tied and lv.dialogue.visible)
		await tap("interact")
	check("all free: back to the runaway", lv.quest.step == Quest.Step.BACK and lv.quest.target() == runaway.global_position)
	p.position = runaway.position + Vector2(-28, 10)
	await wait(0.2)
	for i in 4:
		await tap("interact")
	check("she gives you the key, but the big guard still stands", lv.quest.step == Quest.Step.DONE and not lv.get_node("World/Gate").is_open and lv.get_node("World/Gate").prompt().contains("1"))
	# the big guard, with real blows
	var guard: Ogre = lv.get_node("World/GateGuard")
	p.health = 100.0
	p.give_weapon("battle_axe")
	p.position = Vector2(1480, 210) * S
	p.camera.reset_smoothing()
	var low := 100.0
	var shown := false
	for i in 1200:
		if guard.state == Enemy.State.DOWN or p.state == Player.State.DOWN:
			break
		var d := guard.position - p.position
		p.aim = d.normalized()
		p._face(d)
		if guard.act != "" and guard.act != "dizzy" and d.length() < 100.0:      # step back while he swings
			await steer(p, (p.position - d.normalized() * 30.0).clamp(Vector2(1340, 150) * S, Vector2(1640, 215) * S), 6.0, 8)
		elif d.length() < 54.0:
			await tap("attack")
			if not shown:
				shown = true
				await shot("56_ruins_guard")
		else:
			await steer(p, p.position + d.limit_length(24.0), 6.0, 10)
		if p.health < 40.0 and p.potions_health > 0:
			await tap("potion_health")
		low = minf(low, p.health)
	check("the big guard can be beaten with normal blows and potions (lowest health %d)" % int(low), guard.state == Enemy.State.DOWN and p.state != Player.State.DOWN)
	await wait(0.4)
	check("ruins: the gate opens when he kneels", gate.is_open and not lv.finished)
	await shot("57_ruins_gate_open")
	p.position = Vector2(1508, 150) * S
	await wait(0.2)
	await hold("move_up", 0.7)
	check("ruins: through the gate, again without a panel", Game.is_done("level_2") and (not is_instance_valid(lv) or not lv.get_node("Menus").get_child(-1) is LevelComplete))


## Level 1, third place: the keep. Mission, scene, boss, sword, end of the level.
func _keep() -> void:
	const S := 1.9
	var lv: Level = scene()
	var p := lv.player
	var ogres := get_tree().get_nodes_in_group("enemies")
	var boss: Warden = lv.get_node("World/Warden")
	check("keep: starts at the bottom left with the weapons you had", p.position.distance_to(Vector2(150, 888) * S) < 8.0 and p.owned.size() == Game.progress.weapons.size())
	check("keep: the name of the place and the first task are shown", lv.hud.get_node("Message").text == "The Warden's Keep" and lv.goal._text == "Talk to the smith by the road.")
	await wait(0.4)
	await shot("80_keep_start")
	for e: Enemy in ogres:
		e.passive = true
	await get_tree().physics_frame
	var area := reachable(lv, p.position)
	print("        reachable spots: ", area.size())
	var goals := {"courtyard": Vector2(660, 650) * S, "foot of the great stairs": Vector2(940, 550) * S, "torture chamber": Vector2(1230, 660) * S}
	for n: String in ["Chest", "LilyFont", "PotionTower", "PotionYard", "PotionCells", "PotionStairs", "RackText", "GateText", "TowerText", "Smith"]:
		goals[n] = lv.get_node("World/" + n).position
	for n: String in ["Cell1", "Cell2", "Cell3"]:
		goals[n] = lv.get_node("World/" + n).position + Vector2(0, 24)
	for n: String in goals:
		check("keep, can be reached on foot: %s" % n, can_reach(area, goals[n]))
	var out := 0
	for c: Vector2i in area:
		var at := Vector2(c) * 8.0
		if at.x < 0 or at.y < 0 or at.x > lv.level_size.x or at.y > lv.level_size.y:
			out += 1
	check("keep: nothing outside the level can be reached", out == 0)
	check("keep: the arena is shut before the mission is done", not can_reach(area, boss.position, 60.0) and not can_reach(area, Vector2(1480, 196) * S, 30.0))
	var inside := ogres.filter(func(e: Enemy) -> bool: return can_reach(area, e.position, 14.0)).size()
	check("keep: all %d ogres stand on open ground, only the Warden is in the arena" % ogres.size(), inside == ogres.size() - 1 and ogres.size() == 9)
	var layers := {}
	for e: Enemy in ogres:
		layers[e] = e.collision_layer
		e.collision_layer = 0
	p._invulnerable = 999.0
	Input.action_press("sprint")
	var all := true
	for q: Vector2 in [Vector2(215, 850), Vector2(290, 806), Vector2(318, 700), Vector2(345, 646), Vector2(400, 606), Vector2(480, 610), Vector2(620, 660), Vector2(820, 610), Vector2(900, 590), Vector2(1000, 600), Vector2(1090, 656), Vector2(1200, 656), Vector2(1340, 656), Vector2(1450, 660), Vector2(1450, 800), Vector2(1200, 804), Vector2(1000, 800)]:
		var ok := await steer(p, q * S)
		if not ok:
			print("        stopped at ", p.position / S, " on the way to ", q)
		all = all and ok
		if q.x in [620.0, 1200.0]:
			await shot("81_keep_%d" % (q.x + q.y))
	check("keep: the road can be walked, over the courtyard, through the torture chamber and down to the cells", all)
	Input.action_release("sprint")
	# the cells are locked
	var girl: CellPrisoner = lv.get_node("World/Cell1")
	p.position = girl.position + Vector2(0, 26)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("82_keep_cells")
	await tap("interact")
	check("a cell cannot be opened without the key", girl.tied and lv.dialogue.visible)
	await tap("interact")
	var smith: Npc = lv.get_node("World/Smith")
	p.position = smith.position + Vector2(-28, 10)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("83_smith")
	for i in 5:
		await tap("interact")
	var jailer: Ogre = lv.get_node("World/Jailer")
	check("the smith asks for his daughter, the arrow points to the jailer", lv.quest.step == Quest.Step.BUSY and lv.quest._things.size() == 3 and lv.quest.target() == jailer.global_position)
	for e: Enemy in ogres:
		e.collision_layer = layers[e]
	jailer.take_hit(900.0)
	await wait(0.2)
	check("the jailer drops the key", lv.quest.has_key() and lv.goal._text.contains("cell key"))
	p.position = girl.position + Vector2(0, 26)
	p.camera.reset_smoothing()
	await wait(0.2)
	await tap("interact")
	check("not while an ogre is watching", girl.tied)
	await tap("interact")
	for e: Enemy in ogres:
		if e != boss:
			e.take_hit(900.0)
	for n: String in ["Cell1", "Cell2", "Cell3"]:
		var who: CellPrisoner = lv.get_node("World/" + n)
		p.position = who.position + Vector2(0, 26)
		p.camera.reset_smoothing()
		await wait(0.2)
		await tap("interact")
		check("%s: the cell opens" % n, not who.tied and lv.dialogue.visible)
		await wait(0.9)
		if n == "Cell2":
			await shot("84_cell_open")
		await tap("interact")
	check("all three free: back to the smith", lv.quest.step == Quest.Step.BACK)
	p.position = smith.position + Vector2(-28, 10)
	await wait(0.2)
	for i in 4:
		await tap("interact")
	var entry: Grille = lv.get_node("World/StairGrille")
	check("the smith opens the arena, the way out stays shut", lv.quest.step == Quest.Step.DONE and not entry.is_shut and not lv.get_node("World/Gate").is_open)
	# falling down here: back at the foot of the stairs
	lv.retry()
	await wait(0.6)
	await wait_scene("Level3")
	lv = scene()
	p = lv.player
	boss = lv.get_node("World/Warden")
	entry = lv.get_node("World/StairGrille")
	check("after the mission you start again at the great stairs, everything stays done", p.position.distance_to(lv.get_node("World/BossStart").position) < 6.0 and lv.quest.step == Quest.Step.DONE and not entry.is_shut and lv.get_node("World/Jailer").state == Enemy.State.DOWN)
	await shot("85_stairs")
	p._invulnerable = 999.0
	check("keep: you can walk up the great stairs into the arena", await steer(p, Vector2(940, 400) * S) or lv.fight.part != BossFight.Part.OPEN)
	await wait(0.6)
	check("the boss scene starts: bars shut, you wait", lv.fight.part == BossFight.Part.SCENE and entry.is_shut and not p.controls_enabled)
	await wait(1.6)
	check("the Warden speaks first", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Name").text == "Vargun")
	await shot("86_boss_talk")
	await tap("interact")
	await shot("87_boss_talk2")
	for i in 3:
		await tap("interact")
	await wait(1.1)
	await shot("88_boss_title")
	await wait(1.5)
	check("the fight begins with the boss bar", lv.fight.part == BossFight.Part.FIGHT and p.controls_enabled and lv.hud.boss == boss and not boss.passive)
	# every move of the boss, one by one
	p._invulnerable = 0.0
	for m: Array in [["cut", 80.0, 0.62], ["slam", 110.0, 1.05], ["charge", 190.0, 1.0], ["bloom", 130.0, 2.05]]:
		var hurt := 0
		for t in 4:
			boss._finish()
			boss._cool = {"cut": 99.0, "slam": 99.0, "charge": 99.0, "bloom": 99.0, "breath": 99.0}
			boss.position = Vector2(985, 270) * S
			p.position = boss.position + Vector2([-1, 1, 0, 0][t] * m[1], [0, 0, 1, -1][t] * minf(m[1], 120.0))
			p.health = 100.0
			p._invulnerable = 0.0
			p.camera.reset_smoothing()
			await wait(0.1)
			boss.start(m[0], 99.0)
			await wait(m[2])
			await shot("89_boss_%s_%d" % [m[0], t])
			for i in 60:
				if boss.act == "":
					break
				await wait(0.05)
			await wait(0.5)
			hurt += int(p.health < 100.0)
		check("boss move %s ends by itself and hurts who stands still (%d of 4)" % [m[0], hurt], boss.act == "" and hurt >= 3)
	# falling down in the fight: back to the great stairs, he keeps it short, his health is full again
	p._invulnerable = 0.0
	p.take_hit(999.0)
	await wait(1.2)
	check("falling in the arena shows how to rise", p.state == Player.State.DOWN and lv.down_panel.visible)
	await tap("reset_room")
	await wait(0.6)
	await wait_scene("Level3")
	lv = scene()
	p = lv.player
	boss = lv.get_node("World/Warden")
	entry = lv.get_node("World/StairGrille")
	await steer(p, Vector2(940, 400) * S)
	await wait(2.2)
	check("the second time he says only one line", lv.dialogue.visible and lv.fight.seen and lv._pages.is_empty())
	await tap("interact")
	await wait(2.6)
	check("and the fight starts again with full health", lv.fight.part == BossFight.Part.FIGHT and boss.health == boss.max_health and p.health == 100.0)
	# a fair fight with the battle axe and three potions, at most three tries like a player
	var low := 100.0
	var angry := false
	for attempt in 3:
		if p.state == Player.State.DOWN:
			p.rise()
			lv.down_panel.hide()
		if boss.state == Enemy.State.DOWN:
			break
		boss._cool = {}
		boss.health = boss.max_health
		boss.enraged = false
		boss._anim_speed = 1.0
		p.give_weapon("battle_axe")
		p.health = 100.0
		p.potions_health = 3
		p._invulnerable = 0.0
		p.position = Vector2(940, 400) * S
		low = 100.0
		var start := Time.get_ticks_msec()
		for i in 4000:
			if boss.state == Enemy.State.DOWN or p.state == Player.State.DOWN:
				break
			var d := boss.position - p.position
			p.aim = d.normalized()
			p._face(d)
			if boss.enraged and not angry:
				angry = true
				await shot("90_boss_angry")
			if boss.act == "charge" and boss.act_time > 0.45 and boss.act_time < 1.5:
				await steer(p, (p.position + d.orthogonal().normalized() * 40.0).clamp(boss.arena.position, boss.arena.end), 6.0, 8)
			elif boss.act in ["cut", "slam"] and boss.act_time < 1.1 or boss.act == "bloom" and boss.act_time > 0.5:
				var way := d.orthogonal().normalized() * 34.0 - d.normalized() * 26.0
				await steer(p, (p.position + way).clamp(boss.arena.position, boss.arena.end), 6.0, 8)
			elif d.length() < 62.0:
				await tap("attack")
			else:
				await steer(p, p.position + d.limit_length(24.0), 6.0, 10)
			if p.health < 45.0 and p.potions_health > 0:
				await tap("potion_health")
			low = minf(low, p.health)
		print("        boss fight: %.0f s, lowest health %d, potions left %d, boss health %d" % [(Time.get_ticks_msec() - start) / 1000.0, int(low), p.potions_health, int(boss.health)])
	check("the Warden can be beaten with the battle axe and three potions, in three tries", boss.state == Enemy.State.DOWN and p.state != Player.State.DOWN)
	check("he changes at half health", angry)
	if boss.state != Enemy.State.DOWN:
		if p.state == Player.State.DOWN:
			p.rise()
			lv.down_panel.hide()
		boss.take_hit(9999.0)
	await wait(3.2)
	check("on his knees he speaks again", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Name").text == "Vargun")
	await tap("interact")
	await shot("91_boss_beaten")
	for i in 3:
		await tap("interact")
	await wait(0.9)
	var drops := lv.get_node("World").get_children().filter(func(n: Node) -> bool: return n is WeaponDrop)
	check("he leaves the Green Stone Greatsword and both ways open", drops.size() == 1 and drops[0].weapon_id == "greatsword_earth" and not entry.is_shut and lv.get_node("World/Gate").is_open)
	p.position = drops[0].position + Vector2(10, 26)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("92_sword")
	await tap("interact")
	check("the sword is yours and saved", p.weapon_data().id == "greatsword_earth" and "greatsword_earth" in Game.read_save().weapons and p.ability_id() == "vines")
	await tap("inventory")
	await wait(0.3)
	await shot("93_inventory_sword")
	await tap("inventory")
	# the skill, on an ogre that is brought in for it
	var dummy: Ogre = load("res://scenes/actors/ogres/ogre_brute.tscn").instantiate()
	dummy.position = p.position + Vector2(70, 0)
	lv.get_node("World").add_child(dummy)
	await wait(0.2)
	p.mana = 100.0
	p._cooldown = 0.0
	p.aim = Vector2.RIGHT
	p._face(Vector2.RIGHT)
	var had := dummy.health
	await tap("ability")
	await wait(0.38)
	await shot("94_vines")
	check("right mouse: ground slam with vines, costs 30 mana, hurts and holds (%d damage)" % int(had - dummy.health), is_equal_approx(p.mana, 70.0) and dummy.health < had and dummy.held > 0.0)
	var hits := had - dummy.health
	check("the vines hit an enemy once per slam", hits > 30.0 and hits < 40.0)
	await tap("ability")
	check("the skill needs a moment before the next one", is_equal_approx(p.mana, 70.0))
	p.has_gauntlet = true
	check("no second mana weapon: with this sword the gauntlet does nothing", p.ability_id() == "vines")
	p.has_gauntlet = false
	dummy.queue_free()
	Input.action_press("sprint")
	all = true
	for q: Vector2 in [Vector2(1220, 260), Vector2(1310, 226), Vector2(1360, 214), Vector2(1430, 212), Vector2(1500, 190), Vector2(1562, 158)]:
		var ok := await steer(p, q * S, 10.0)
		if not ok:
			print("        stopped at ", p.position / S, " on the way to ", q)
		all = all and ok
		if q.x == 1430.0:
			await shot("95_bridge")
	Input.action_release("sprint")
	check("keep: over the bridge to the gate", all)
	await hold("move_up", 0.7)
	await wait(2.0)
	check("behind the Warden level 1 is complete", lv.finished and Game.is_done("level_3"))
	var end: LevelComplete = lv.get_node("Menus").get_child(-1)
	check("after level 1 you can go on or save", end is LevelComplete and end._buttons.size() == 2 and end._buttons[0].text == "Next level" and end._buttons[1].text == "Save game")
	await shot("96_level_complete")
	await tap("ui_accept")


## Level 2, second room: the ogre camp. Sneaking, the hall, and the way to the secret place.
func _camp() -> void:
	const S := 1.9
	var lv: Level = scene()
	var p := lv.player
	var ogres: Array = get_tree().get_nodes_in_group("enemies")
	var st := lv.stealth
	check("camp: starts at the bottom left with the weapons you had", p.position.distance_to(Vector2(64, 884) * S) < 10.0 and p.owned.size() == Game.progress.weapons.size())
	check("camp: the name of the place and the first task are shown", lv.hud.get_node("Message").text == "Last Hearth" and lv.goal._text == "Talk to the man by the road.")
	await wait(0.4)
	await shot("100_camp_start")
	for e: Enemy in ogres:
		e.passive = true
	await get_tree().physics_frame
	var area := reachable(lv, p.position)
	print("        reachable spots: ", area.size())
	var goals := {"the fire": Vector2(388, 616) * S, "the hall": Vector2(872, 490) * S, "yard of the first hut": Vector2(700, 345) * S, "the river path": Vector2(1510, 700) * S, "foot of the gate": Vector2(1592, 120) * S}
	for n: String in ["Chest", "LilyFont", "PotionRoad", "PotionTwins", "PotionTent", "PotionYard", "KeyPost", "Boatman", "StoneText", "HallDoor", "Boat"]:
		goals[n] = lv.get_node("World/" + n).position
	for n: String in goals:
		check("camp, can be reached on foot: %s" % n, can_reach(area, goals[n]))
	var out := 0
	for c: Vector2i in area:
		var at := Vector2(c) * 8.0
		if at.x < 0 or at.y < 0 or at.x > lv.level_size.x or at.y > lv.level_size.y:
			out += 1
	check("camp: nothing outside the level can be reached", out == 0)
	check("camp: the gate shuts off what lies behind it", not can_reach(area, Vector2(1592, 76) * S, 10.0))
	check("camp: all %d ogres stand on open ground" % ogres.size(), ogres.size() == 20 and ogres.all(func(e: Enemy) -> bool: return can_reach(area, e.position, 14.0)))
	var tufts := get_tree().get_nodes_in_group("high_grass")
	var usable := tufts.filter(func(g: Node2D) -> bool: return can_reach(area, g.position, 12.0)).size()
	print("        cannot be reached: ", tufts.filter(func(g: Node2D) -> bool: return not can_reach(area, g.position, 12.0)).map(func(g: Node2D) -> Vector2: return (g.position / S).round()))
	check("camp: you can stand in the high grass (%d of %d tufts)" % [usable, tufts.size()], usable > tufts.size() * 0.85 and tufts.size() > 70)
	# every road, every pair of stairs, both bridges
	var layers := {}
	for e: Enemy in ogres:
		layers[e] = e.collision_layer
		e.collision_layer = 0
	p._invulnerable = 9999.0
	Input.action_press("sprint")
	for road: Array in [
		["to the ruins over two stairs", [Vector2(98, 800), Vector2(170, 685), Vector2(206, 620), Vector2(208, 470), Vector2(217, 420), Vector2(217, 350), Vector2(240, 292), Vector2(276, 250), Vector2(276, 180)]],
		["over the wooden bridge to the hall", [Vector2(217, 350), Vector2(217, 440), Vector2(300, 456), Vector2(440, 462), Vector2(560, 512), Vector2(620, 522), Vector2(790, 522), Vector2(1060, 520)]],
		["around the east side to the gate stairs", [Vector2(1120, 580), Vector2(1190, 620), Vector2(1310, 556), Vector2(1408, 530), Vector2(1494, 450), Vector2(1520, 400), Vector2(1470, 345), Vector2(1390, 310), Vector2(1440, 266), Vector2(1580, 240), Vector2(1592, 215), Vector2(1592, 130)]],
		["back and up to the tents", [Vector2(1592, 230), Vector2(1440, 264), Vector2(1260, 272), Vector2(1080, 240), Vector2(908, 226), Vector2(908, 140), Vector2(960, 112), Vector2(1080, 142)]],
		["over the small bridge to the chest", [Vector2(960, 112), Vector2(908, 140), Vector2(908, 226), Vector2(1080, 240), Vector2(1260, 272), Vector2(1352, 276), Vector2(1476, 345), Vector2(1520, 400), Vector2(1494, 450), Vector2(1420, 530), Vector2(1510, 580), Vector2(1510, 690), Vector2(1470, 736), Vector2(1360, 772), Vector2(1160, 826), Vector2(1050, 872), Vector2(1036, 902), Vector2(1000, 903)]]]:
		var all := true
		for q: Vector2 in road[1]:
			var ok := await steer(p, q * S, 14.0, 400)
			if not ok:
				print("        stopped at ", p.position / S, " on the way to ", q)
			all = all and ok
		check("camp, can be walked: %s" % road[0], all)
	Input.action_release("sprint")
	await tap("interact")
	check("camp: the chest holds the Mossblade", "sword_earth" in Game.read_save().weapons and p.weapon_data().id == "sword_earth")
	await wait(0.4)
	await shot("101_camp_chest")
	# the boatman
	var man: Npc = lv.get_node("World/Boatman")
	check("camp: the gate says it is locked", lv.why_shut().contains("locked"))
	p.position = man.position + Vector2(-26, 8)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("102_boatman")
	for i in lv.quest.data.ask.size() + 1:
		await tap("interact")
	check("the boatman asks for the key, the arrow points to it", lv.quest.step == Quest.Step.BUSY and lv.quest.target() == lv.get_node("World/KeyPost").global_position)
	check("the camp has its own words, nothing to count", lv.quest.note() == lv.quest.data.goal)
	for e: Enemy in ogres:
		e.collision_layer = layers[e]
	await _sneak_rules(lv)
	# as it is meant: to the key and out again without a single ogre noticing. A bot that waits in the grass and walks when nobody looks
	Game.progress.room = {}
	lv._fresh = true
	lv.retry()
	await wait(0.6)
	await wait_scene("Level5")
	lv = scene()
	p = lv.player
	st = lv.stealth
	lv.quest.step = Quest.Step.BUSY
	var took := Time.get_ticks_msec()
	var there := await _sneak(lv, [Vector2(98, 800), Vector2(166, 768), Vector2(156, 641), Vector2(276, 645), Vector2(340, 652), Vector2(440, 664), Vector2(510, 640), Vector2(556, 576), Vector2(620, 536), Vector2(716, 540), Vector2(742, 568), Vector2(860, 566), Vector2(944, 502)])
	print("        sneaking to the key: %.0f s, seen %d times, waited %.0f s" % [(Time.get_ticks_msec() - took) / 1000.0, st.times_seen, _waited])
	check("the key can be reached without being seen", there and st.times_seen == 0)
	await shot("106_key")
	await tap("interact")
	var post: KeyPost = lv.get_node("World/KeyPost")
	check("with the key in your hand the gate opens, nobody has to be visited again", post.is_taken and lv.quest.step == Quest.Step.DONE and lv.get_node("World/Gate").is_open and lv.goal._text == lv.quest.data.done)
	check("the arrow leads to the horn gate", lv.quest.target() == lv.exit_door())
	# falling down: the key stays yours, and so do ogres on their knees
	(lv.get_node("World/Doorman") as Ogre).take_hit(999.0)
	lv.retry()
	await wait(0.6)
	await wait_scene("Level5")
	lv = scene()
	p = lv.player
	check("after falling down you still have the key and the gate is open", lv.quest.step == Quest.Step.DONE and lv.get_node("World/KeyPost").is_taken and lv.get_node("World/Gate").is_open and lv.get_node("World/Doorman").state == Enemy.State.DOWN and p.position.distance_to(Vector2(64, 884) * S) < 12.0)
	await _hall(lv)
	lv = scene()
	p = lv.player
	took = Time.get_ticks_msec()
	_waited = 0.0
	lv.stealth.times_seen = 0
	for e: Ogre in get_tree().get_nodes_in_group("enemies"):
		e.aware = false
		e.alert = 0.0
	p.position = Vector2(760, 568) * S      # in the grass between the hall and the lower yard
	p.camera.reset_smoothing()
	there = await _sneak(lv, [Vector2(860, 566), Vector2(1000, 566), Vector2(1064, 570), Vector2(1096, 640), Vector2(1190, 640), Vector2(1240, 610), Vector2(1300, 606), Vector2(1356, 534), Vector2(1404, 494), Vector2(1430, 442), Vector2(1480, 420), Vector2(1494, 372), Vector2(1430, 312), Vector2(1490, 306), Vector2(1550, 300), Vector2(1592, 256), Vector2(1592, 200), Vector2(1592, 120)])
	print("        sneaking to the gate: %.0f s, seen %d times, waited %.0f s" % [(Time.get_ticks_msec() - took) / 1000.0, lv.stealth.times_seen, _waited])
	check("the gate can be reached without being seen", there and lv.stealth.times_seen == 0)
	await shot("107_horn_gate")
	await hold("move_up", 0.9)
	await wait(2.0)
	check("behind the horn gate level 2 is complete", lv.finished and Game.is_done("level_5"))
	var end: Node = lv.get_node("Menus").get_child(-1)
	check("after level 2 you can go on to level 3 or save", end is LevelComplete and end._buttons.size() == 2 and end._buttons[0].text == "Next level" and end._buttons[1].text == "Save game")
	await shot("108_room_complete")
	await tap("ui_accept")


## Into the hall of the chief, the golden key, the boat back to the cave, the golden door, the secret place and back again.
func _hall(lv: Level) -> void:
	const S := 1.9
	var p := lv.player
	for e: Ogre in get_tree().get_nodes_in_group("enemies"):
		e.passive = true
	var boat: Travel = lv.get_node("World/Boat")
	p.position = boat.position + Vector2(-20, 0)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("110_boat")
	await tap("interact")
	check("the boat stays where it is as long as you have no reason to go back", scene() == lv and lv.dialogue.visible and lv.dialogue.get_node("Text/Line").text.contains("no reason"))
	await tap("interact")
	var door: Node2D = lv.get_node("World/HallDoor")
	p.position = door.position + Vector2(0, 26)
	p.camera.reset_smoothing()
	await wait(0.3)
	await hold("move_up", 0.5)
	await wait(1.3)
	check("the big stone house can be entered", lv.inside != null and p.global_position.x > 11000.0)
	await wait(0.4)
	await shot("111_hall")
	# running wakes the chief
	Input.action_press("sprint")
	for i in 5:
		await hold("move_right", 0.12)
		await hold("move_left", 0.12)
	Input.action_release("sprint")
	await wait(2.6)
	check("who runs in there wakes the chief and stands outside again", lv.inside == null)
	await wait(1.6)
	p.position = door.position + Vector2(0, 26)
	await wait(0.2)
	await hold("move_up", 0.5)
	await wait(1.5)
	var area := reachable(lv, p.global_position)
	var room := lv.inside
	var all := true
	for n: String in ["GoldKey", "Chair", "Meal", "Tools"]:
		all = all and can_reach(area, room.get_node(n).global_position, 30.0)
	check("everything in the hall can be reached", all)
	p.global_position = room.get_node("GoldKey").global_position + Vector2(-8, 14)
	await wait(0.4)
	await shot("112_golden_key")
	await tap("interact")
	check("the golden key hangs behind the chair and is yours for good", "gold_key" in Game.progress.things and "gold_key" in Game.read_save().things and lv.dialogue.visible)
	await shot("113_golden_key_found")
	await tap("interact")
	p.global_position = room.global_position + room.exit_point
	await hold("move_down", 0.5)
	await wait(1.5)
	check("out of the hall again", lv.inside == null)
	p.position = boat.position + Vector2(-20, 0)
	p.camera.reset_smoothing()
	await wait(1.2)
	await shot("114_boat_calls")
	await tap("interact")
	await wait_scene("Level4")
	var cave: Level = scene()
	p = cave.player
	check("with the key the boat goes back to the gold cave, right in front of the golden door", cave.name == "Level4" and p.position.distance_to(cave.get_node("World/GoldSpot").position) < 12.0 and cave.quest.step == Quest.Step.DONE and get_tree().get_nodes_in_group("enemies").all(func(e: Enemy) -> bool: return e.state == Enemy.State.DOWN))
	await shot("115_golden_door")
	p.position = cave.get_node("World/SecretDoor").position + Vector2(0, 20)
	await wait(0.2)
	await tap("interact")
	await wait_scene("Secret1")
	check("the golden door opens", scene().name == "Secret1")
	await _secret()
	await wait_scene("Level5")
	lv = scene()
	p = lv.player
	check("the secret place leads back to the camp, everything there is as you left it", lv.name == "Level5" and lv.quest.step == Quest.Step.DONE and lv.get_node("World/Doorman").state == Enemy.State.DOWN and p.position.distance_to(lv.get_node("World/BoatSpot").position) < 12.0)


## The secret place: the lily grave and the Sleeping Knight.
func _secret() -> void:
	const S := 1.9
	var lv: Level = scene()
	var p := lv.player
	var boss: LilyKnight = lv.get_node("World/LilyKnight")
	check("secret: the name of the place is shown", lv.hud.get_node("Message").text == "The Lily Grave" and lv.goal._text == "Follow the flames.")
	await wait(0.4)
	await shot("120_secret_start")
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		e.passive = true
	var area := reachable(lv, p.position)
	print("        reachable spots: ", area.size())
	for n: String in ["Chest", "LilyFont", "PotionTree", "PotionTop", "PotionRoad", "Gate", "BossStart", "TreeText", "SignText"]:
		check("secret, can be reached on foot: %s" % n, can_reach(area, lv.get_node("World/" + n).position, 36.0))
	check("secret: the arena can only be entered over the great stairs", can_reach(area, Vector2(1310, 300) * S) and not can_reach(area, Vector2(972, 180) * S, 14.0))
	var out := 0
	for c: Vector2i in area:
		var at := Vector2(c) * 8.0
		if at.x < 0 or at.y < 0 or at.x > lv.level_size.x or at.y > lv.level_size.y:
			out += 1
	check("secret: nothing outside the level can be reached", out == 0)
	check("secret: the knight is not there yet, only his statue", not boss.visual.visible)
	p._invulnerable = 9999.0
	var layers := {}
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		layers[e] = e.collision_layer
		e.collision_layer = 0
	Input.action_press("sprint")
	for road: Array in [
		["to the dead tree", [Vector2(180, 832), Vector2(262, 800), Vector2(400, 700), Vector2(436, 650), Vector2(436, 530), Vector2(430, 480)]],
		["over the stone bridge to the chest", [Vector2(436, 530), Vector2(436, 650), Vector2(400, 706), Vector2(300, 790), Vector2(460, 772), Vector2(600, 720), Vector2(800, 718), Vector2(1130, 706), Vector2(1250, 780), Vector2(1476, 790), Vector2(1478, 752)]],
		["to the upper stairs and to the foot of the arena", [Vector2(1476, 792), Vector2(1250, 780), Vector2(1130, 706), Vector2(922, 700), Vector2(922, 520), Vector2(910, 440), Vector2(866, 330), Vector2(866, 170), Vector2(866, 330), Vector2(910, 440), Vector2(930, 498), Vector2(1120, 492), Vector2(1290, 450), Vector2(1310, 420)]]]:
		var all := true
		for q: Vector2 in road[1]:
			var ok := await steer(p, q * S, 14.0, 400)
			if not ok:
				print("        stopped at ", p.position / S, " on the way to ", q)
			all = all and ok
			if q == Vector2(1478, 752):
				await tap("interact")
				check("secret: the chest holds the Cloak of the Lilies", "lily" in Game.read_save().outfits and p.outfit == "lily")
				await wait(0.3)
				await shot("121_secret_chest")
		check("secret, can be walked: %s" % road[0], all)
	Input.action_release("sprint")
	for e: Enemy in layers:
		e.collision_layer = layers[e]
	check("secret: up the stairs into the arena", await steer(p, Vector2(1310, 300) * S) or lv.fight.part != BossFight.Part.OPEN)
	await wait(0.5)
	check("secret: the scene starts, the bars shut", lv.fight.part == BossFight.Part.SCENE and lv.get_node("World/ArenaGrille").is_shut)
	await wait(0.9)
	await shot("122_knight_appears")
	await wait(1.0)
	check("secret: the knight stepped out of his statue and speaks", boss.visual.visible and lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Name").text == "The Sleeping Knight")
	await tap("interact")
	await tap("interact")
	check("secret: he tells the prophecy", lv.get_node("Hud/Dialogue/Text/Line").text.contains("Every thousand years"))
	await shot("123_prophecy")
	for i in 3:
		await tap("interact")
	await wait(1.2)
	await shot("124_knight_title")
	await wait(1.6)
	check("secret: the fight begins", lv.fight.part == BossFight.Part.FIGHT and p.controls_enabled and lv.hud.boss == boss and not boss.passive)
	var ended := true
	for m: Array in [["cut", 62.0, 0.66], ["step", 170.0, 1.5], ["lilies", 110.0, 1.35], ["fan", 120.0, 1.2]]:
		var hurt := 0
		for t in 4:
			boss._finish()
			boss._cool = {"cut": 99.0, "step": 99.0, "lilies": 99.0, "fan": 99.0, "breath": 99.0}
			boss.position = Vector2(1342, 268) * S
			p.position = boss.position + Vector2([-1, 1, 0, 0][t] * m[1], [0, 0, 1, -1][t] * minf(m[1], 70.0))
			p.velocity = Vector2.ZERO
			p.health = 100.0
			p._invulnerable = 0.0
			p.camera.reset_smoothing()
			await wait(0.1)
			boss.start(m[0], 99.0)
			await wait(m[2])
			await shot("125_knight_%s_%d" % [m[0], t])
			for i in 80:
				if boss.act == "":
					break
				await wait(0.05)
			ended = ended and boss.act == ""
			boss._cool = {"cut": 99.0, "step": 99.0, "lilies": 99.0, "fan": 99.0, "breath": 99.0}
			await wait(1.1)
			hurt += int(p.health < 100.0)
		check("knight move %s ends by itself and hurts who stands still (%d of 4)" % [m[0], hurt], ended and hurt >= 3)
	p._invulnerable = 0.0
	p.take_hit(999.0)
	await wait(1.2)
	await tap("reset_room")
	await wait(0.6)
	await wait_scene("Secret1")
	lv = scene()
	p = lv.player
	boss = lv.get_node("World/LilyKnight")
	check("secret: after falling you stand at the foot of the stairs", p.position.distance_to(lv.get_node("World/BossStart").position) < 8.0 and lv.fight.seen)
	await steer(p, Vector2(1310, 300) * S)
	await wait(2.6)
	check("secret: the second time he says one line", lv.dialogue.visible and lv._pages.is_empty())
	await tap("interact")
	await wait(2.8)
	var low := 100.0
	for attempt in 3:
		if p.state == Player.State.DOWN:
			p.rise()
			lv.down_panel.hide()
		if boss.state == Enemy.State.DOWN:
			break
		boss._cool = {}
		boss.health = boss.max_health
		boss.enraged = false
		boss._anim_speed = 1.0
		p.give_weapon("battle_axe")
		p.health = 100.0
		p.potions_health = 3
		p._invulnerable = 0.0
		p.position = Vector2(1310, 306) * S
		low = 100.0
		var start := Time.get_ticks_msec()
		for i in 4000:
			if boss.state == Enemy.State.DOWN or p.state == Player.State.DOWN:
				break
			var d := boss.position - p.position
			p.aim = d.normalized()
			p._face(d)
			if (boss.act == "cut" and boss.act_time < 0.9) or (boss.act == "lilies" and boss.act_time > 0.6) or (boss.act == "step" and boss.act_time < 1.3):
				var way := d.orthogonal().normalized() * 30.0 - d.normalized() * 30.0
				await steer(p, (p.position + way).clamp(boss.arena.position, boss.arena.end), 6.0, 8)
			elif d.length() < 58.0:
				await tap("attack")
			else:
				await steer(p, p.position + d.limit_length(24.0), 6.0, 10)
			if p.health < 45.0 and p.potions_health > 0:
				await tap("potion_health")
			low = minf(low, p.health)
		print("        knight fight: %.0f s, lowest health %d, potions left %d, boss health %d" % [(Time.get_ticks_msec() - start) / 1000.0, int(low), p.potions_health, int(boss.health)])
	check("the knight can be beaten with the battle axe and three potions, in three tries", boss.state == Enemy.State.DOWN and p.state != Player.State.DOWN)
	if boss.state != Enemy.State.DOWN:
		if p.state == Player.State.DOWN:
			p.rise()
			lv.down_panel.hide()
		boss.take_hit(9999.0)
	await wait(3.4)
	check("on his knees he speaks again", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Name").text == "The Sleeping Knight")
	await tap("interact")
	await shot("126_knight_beaten")
	for i in 3:
		await tap("interact")
	await wait(0.9)
	var drops := lv.get_node("World").get_children().filter(func(n: Node) -> bool: return n is WeaponDrop)
	check("he leaves the scythe", drops.size() == 1 and drops[0].weapon_id == "scythe")
	p.position = drops[0].position + Vector2(10, 26)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("127_scythe")
	await tap("interact")
	check("the scythe is yours and saved", p.weapon_data().id == "scythe" and "scythe" in Game.read_save().weapons)
	p.position = lv.get_node("World/Gate").position + Vector2(0, 14)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("128_way_back")
	await tap("interact")


## Level 2, first room: the wooden fortress and the gold cave.
func _cave() -> void:
	const S := 1.9
	var lv: Level = scene()
	var p := lv.player
	var ogres: Array = get_tree().get_nodes_in_group("enemies")
	check("cave: the name of the place and the first task are shown", lv.hud.get_node("Message").text == "The Gold Cave" and lv.goal._text == "Talk to the woman by the road.")
	await wait(0.4)
	await shot("130_cave_start")
	for e: Enemy in ogres:
		e.passive = true
	await get_tree().physics_frame
	var out_area := reachable(lv, p.position)
	var in_area := reachable(lv, lv.get_node("World/InsideSpot").position)
	print("        reachable spots: ", out_area.size(), " outside, ", in_area.size(), " in the cave")
	for n: String in ["Weaver", "CaveKey", "Chest", "LilyFont", "PotionPond", "PotionFort", "OutsideSpot", "FortGate"]:
		check("cave, can be reached on foot: %s" % n, can_reach(out_area, lv.get_node("World/" + n).position, 34.0))
	for n: String in ["Miner1", "Miner2", "Miner3", "SecretDoor", "PotionCave", "PotionLedge", "WayOut", "GoldSpot"]:
		check("inside the cave, can be reached: %s" % n, can_reach(in_area, lv.get_node("World/" + n).position, 34.0))
	check("cave: inside and outside are two places, the barrier shuts the road", not can_reach(out_area, lv.get_node("World/InsideSpot").position, 30.0) and not can_reach(out_area, Vector2(1656, 462) * S, 10.0))
	var off := 0
	for area: Dictionary in [out_area, in_area]:
		for c: Vector2i in area:
			var at := Vector2(c) * 8.0
			if at.x < 0 or at.y < 0 or at.x > lv.level_size.x or at.y > lv.level_size.y:
				off += 1
	check("cave: nothing outside the level can be reached", off == 0)
	var lost := ogres.filter(func(e: Enemy) -> bool: return not can_reach(out_area, e.position, 14.0) and not can_reach(in_area, e.position, 14.0))
	check("cave: all %d ogres stand on open ground %s" % [ogres.size(), lost.map(func(e: Enemy) -> String: return e.name)], lost.is_empty() and ogres.size() == 17)
	var tufts := get_tree().get_nodes_in_group("high_grass")
	var bad := tufts.filter(func(g: Node2D) -> bool: return not can_reach(out_area, g.position, 12.0))
	print("        grass that cannot be reached: ", bad.map(func(g: Node2D) -> Vector2: return (g.position / S).round()))
	check("cave: you can stand in the high grass", bad.size() < tufts.size() * 0.15 and tufts.size() > 60)
	# the weaver
	var she: Npc = lv.get_node("World/Weaver")
	p.position = she.position + Vector2(-26, 8)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("131_weaver")
	for i in lv.quest.data.ask.size() + 1:
		await tap("interact")
	var post: KeyPost = lv.get_node("World/CaveKey")
	check("the weaver asks for the miners, the arrow points to the key", lv.quest.step == Quest.Step.BUSY and lv.quest._things.size() == 3 and lv.quest.target() == post.global_position)
	# roads
	var layers := {}
	for e: Enemy in ogres:
		layers[e] = e.collision_layer
		e.collision_layer = 0
	p._invulnerable = 9999.0
	Input.action_press("sprint")
	for road: Array in [
		["the small road around the back into the fortress", [Vector2(60, 880), Vector2(46, 790), Vector2(52, 690), Vector2(52, 540), Vector2(62, 430), Vector2(100, 330), Vector2(150, 300), Vector2(236, 316), Vector2(300, 340), Vector2(384, 420)]],
		["back, over both bridges and up to the cave", [Vector2(300, 340), Vector2(236, 316), Vector2(150, 300), Vector2(100, 330), Vector2(62, 430), Vector2(52, 540), Vector2(52, 690), Vector2(46, 790), Vector2(70, 876), Vector2(220, 802), Vector2(384, 774), Vector2(384, 600), Vector2(384, 774), Vector2(600, 772), Vector2(800, 770), Vector2(880, 724), Vector2(752, 650), Vector2(752, 530), Vector2(860, 548), Vector2(1040, 540)]],
		["the long road to the barrier", [Vector2(860, 548), Vector2(752, 540), Vector2(752, 650), Vector2(890, 710), Vector2(1050, 716), Vector2(1120, 768), Vector2(1240, 800), Vector2(1400, 786), Vector2(1500, 736), Vector2(1572, 680), Vector2(1580, 560), Vector2(1564, 500), Vector2(1606, 458)]]]:
		var all := true
		for q: Vector2 in road[1]:
			var ok := await steer(p, q * S, 14.0, 400)
			if not ok:
				print("        stopped at ", p.position / S, " on the way to ", q)
			all = all and ok
		check("cave, can be walked: %s" % road[0], all)
	Input.action_release("sprint")
	check("the barrier says who can open it", lv.why_shut().contains("miners"))
	p.position = lv.get_node("World/Chest").position + Vector2(0, -24)
	p.camera.reset_smoothing()
	await wait(0.3)
	await tap("interact")
	check("cave: the chest on the training ground holds the Spiked Mace", "mace" in Game.read_save().weapons and p.weapon_data().id == "mace")
	await shot("139_mace")
	p.give_weapon("sword_basic")
	# the front gate, only from the inside
	var gate: Node2D = lv.get_node("World/FortGate")
	p.position = gate.position + Vector2(0, 22)
	p.camera.reset_smoothing()
	await wait(0.3)
	await shot("132_fort_gate")
	await tap("interact")
	check("the front gate is barred from the inside", not gate.is_open)
	p.position = gate.position + Vector2(0, -30)
	await wait(0.2)
	await tap("interact")
	check("from the yard you lift the bar", gate.is_open)
	await wait(0.3)
	check("and walk out through it", await steer(p, gate.position + Vector2(0, 30), 10.0))
	await shot("133_gate_open")
	p.position = lv.get_node("World/CaveBars").position + Vector2(0, 24)
	p.camera.reset_smoothing()
	await wait(0.3)
	await hold("move_up", 0.4)
	check("without the key the cave stays shut", p.position.y > 900.0)
	for e: Enemy in ogres:
		e.collision_layer = layers[e]
		e.passive = false
	# to the key without being seen, from the start
	Game.progress.room = {}
	lv._fresh = true
	lv.retry()
	await wait(0.6)
	await wait_scene("Level4")
	lv = scene()
	p = lv.player
	lv.quest.step = Quest.Step.BUSY
	_waited = 0.0
	var took := Time.get_ticks_msec()
	var there := await _sneak(lv, [Vector2(60, 860), Vector2(46, 790), Vector2(50, 690), Vector2(100, 640), Vector2(52, 600), Vector2(52, 540), Vector2(92, 467)])
	check("the guard on the small road is brought down from behind, out of the grass", await _from_behind(lv, lv.get_node("World/WestGuard")) and lv.stealth.times_seen == 0)
	there = there and await _sneak(lv, [Vector2(84, 440), Vector2(80, 380), Vector2(110, 322), Vector2(164, 254), Vector2(236, 312), Vector2(320, 320), Vector2(440, 322), Vector2(510, 366)])
	print("        sneaking to the key of the cave: %.0f s, seen %d times, waited %.0f s" % [(Time.get_ticks_msec() - took) / 1000.0, lv.stealth.times_seen, _waited])
	check("the key of the cave can be reached without being seen", there and lv.stealth.times_seen == 0)
	await shot("134_cave_key")
	await tap("interact")
	var bars: Grille = lv.get_node("World/CaveBars")
	check("the key opens the cave, the goal changes", lv.quest.has_key() and not bars.is_shut and lv.quest.note().contains("Free the three miners"))
	lv.retry()
	await wait(0.6)
	await wait_scene("Level4")
	lv = scene()
	p = lv.player
	bars = lv.get_node("World/CaveBars")
	check("after falling the cave is still open", lv.quest.has_key() and not bars.is_shut and lv.quest.step == Quest.Step.BUSY)
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		e.passive = true
	p.position = lv.get_node("World/OutsideSpot").position
	p.camera.reset_smoothing()
	await wait(0.3)
	await hold("move_up", 0.6)
	await wait(1.4)
	check("walking into the cave brings you inside", p.position.distance_to(lv.get_node("World/InsideSpot").position) < 40.0)
	await shot("135_inside")
	p._invulnerable = 9999.0
	layers.clear()
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		layers[e] = e.collision_layer
		e.collision_layer = 0
	Input.action_press("sprint")
	var inner := true
	for q: Vector2 in [Vector2(866, 250), Vector2(866, 330), Vector2(900, 384), Vector2(1100, 420), Vector2(1330, 380), Vector2(1330, 280), Vector2(1246, 240), Vector2(1246, 140), Vector2(1246, 240), Vector2(1200, 250), Vector2(1110, 238), Vector2(990, 246), Vector2(1110, 238), Vector2(1240, 246), Vector2(1330, 280), Vector2(1500, 262)]:
		var ok := await steer(p, q * S, 14.0, 400)
		if not ok:
			print("        stopped at ", p.position / S, " on the way to ", q)
		inner = inner and ok
	Input.action_release("sprint")
	check("cave: all three stairs and the bridge inside can be walked", inner)
	for e: Enemy in layers:
		e.collision_layer = layers[e]
	await wait(0.3)
	await shot("136_golden_door")
	p.position = lv.get_node("World/SecretDoor").position + Vector2(0, 20)
	await wait(0.2)
	await tap("interact")
	check("the golden door is locked, and something breathes behind it", scene() == lv and lv.get_node("Hud/Dialogue/Text/Line").text.contains("breathing"))
	await tap("interact")
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e.name.begins_with("Cave"):
			e.take_hit(900.0)
	for n: String in ["Miner1", "Miner2", "Miner3"]:
		var who: Prisoner = lv.get_node("World/" + n)
		p.position = who.position + Vector2(0, 26)
		p.camera.reset_smoothing()
		await wait(0.3)
		if n == "Miner3":
			await shot("137_miner")
		await tap("interact")
		check("%s is free" % n, not who.tied)
		await tap("interact")
	check("with the last miner the barrier goes, nobody has to be visited again", lv.quest.step == Quest.Step.DONE and lv.get_node("World/Gate").is_open and lv.quest.target() == lv.exit_door())
	p.position = lv.get_node("World/WayOut").position + Vector2(0, 14)
	await wait(0.2)
	await hold("move_up", 0.5)
	await wait(1.4)
	check("and out of the cave again", p.position.distance_to(lv.get_node("World/OutsideSpot").position) < 40.0)
	p.position = Vector2(1600, 456) * S
	p.camera.reset_smoothing()
	await wait(0.3)
	await shot("138_barrier_open")
	await hold("move_right", 1.4)
	await wait(0.6)
	check("the road in the east ends the first room", lv.finished and Game.is_done("level_4"))


## One rule of sneaking after the other.
func _sneak_rules(lv: Level) -> void:
	var p := lv.player
	var st := lv.stealth
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		e.passive = true
	var a: Ogre = lv.get_node("World/Yard1")
	var b: Ogre = lv.get_node("World/Yard2")
	var put := func(o: Ogre, at: Vector2, way: Vector2) -> void:
		o.passive = false
		o.position = at
		o._home = at
		o.look = way
		o._dir = way
		o.gaze = way
		o.aware = false
		o.alert = 0.0
		o._lost = 0.0
		o._time = 0.0
		o.act = ""
		o.called = 0.0
		o.state = Enemy.State.IDLE
	var spot := a.position
	p._invulnerable = 9999.0
	# behind him
	put.call(a, spot, Vector2.RIGHT)
	p.position = spot + Vector2(-60, 0)
	p.camera.reset_smoothing()
	await wait(1.6)
	await shot("103_behind")
	check("sneaking: an ogre does not notice who stands behind him", not a.aware and a.alert < 0.05)
	# running behind him
	Input.action_press("sprint")
	for i in 4:
		await hold("move_left", 0.16)
		await hold("move_right", 0.16)
	Input.action_release("sprint")
	check("sneaking: he hears you run, turns around and is not sure yet (%.2f)" % a.alert, a.alert > 0.3)
	# in front of him, and his friend hears the shout
	put.call(a, spot, Vector2.RIGHT)
	put.call(b, spot + Vector2(150, 30), Vector2.RIGHT)
	p.position = spot + Vector2(100, 0)
	var t := 0.0
	var before := st.times_seen
	while not a.aware and t < 3.0:
		await wait(0.05)
		t += 0.05
	check("sneaking: in front of him he sees you, but not in the same moment (%.2f s)" % t, a.aware and t > 0.2 and t < 1.5)
	await shot("104_seen")
	await wait(0.8)
	check("sneaking: his shout brings the other one, a line says what to do", b.aware and st.times_seen == before + 1 and lv.hud.get_node("Message").text.contains("seen you"))
	# out of sight
	p.position = Vector2(276, 645) * 1.9
	p.velocity = Vector2.ZERO
	await wait(1.4)
	check("sneaking: out of sight he goes to the place where he saw you last", a.aware and not a._can_see(p))
	await wait(4.4)
	check("sneaking: after a while he gives up", not a.aware and a.state == Enemy.State.IDLE)
	b.passive = true
	# high grass
	var tuft := Vector2(276, 645) * 1.9
	var scout: Ogre = lv.get_node("World/RoadScout")
	var home := scout.position
	put.call(scout, tuft + Vector2(-70, -4), Vector2.RIGHT)
	scout.patrol = PackedVector2Array()
	p.position = tuft
	p.camera.reset_smoothing()
	await wait(1.5)
	await shot("105_grass")
	check("sneaking: in the high grass he looks straight at you and sees nothing", st.covered and not scout.aware and scout.alert < 0.05)
	Input.action_press("sprint")
	await hold("move_right", 0.12)
	await hold("move_left", 0.12)
	Input.action_release("sprint")
	check("sneaking: running gives you away there too", scout.alert > 0.05)
	scout.passive = true
	scout.position = home
	# a fence between them
	var guard: Ogre = lv.get_node("World/Yard1")
	put.call(guard, Vector2(700, 214) * 1.9, Vector2.DOWN)
	guard.arena = Rect2(0, 0, 4000, 4000)
	p.position = Vector2(700, 262) * 1.9
	await wait(1.2)
	check("sneaking: he does not look through a fence", not guard.aware and guard.alert < 0.05)
	# a blow he did not see coming
	for id: String in ["sword_basic", "hand_axe_b"]:
		if Game.weapons.any(func(w: Dictionary) -> bool: return w.id == id):
			p.give_weapon(id)
		put.call(a, spot, Vector2.RIGHT)
		a.health = a.max_health
		p.position = spot + Vector2(-34, 0)
		p.aim = Vector2.RIGHT
		p._face(Vector2.RIGHT)
		await wait(0.2)
		if id == "sword_basic":
			await tap("attack")
			await wait(0.5)
			check("sneaking: one blow from behind and a Raider kneels, nobody shouts", a.state == Enemy.State.DOWN and not b.aware)
	check("sneaking: the brute feels it four times as hard, but stays up", await _brute_blow(lv, put))
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		e.passive = true


func _brute_blow(lv: Level, put: Callable) -> bool:
	var big: Ogre = lv.get_node("World/FireBrute")
	put.call(big, big.position, Vector2.RIGHT)
	big.take_hit(14.0)
	await wait(0.2)
	return is_equal_approx(big.health, big.max_health - 56.0) and big.aware


## Waits until he turns his back, walks up to him and strikes once.
func _from_behind(lv: Level, o: Ogre) -> bool:
	var p := lv.player
	var hide_at := p.position
	lv.stealth.spotted.connect(func(who: Ogre) -> void: print("        ", who.name, " noticed at ", (who.position / 1.9).round(), " gaze ", who.gaze.snappedf(0.1), " me ", (p.position / 1.9).round(), " loud ", lv.stealth.loud))
	for i in 1600:
		var to := o.position - p.position
		if o.state == Enemy.State.DOWN:
			break
		var way := Vector2.ZERO
		if absf(rad_to_deg(o.gaze.angle_to(-to))) > 105.0 and to.length() < 112.0 and (o.velocity.length() > 10.0 or to.length() < 60.0):
			way = to
			if to.length() < 40.0:
				for a: String in ["move_left", "move_right", "move_up", "move_down"]:
					Input.action_release(a)
				p.aim = to.normalized()
				p._face(p.aim)
				await tap("attack")
				await wait(0.5)
				continue
		elif p.position.distance_to(hide_at) > 8.0:
			way = hide_at - p.position
		for a: Array in [["move_left", way.x < -4], ["move_right", way.x > 4], ["move_up", way.y < -4], ["move_down", way.y > 4]]:
			if a[1]:
				Input.action_press(a[0])
			else:
				Input.action_release(a[0])
		await wait(0.03)
	for a: String in ["move_left", "move_right", "move_up", "move_down"]:
		Input.action_release(a)
	if o.state != Enemy.State.DOWN:
		print("        still up: ", (o.position / 1.9).round(), " gaze ", o.gaze, " aware ", o.aware, " me ", (p.position / 1.9).round(), " weapon ", p.weapon_data().id, " passive ", o.passive)
	return o.state == Enemy.State.DOWN


var _waited := 0.0


## Is this spot in the view of an ogre right now? With some room to spare.
func _watched(lv: Level, at: Vector2) -> bool:
	if get_tree().get_nodes_in_group("high_grass").any(func(g: Node2D) -> bool: return g.covers(at)):
		return false
	for e: Node in get_tree().get_nodes_in_group("enemies"):
		var o := e as Ogre
		if o.state == Enemy.State.DOWN or not o.arena.grow(12.0).has_point(at):
			continue
		var to := at - o.global_position
		if to.length() < 40.0:
			return true
		if to.length() < o.sight + 24.0 and absf(rad_to_deg(o.gaze.angle_to(to))) < Stealth.HALF_VIEW + 14.0 and lv.stealth.clear_line(o.global_position, at):
			return true
	return false


## Walks from point to point. Waits as long as somebody watches the next steps, steps back when an ogre becomes suspicious.
func _sneak(lv: Level, points: Array) -> bool:
	var p := lv.player
	var last := p.position
	var i := 0
	var time := 0.0
	var retreats := 0
	while i < points.size() and time < 130.0:
		var goal: Vector2 = points[i] * 1.9
		var d := goal - p.position
		if d.length() < 9.0:
			if i == 0 or get_tree().get_nodes_in_group("high_grass").any(func(g: Node2D) -> bool: return g.covers(goal)):
				last = goal
			i += 1
			continue
		var ahead := false
		var starting := p.position.distance_to(last) < 14.0      # from a safe place: look over the whole way first
		for k in ([16.0, 40.0, 70.0, 110.0, 150.0, 190.0, 230.0, 270.0] if starting else [16.0, 40.0, 70.0]):
			ahead = ahead or _watched(lv, p.position + d.limit_length(k))
		var suspicious := get_tree().get_nodes_in_group("enemies").any(func(e: Node) -> bool: return e.state != Enemy.State.DOWN and e.alert > 0.12 and e.global_position.distance_to(p.position) < 240.0)
		var way := d
		if ahead or suspicious:
			_waited += 0.03
			way = Vector2.ZERO
			if _watched(lv, p.position) or suspicious:
				way = last - p.position      # back to where it was safe
				retreats += 1
				if way.length() < 8.0:
					way = Vector2.ZERO
		for a: Array in [["move_left", way.x < -4], ["move_right", way.x > 4], ["move_up", way.y < -4], ["move_down", way.y > 4]]:
			if a[1]:
				Input.action_press(a[0])
			else:
				Input.action_release(a[0])
		await wait(0.03)
		time += 0.03
		if lv.stealth.times_seen > 0:
			print("        seen at ", (p.position / 1.9).round(), " on the way to ", points[i])
			break
	for a: String in ["move_left", "move_right", "move_up", "move_down"]:
		Input.action_release(a)
	if i < points.size():
		print("        stopped at ", (p.position / 1.9).round(), " on the way to ", points[i])
	return i >= points.size()


func _ogre_moves(room: TestRoom, p: Player) -> void:
	var moves := {"ogre_raider": ["jab", "tackle", "throw"], "ogre_brute": ["sweep", "pound", "bull"], "ogre_palace": ["guard", "hook", "stomp"], "gorath": ["combo", "leap", "fissure", "roar"], "gorath_burning": ["burst", "flames", "heart"], "ogre_spear": ["thrust", "hurl"], "throne_keeper": ["reap", "jump", "whirl"], "warden": ["cut", "slam", "charge", "bloom"]}
	var all: Array = []
	for id: String in moves:
		for m: String in moves[id]:
			check("%s is a move of only one ogre" % m, m not in all)
			all.append(m)
			var e: Ogre = room.spawn(id)
			p.rise()
			p.position = TestRoom.SPAWN_POINT + Vector2(-{"bull": 170, "tackle": 100, "throw": 160, "leap": 180, "stomp": 130, "fissure": 130, "roar": 150, "charge": 170, "slam": 100, "bloom": 100, "thrust": 70, "hurl": 170, "jump": 170, "whirl": 70}.get(m, 48), 2)
			await wait(1.05)
			e.act = ""
			p.position = e.position + Vector2(-{"bull": 170, "tackle": 100, "throw": 160, "leap": 180, "stomp": 130, "fissure": 130, "roar": 150, "charge": 170, "slam": 100, "bloom": 100, "thrust": 70, "hurl": 170, "jump": 170, "whirl": 70}.get(m, 48), 2)
			p.health = 100.0
			p._invulnerable = 0.0
			await get_tree().physics_frame
			e._dir = Vector2.LEFT
			e._face(e._dir)
			e.start(m, 5.0)
			var ended := false
			for i in 140:
				await wait(0.05)
				p.velocity = Vector2.ZERO
				if e.act != m:
					ended = true
					if p.health < 100.0 or m != "guard":
						break
			check("%s: %s hits and ends (health %d)" % [id, m, int(p.health)], ended and p.health < 100.0)
	# full screen
	var was := Settings.fullscreen
	var e := InputEventKey.new()
	e.keycode = KEY_F11
	e.pressed = true
	Input.parse_input_event(e)
	await wait(0.3)
	check("F11 switches between full screen and window", Settings.fullscreen != was)
	Settings.set_option("fullscreen", was)
	check("1920x1080 and 1280x720 get whole pixels, odd screens are filled in full screen", Settings.whole_steps(Vector2i(1920, 1080), true) == Window.CONTENT_SCALE_STRETCH_INTEGER and Settings.whole_steps(Vector2i(1280, 720), false) == Window.CONTENT_SCALE_STRETCH_INTEGER and Settings.whole_steps(Vector2i(1366, 768), true) == Window.CONTENT_SCALE_STRETCH_FRACTIONAL)
	# after a jump the raider does not strike at once
	var r: Ogre = room.spawn("ogre_raider")
	p.rise()
	await wait(0.2)
	r.act = ""
	p.position = r.position + Vector2(-100, 2)
	r._dir = Vector2.LEFT
	r.start("tackle", 3.0)
	while r.act == "tackle":
		await get_tree().physics_frame
	var quiet := 0.0
	while r.act == "" and quiet < 3.0:
		p.position = r.position + Vector2(-34, 2)
		p.health = 100.0
		await get_tree().physics_frame
		quiet += 1.0 / 60.0
	check("after a jump the raider catches his breath first (%.1f s)" % quiet, quiet > 0.8 and quiet < 3.0)
	# no weapon hangs in the ground when standing or walking
	var low := []
	var behind := []
	print("        before the weapon check: state %d, ogres %d" % [p.state, get_tree().get_nodes_in_group("enemies").size()])
	for foe: Enemy in get_tree().get_nodes_in_group("enemies"):
		foe.passive = true
		foe.collision_layer = 0
	p.rise()
	p._invulnerable = 999.0
	for i in Game.weapons.size():
		p.set_weapon(i)
		for f: String in ["left", "right", "up", "down"]:
			p.facing = f
			p._blade_side = ""
			await get_tree().physics_frame
			await get_tree().physics_frame
			var tip := p.weapon.position + Vector2.UP.rotated(p.weapon.rotation) * float(Game.weapon_sprites[Game.weapons[i].id].grip[1])
			if tip.y > -20.0:
				low.append("%s %s" % [Game.weapons[i].id, f])
			if f in ["left", "right"] and not (p._fist.visible and p._fist.get_index() > p.weapon.get_index() and p.weapon.get_index() > p.visual.get_index()):
				behind.append("%s %s (state %d, %s)" % [Game.weapons[i].id, f, p.state, p.visual.animation])
	p._invulnerable = 0.0
	check("every weapon is held up in every direction %s" % [low], low.is_empty())
	check("from the side every weapon is in front of the body with the hand on the grip %s" % [behind], behind.is_empty())
	p.give_weapon("hand_axe_b")
	p.facing = "right"
	p._blade_side = ""
	var layers := []
	for k in 4:
		await get_tree().physics_frame
		layers.append(p.get_children().map(func(n: Node) -> String: return String(n.name)))
	check("from the side the second axe has its own hand", p._far_arm.visible and p.off_hand.position.distance_to(p.weapon.position) > 7.0)
	check("weapon and body do not change places every frame", layers.all(func(l: Array) -> bool: return l == layers[0]))
	p.set_weapon(0)
	# guard blocks from the front, heavy weapon breaks it
	var g: Ogre = room.spawn("ogre_palace")
	p.rise()
	p.position = g.position + Vector2(-46, 2)
	p.set_weapon(0)
	await get_tree().physics_frame
	g.start("guard", 5.0)
	await wait(0.3)
	var hp := g.health
	p._invulnerable = 5.0
	p.aim = Vector2.RIGHT
	p._face(Vector2.RIGHT)
	await tap("attack")
	await wait(0.3)
	check("Palace Ogre blocks a sword from the front", is_equal_approx(g.health, hp))
	g.start("guard", 5.0)
	await wait(0.3)
	p.give_weapon("mace")
	await tap("attack")
	await wait(0.45)
	check("a mace breaks the guard", g.health < hp)
	# stone sword
	p.give_weapon("sword_earth")
	p.mana = 100.0
	p.state = Player.State.MOVE
	hp = room.get_node("World/TrainingDummy").health
	p.position = Vector2(170, 560)
	p.aim = Vector2.RIGHT
	p._face(Vector2.RIGHT)
	await wait(0.1)
	await tap("ability")
	await wait(0.3)
	await shot("40_stone_sword")
	await wait(0.5)
	check("green stone sword raises rocks for mana", is_equal_approx(p.mana, 85.0) and room.get_node("World/TrainingDummy").health < hp)
	p.set_weapon(0)


# --- level 3 ---------------------------------------------------------------------------------------------------

## Everybody stands on open ground, everything that matters can be reached, nothing outside the level can.
func _ground(lv: Level, tag: String, goals: Dictionary, spots: Array, amount: int) -> Dictionary:
	var ogres: Array = get_tree().get_nodes_in_group("enemies")
	for e: Enemy in ogres:
		e.passive = true
	await get_tree().physics_frame
	var area := reachable(lv, lv.player.position)
	print("        reachable spots: ", area.size())
	for n: String in spots:
		goals[n] = lv.get_node("World/" + n).position
	for n: String in goals:
		check("%s, can be reached on foot: %s" % [tag, n], can_reach(area, goals[n], 34.0))
	var out := 0
	for c: Vector2i in area:
		var at := Vector2(c) * 8.0
		if at.x < 0 or at.y < 0 or at.x > lv.level_size.x or at.y > lv.level_size.y:
			out += 1
	check("%s: nothing outside the level can be reached" % tag, out == 0)
	var lost := ogres.filter(func(e: Enemy) -> bool: return not can_reach(area, e.position, 16.0)).map(func(e: Enemy) -> String: return e.name)
	check("%s: %d ogres, out of reach from here: %s" % [tag, ogres.size(), lost], ogres.size() == amount)
	return area


## Walks along roads with the real keys. Ogres let you through.
func _walk(lv: Level, tag: String, roads: Array, scale := 1.9) -> void:
	var layers := {}
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		layers[e] = e.collision_layer
		e.collision_layer = 0
	lv.player._invulnerable = 9999.0
	Input.action_press("sprint")
	for road: Array in roads:
		var all := true
		for q: Vector2 in road[1]:
			var ok := await steer(lv.player, q * scale, 14.0, 400)
			if not ok:
				print("        stopped at ", (lv.player.position / scale).round(), " on the way to ", q)
			all = all and ok
		check("%s, can be walked: %s" % [tag, road[0]], all)
	Input.action_release("sprint")
	for e: Enemy in layers:
		e.collision_layer = layers[e]


func _down_near(at: Vector2, reach: float) -> void:
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e.state != Enemy.State.DOWN and not e.is_boss() and e.position.distance_to(at) < reach:
			e.take_hit(999.0)
	await wait(0.2)


## Level 3, first place: five people were buried alive.
func _field() -> void:
	const S := 1.9
	var lv: Level = scene()
	var p := lv.player
	check("field: starts at the bottom left", p.position.distance_to(Vector2(56, 884) * S) < 10.0)
	check("field: the name of the place and the first task are shown", lv.hud.get_node("Message").text == "Field of the Great Sword" and lv.goal._text == "Talk to the soldier behind the bridge.")
	await wait(0.4)
	await shot("150_field_start")
	var graves := ["GraveWest", "GraveNorth", "GraveStones", "GraveCloth", "GraveSouth"]
	var area := await _ground(lv, "field", {"foot of the sword": Vector2(930, 480) * S, "the open grave": Vector2(1300, 560) * S, "foot of the gate": Vector2(1600, 130) * S}, ["Chest", "LilyFont", "PotionShrine", "PotionWest", "PotionStones", "PotionCave", "Sergeant", "Fallen1", "Fallen2", "Fallen3", "Fallen4", "Fallen5", "Fallen6", "SwordText", "ShrineText", "GraveText"] + graves, 15)
	check("field: the gate shuts off what lies behind it", not can_reach(area, Vector2(1600, 84) * S, 10.0))
	check("field: nobody walks through the sword or into the open grave", not can_reach(area, Vector2(896, 440) * S, 10.0) and not can_reach(area, Vector2(1420, 526) * S, 14.0))
	await _walk(lv, "field", [
		["over the stone bridge and the first stairs", [Vector2(250, 836), Vector2(400, 802), Vector2(560, 802), Vector2(654, 770), Vector2(664, 700), Vector2(664, 630)]],
		["to the grave in the west", [Vector2(560, 530), Vector2(440, 486), Vector2(360, 440), Vector2(280, 466)]],
		["up to the shrine", [Vector2(400, 440), Vector2(470, 370), Vector2(540, 330), Vector2(547, 230), Vector2(547, 195), Vector2(690, 196)]],
		["through the field to the old graves", [Vector2(547, 200), Vector2(547, 320), Vector2(640, 350), Vector2(760, 356), Vector2(1000, 350), Vector2(1240, 372), Vector2(1400, 320), Vector2(1424, 270), Vector2(1424, 196), Vector2(1300, 178), Vector2(1180, 194)]],
		["to the gate", [Vector2(1300, 178), Vector2(1424, 188), Vector2(1560, 150), Vector2(1600, 126)]],
		["to the open grave", [Vector2(1424, 188), Vector2(1424, 310), Vector2(1240, 372), Vector2(1150, 440), Vector2(1250, 500), Vector2(1300, 540)]],
		["down the southern stairs to the chest", [Vector2(1250, 500), Vector2(1150, 580), Vector2(1187, 630), Vector2(1187, 720), Vector2(1250, 790), Vector2(1400, 798), Vector2(1574, 789)]]])
	await tap("interact")
	check("field: the chest holds the Greatsword", "greatsword" in Game.read_save().weapons and p.weapon_data().id == "greatsword")
	await wait(0.3)
	await shot("151_field_chest")
	# the soldier
	var man: Npc = lv.get_node("World/Sergeant")
	check("field: the gate says why it is shut", lv.why_shut().contains("iron gate"))
	p.position = man.position + Vector2(26, 12)
	p.camera.reset_smoothing()
	await wait(0.4)
	await tap("interact")
	await shot("152_sergeant")
	for i in lv.quest.data.ask.size():
		await tap("interact")
	check("the soldier asks you to dig out the five", lv.quest.step == Quest.Step.BUSY and lv.quest._things.size() == 5)
	var other: Npc = lv.get_node("World/Fallen3")
	p.position = other.position + Vector2(20, 20)
	p.camera.reset_smoothing()
	await wait(0.3)
	await tap("interact")
	check("the fallen soldiers speak", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Name").text == "Soldier under a Blanket")
	await shot("153_fallen")
	await tap("interact")
	# digging
	var first: Grave = lv.get_node("World/GraveNorth")
	p.position = first.position + Vector2(0, 26)
	p.camera.reset_smoothing()
	await wait(0.4)
	await tap("interact")
	check("nobody can dig while an ogre stands next to it", first.tied and first._dug == 0 and lv.dialogue.visible)
	await tap("interact")
	var n := 0
	for g: String in graves:
		var grave: Grave = lv.get_node("World/" + g)
		await _down_near(grave.position, 300.0)
		p.position = grave.position + Vector2(0, 26)
		p.camera.reset_smoothing()
		await wait(0.4)
		var digs := 0
		while grave.tied and digs < 5:
			await tap("interact")
			digs += 1
			if digs == 2 and g == "GraveNorth":
				await shot("154_digging")
			await wait(0.15)
		n += 1
		await wait(0.8)
		check("%s: somebody climbs out after %d digs and speaks" % [g, digs], not grave.tied and digs == (1 if grave.cloth else 3) and lv.dialogue.visible and grave.visual.visible and lv.quest.count() == n)
		await shot("155_%s" % g)
		await tap("interact")
		if n == 2:
			lv.retry()
			await wait(0.6)
			await wait_scene("Level6")
			lv = scene()
			p = lv.player
			check("after falling down those two are still free and the weather is the same", lv.quest.count() == 2 and lv.weather.kind == "sun" and Game.read_save().room.weather == "sun")
	check("with all five free the old gate opens at once", lv.quest.step == Quest.Step.DONE and lv.get_node("World/Gate").is_open and lv.quest.target() == lv.exit_door())
	p.position = lv.get_node("World/Gate").position + Vector2(-10, 60)
	p.camera.reset_smoothing()
	await wait(0.5)
	await shot("156_field_gate")
	await hold("move_up", 1.0)


## Level 3, second place: the horned fortress, the cells, and Morr on the throne.
func _fort() -> void:
	const S := 1.9
	var lv: Level = scene()
	var p := lv.player
	check("fortress: starts on the left of the bridge", p.position.distance_to(Vector2(28, 896) * S) < 10.0 and lv.hud.get_node("Message").text == "The Horned Fortress")
	await wait(0.4)
	await shot("160_fort_start")
	var area := await _ground(lv, "fortress, outside", {"the hole in the rock": Vector2(1412, 652) * S}, ["Chest", "Captain", "FortGate", "PotionRoad"], 18)
	check("fortress: from outside nobody gets into the yard", not can_reach(area, Vector2(605, 700) * S))
	await _walk(lv, "fortress", [["over the bridge, past the gate, around the wall to the chest", [Vector2(118, 892), Vector2(240, 888), Vector2(605, 884), Vector2(1000, 890), Vector2(1330, 872), Vector2(1430, 830), Vector2(1480, 770), Vector2(1480, 700), Vector2(1560, 640), Vector2(1586, 634)]]])
	await tap("interact")
	check("fortress: the chest holds the War Hammer", "war_hammer" in Game.read_save().weapons)
	await wait(0.3)
	p.position = lv.get_node("World/Captain").position + Vector2(24, 12)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("161_captain")
	for i in lv.quest.data.ask.size() + 1:
		await tap("interact")
	check("the captain asks for the key, the arrow points to it", lv.quest.step == Quest.Step.BUSY and lv.quest.target() == lv.get_node("World/CellKey").global_position)
	var gate: Node2D = lv.get_node("World/FortGate")
	p.position = gate.position + Vector2(0, 26)
	await wait(0.2)
	await tap("interact")
	check("fortress: the front gate is barred from the inside", not gate.is_open and gate.prompt() == "Barred from the inside")
	# through the rock
	p._invulnerable = 9999.0
	p.position = Vector2(1412, 672) * S
	await steer(p, Vector2(1412, 652) * S)
	await hold("move_up", 0.6)
	await wait(1.4)
	check("fortress: the hole in the rock comes out in the yard", p.position.distance_to(lv.get_node("World/InsideSpot").position) < 30.0)
	await shot("162_yard")
	area = await _ground(lv, "fortress, inside", {"the forge": Vector2(1140, 484) * S, "foot of the great stairs": Vector2(1290, 440) * S}, ["LilyFont", "PotionYard", "PotionCells", "PotionGarden", "PotionForge", "CellKey", "Cell1", "Cell2", "Cell3", "Cell4", "FountainText", "EffigyText", "ForgeText", "HallText", "BossStart"], 18)
	var lost := get_tree().get_nodes_in_group("enemies").filter(func(e: Enemy) -> bool: return e.position.y < 760.0 * S and e.position.x < 1340.0 * S and not e.is_boss() and not can_reach(area, e.position, 16.0)).map(func(e: Enemy) -> String: return e.name)
	check("fortress: all guards inside stand on open ground %s" % [lost], lost.is_empty())
	check("fortress: the throne hall is shut off by the bars, there is no other way in", not can_reach(area, Vector2(1330, 240) * S, 20.0) and lv.get_node("World/StairGrille").is_shut)
	await _walk(lv, "fortress", [
		["through the yard to the front gate", [Vector2(1214, 616), Vector2(1190, 630), Vector2(1000, 632), Vector2(760, 664), Vector2(605, 700), Vector2(605, 806)]]])
	await tap("interact")
	check("fortress: from the inside the gate opens", gate.is_open and "fort_gate" in Game.read_save().room.found)
	await wait(0.4)
	await _walk(lv, "fortress", [
		["out through the front gate and back in", [Vector2(605, 860), Vector2(605, 700)]],
		["up the western stairs to the cells", [Vector2(480, 690), Vector2(376, 690), Vector2(366, 610), Vector2(345, 580), Vector2(345, 470), Vector2(345, 400), Vector2(622, 372)]],
		["up into the garden and to the feast hall", [Vector2(400, 380), Vector2(261, 372), Vector2(261, 250), Vector2(330, 226), Vector2(470, 246), Vector2(640, 212), Vector2(760, 224)]]])
	await tap("interact")
	check("fortress: the key of the cells is yours", lv.quest.has_key() and "fort_key" in Game.read_save().room.found)
	await shot("163_cell_key")
	await _walk(lv, "fortress", [
		["down the eastern stairs to the forge", [Vector2(867, 232), Vector2(867, 372), Vector2(900, 440), Vector2(1100, 490), Vector2(1290, 450)]],
		["down to the yard and up again", [Vector2(1069, 500), Vector2(1069, 620), Vector2(1069, 500), Vector2(960, 492), Vector2(900, 440), Vector2(800, 430)]]])
	var n := 0
	for i in 4:
		var cell: CellPrisoner = lv.get_node("World/Cell%d" % (i + 1))
		await _down_near(cell.position, 300.0)
		p.position = cell.position + Vector2(0, 26)
		p.camera.reset_smoothing()
		await wait(0.3)
		await tap("interact")
		n += 1
		await wait(0.2)
		check("cell %d opens, and he or she speaks" % (i + 1), not cell.tied and lv.dialogue.visible and lv.quest.count() == n)
		if i == 1:
			await shot("164_cell")
		await tap("interact")
	check("when the cells are empty the bars at the great stairs go down", lv.quest.step == Quest.Step.DONE and not lv.get_node("World/StairGrille").is_shut and lv.goal._text == lv.quest.data.done)
	await _morr(lv)


## The mini boss: he sits, he talks, he fights, he calls and nobody comes.
func _morr(lv: Level) -> void:
	const S := 1.9
	var p := lv.player
	var boss: ThroneKeeper = lv.get_node("World/Morr")
	p.position = Vector2(1290, 420) * S
	p.camera.reset_smoothing()
	check("Morr sits on the throne and nobody can hurt him by surprise", boss.seated and boss.air > 50.0 and boss.stealth == null)
	await steer(p, Vector2(1290, 300) * S, 14.0, 300)
	await wait(1.4)
	await shot("165_throne")
	check("the bars shut behind you and Morr begins to speak, sitting", lv.fight.part == BossFight.Part.SCENE and lv.get_node("World/StairGrille").is_shut and boss.seated)
	await wait(0.8)
	check("his name is shown", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Name").text == "Morr")
	await shot("166_morr_talks")
	for i in 5:
		await tap("interact")
	await wait(1.3)
	await shot("167_morr_stands")
	await wait(1.6)
	check("he stood up and the fight begins", lv.fight.part == BossFight.Part.FIGHT and not boss.seated and boss.air < 1.0 and lv.hud.boss == boss and not boss.passive)
	var ended := true
	for m: Array in [["reap", 60.0, 0.62], ["jump", 170.0, 1.0], ["whirl", 70.0, 1.1]]:
		var hurt := 0
		for t in 4:
			boss._finish()
			boss._cool = {"reap": 99.0, "jump": 99.0, "whirl": 99.0, "breath": 99.0}
			boss.position = Vector2(1330, 240) * S
			p.position = boss.position + Vector2([-1, 1, 0, 0][t] * m[1], [0, 0, 1, -1][t] * minf(m[1], 70.0))
			p.velocity = Vector2.ZERO
			p.health = 100.0
			p._invulnerable = 0.0
			p.camera.reset_smoothing()
			await wait(0.1)
			boss.start(m[0], 99.0)
			await wait(m[2])
			await shot("168_morr_%s_%d" % [m[0], t])
			for i in 100:
				if boss.act == "":
					break
				await wait(0.05)
			ended = ended and boss.act == ""
			boss._cool = {"reap": 99.0, "jump": 99.0, "whirl": 99.0, "breath": 99.0}
			await wait(0.4)
			hurt += int(p.health < 100.0)
		check("Morr, move %s ends by itself and hurts who stands still (%d of 4)" % [m[0], hurt], ended and hurt >= 3)
	p._invulnerable = 0.0
	p.take_hit(999.0)
	await wait(1.2)
	await tap("reset_room")
	await wait(0.6)
	await wait_scene("Level7")
	lv = scene()
	p = lv.player
	boss = lv.get_node("World/Morr")
	check("after falling you stand at the foot of the great stairs, he sits again", p.position.distance_to(lv.get_node("World/BossStart").position) < 8.0 and lv.fight.seen and boss.seated)
	await steer(p, Vector2(1290, 300) * S, 14.0, 400)
	await wait(2.6)
	check("the second time he says one line", lv.dialogue.visible and lv._pages.is_empty())
	await tap("interact")
	await wait(2.9)
	var called := false
	for attempt in 3:
		if p.state == Player.State.DOWN:
			p.rise()
			lv.down_panel.hide()
		if boss.state == Enemy.State.DOWN:
			break
		boss._cool = {}
		boss.health = boss.max_health
		boss.enraged = false
		p.give_weapon("battle_axe")
		p.health = 100.0
		p.potions_health = 3
		p._invulnerable = 0.0
		p.position = Vector2(1300, 300) * S
		var low := 100.0
		var start := Time.get_ticks_msec()
		for i in 4000:
			if boss.state == Enemy.State.DOWN or p.state == Player.State.DOWN:
				break
			if boss.act == "guards" and not called and boss.act_time > 2.0:
				called = true
				await shot("169_nobody_comes")
			var d := boss.position - p.position
			p.aim = d.normalized()
			p._face(d)
			if (boss.act == "reap" and boss.act_time < 0.8) or (boss.act == "whirl" and boss.act_time < 2.3) or (boss.act == "jump" and boss.act_time < 1.3):
				await steer(p, (p.position + d.orthogonal().normalized() * 26.0 - d.normalized() * 34.0).clamp(boss.arena.position, boss.arena.end), 6.0, 8)
			elif d.length() < 56.0:
				await tap("attack")
			else:
				await steer(p, p.position + d.limit_length(24.0), 6.0, 10)
			if p.health < 45.0 and p.potions_health > 0:
				await tap("potion_health")
			low = minf(low, p.health)
		print("        Morr: %.0f s, lowest health %d, potions left %d, boss health %d" % [(Time.get_ticks_msec() - start) / 1000.0, int(low), p.potions_health, int(boss.health)])
	check("at half health he calls the guards, his crown falls and nobody comes", called and not boss._crown_on)
	check("Morr can be beaten with the battle axe and three potions, in three tries", boss.state == Enemy.State.DOWN and p.state != Player.State.DOWN)
	if boss.state != Enemy.State.DOWN:
		if p.state == Player.State.DOWN:
			p.rise()
			lv.down_panel.hide()
		boss.take_hit(9999.0)
	await wait(3.4)
	check("on his knees he asks you to come back for him", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Name").text == "Morr")
	await tap("interact")
	await shot("170_morr_beaten")
	for i in 4:
		await tap("interact")
	await wait(0.9)
	var drops := lv.get_node("World").get_children().filter(func(x: Node) -> bool: return x is WeaponDrop)
	check("he leaves the halberd", drops.size() == 1 and drops[0].weapon_id == "halberd")
	p.position = drops[0].position + Vector2(10, 26)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("171_halberd")
	await tap("interact")
	check("the halberd is yours and saved", p.weapon_data().id == "halberd" and "halberd" in Game.read_save().weapons)
	check("the door behind the throne is open", lv.get_node("World/Gate").is_open)
	check("from the arena to the door: free way", await steer(p, Vector2(1566, 140) * S, 14.0, 400))
	await shot("172_exit_door")
	await hold("move_up", 0.9)
	await wait(2.0)
	check("behind the door level 3 is complete", lv.finished and Game.is_done("level_7"))
	var end: Node = lv.get_node("Menus").get_child(-1)
	check("after level 3 you can go on to level 4 or save", end is LevelComplete and end._buttons.size() == 2)
	await shot("173_level_3_complete")
	await tap("ui_accept")
	await wait_scene("Level8")


## Level 4, first place: the bridge in front of the palace.
func _bridge() -> void:
	const S := 1.9
	var lv: Level = scene()
	var p := lv.player
	check("bridge: starts on the road in the west", p.position.distance_to(Vector2(30, 896) * S) < 12.0 and lv.hud.get_node("Message").text == "The King's Bridge")
	await wait(0.4)
	await shot("180_bridge_start")
	var area := await _ground(lv, "bridge", {"the garden": Vector2(1450, 640) * S, "in front of the door": Vector2(835, 366) * S}, ["Chest", "LilyFont", "PotionRoad", "PotionStatue", "PotionCourt", "BreadWoman", "StatueText", "WallText", "ArchText"], 10)
	check("bridge: the palace door is shut, nobody gets past it", not can_reach(area, Vector2(835, 316) * S, 20.0))
	await _walk(lv, "bridge", [
		["over the stone bridge to the garden and the chest", [Vector2(236, 874), Vector2(420, 866), Vector2(560, 826), Vector2(760, 756), Vector2(960, 742), Vector2(1110, 764), Vector2(1260, 752), Vector2(1370, 706), Vector2(1440, 660), Vector2(1457, 645)]]])
	await tap("interact")
	check("bridge: the chest holds the Royal Guard's Spear", "spear" in Game.read_save().weapons and p.weapon_data().id == "spear")
	await wait(0.4)
	await shot("181_spear")
	await _walk(lv, "bridge", [
		["back, over the great bridge", [Vector2(1370, 706), Vector2(1110, 764), Vector2(900, 730), Vector2(848, 690), Vector2(848, 598), Vector2(848, 510)]]])
	await shot("182_great_bridge")
	await _walk(lv, "bridge", [["up the stairs to the door", [Vector2(848, 470), Vector2(848, 400), Vector2(836, 360)]]])
	await wait(0.4)
	await shot("183_palace_door")
	check("bridge: the door stays shut while the two guards stand", lv.guards_left() == 2 and lv.get_node("World/Gate").prompt().begins_with("Guards still in the way"))
	for n in ["DoorWest", "DoorEast"]:
		lv.get_node("World/" + n).take_hit(9999.0)
	await wait(1.2)
	check("bridge: without them the door opens", lv.get_node("World/Gate").is_open)
	await shot("184_door_open")
	await hold("move_up", 0.8)
	await wait_scene("Palace")
	check("the door leads into the palace, and that is another place", scene().name == "Palace" and Game.is_done("level_8"))


## Level 4, last place: inside. Bigger than every place before it.
func _palace() -> void:
	const S := 2.16
	var lv: Level = scene()
	var p := lv.player
	check("palace: starts at the front door, without weather, and is the biggest place so far", p.position.distance_to(Vector2(70, 826) * S) < 14.0 and lv.weather.still and lv.level_size.x > 3168 and lv.level_size.y > 1792)
	await wait(0.4)
	await shot("190_palace_hall")
	var area := await _ground(lv, "palace, hall", {"the inner gate": Vector2(525, 812) * S}, ["Servant", "PotionHall", "WayOut"], 21)
	check("palace: the inner gate shuts off everything behind it", not can_reach(area, Vector2(525, 640) * S, 20.0))
	p.position = lv.get_node("World/Servant").position + Vector2(26, 10)
	p.camera.reset_smoothing()
	await wait(0.4)
	await tap("interact")
	await shot("191_servant")
	for i in lv.quest.data.ask.size():
		await tap("interact")
	check("the servant tells of three chains", lv.quest.step == Quest.Step.BUSY and lv.quest._things.size() == 3 and lv.quest.target() != Vector2.INF)
	await _walk(lv, "palace", [["to the inner gate", [Vector2(400, 834), Vector2(525, 830)]]], S)
	await tap("interact")
	check("palace: the inner gate gives way when you push", lv.get_node("World/GreatGate").is_open and "palace_gate" in Game.read_save().room.found)
	await wait(0.3)
	await shot("192_inner_gate")
	area = await _ground(lv, "palace, inside", {"foot of the great stairs": Vector2(1447, 662) * S}, ["LilyFont", "PotionStairsA", "PotionStairsB", "PotionStore", "PotionFeast", "PotionForge", "PotionCellar", "CellKey", "Cell1", "Cell2", "Cell3", "WinchBeds", "WinchForge", "WinchFeast", "TableText", "BedText", "ShelfText", "BossStart"], 21)
	var lost := get_tree().get_nodes_in_group("enemies").filter(func(e: Enemy) -> bool: return not e.is_boss() and not can_reach(area, e.position, 16.0)).map(func(e: Enemy) -> String: return e.name)
	check("palace: all guards stand on open ground %s" % [lost], lost.is_empty())
	check("palace: the throne hall is shut off by the bars", not can_reach(area, Vector2(1442, 330) * S, 20.0) and lv.get_node("World/StairBars").is_shut)
	await _walk(lv, "palace", [
		["through the gate, around the barracks", [Vector2(525, 750), Vector2(525, 650), Vector2(300, 648), Vector2(92, 640), Vector2(92, 520)]],
		["through the sleeping room", [Vector2(180, 518), Vector2(300, 500), Vector2(500, 508), Vector2(700, 500), Vector2(780, 518), Vector2(824, 518)]],
		["up to the stores", [Vector2(824, 360), Vector2(500, 352), Vector2(110, 352), Vector2(110, 220), Vector2(200, 218), Vector2(330, 190)]],
		["to the feast hall and out on the other side", [Vector2(200, 218), Vector2(110, 240), Vector2(110, 352), Vector2(535, 352), Vector2(535, 218), Vector2(620, 218), Vector2(700, 250), Vector2(960, 246), Vector2(1010, 216), Vector2(1080, 218)]],
		["down to the forge", [Vector2(1080, 366), Vector2(826, 366), Vector2(826, 528), Vector2(910, 528), Vector2(1040, 536)]],
		["along the great corridor to the armoury and the cellar", [Vector2(910, 528), Vector2(826, 528), Vector2(826, 650), Vector2(1024, 650), Vector2(1024, 780), Vector2(1200, 812), Vector2(1300, 810), Vector2(1440, 800), Vector2(1440, 700), Vector2(1447, 660)]]], S)
	await shot("193_great_stairs")
	var spots := {"WinchBeds": "194_winch_beds", "WinchForge": "195_winch_forge", "WinchFeast": "196_winch_feast"}
	for n: String in spots:
		var w: Winch = lv.get_node("World/" + n)
		p.position = w.position + Vector2(0, 34)
		p.camera.reset_smoothing()
		await wait(0.4)
		await shot(spots[n])
		if n == "WinchBeds":
			await tap("interact")
			check("nobody turns a winch while a guard in the room is on his feet", w.tied and lv.dialogue.visible)
			await tap("interact")
		await _down_near(w.position, 900.0 if n == "WinchFeast" else 420.0)
		await tap("interact")
		check("%s: the chain runs out" % n, not w.tied)
	await wait(0.6)
	check("three loose chains and the bars at the great stairs sink", lv.quest.step == Quest.Step.DONE and not lv.get_node("World/StairBars").is_shut)
	# the cells: not needed, only kind
	p.position = lv.get_node("World/CellKey").position + Vector2(0, 24)
	p.camera.reset_smoothing()
	await wait(0.4)
	await shot("197_armoury")
	await tap("interact")
	check("the key of the cells hangs in the armoury", lv.quest.has_cell_key())
	for i in 3:
		var cell: CellPrisoner = lv.get_node("World/Cell%d" % (i + 1))
		await _down_near(cell.position, 420.0)
		p.position = cell.position + Vector2(0, 26)
		p.camera.reset_smoothing()
		await wait(0.3)
		await tap("interact")
		check("palace, cell %d opens" % (i + 1), not cell.tied and lv.dialogue.visible)
		if i == 0:
			await shot("198_cells")
		await tap("interact")
	# out to the bridge and back in: everything stays
	p.position = lv.get_node("World/WayOut").position + Vector2(8, 26)
	p.camera.reset_smoothing()
	await wait(0.3)
	await tap("interact")
	await wait_scene("Level8")
	check("the front door leads out again, to the palace door", scene().name == "Level8" and scene().player.position.distance_to(scene().get_node("World/DoorSpot").position) < 30.0)
	await steer(scene().player, Vector2(836, 356) * 1.9, 10.0, 200)
	await hold("move_up", 0.9)
	await wait_scene("Palace")
	lv = scene()
	check("and in again: chains, cells and guards are as you left them", lv.name == "Palace" and lv.quest.step == Quest.Step.DONE and lv.quest.count() == 3 and not lv.get_node("World/Cell1").tied and lv.get_node("World/GreatGate").is_open)
	await _king(lv)


## The King: film, talk, first life, film, second life, the cloak, the gate to the sea, the last film.
func _king(lv: Level) -> void:
	const S := 2.16
	var p := lv.player
	var boss: Ogre = lv.get_node("World/King")
	var visual_big := boss.visual.body_size()
	check("the King is the biggest figure so far, and he sits", visual_big.y >= 160.0 and boss.seated and not boss.take_hit(50.0))
	await _walk(lv, "palace", [["up the great stairs", [Vector2(1447, 640), Vector2(1447, 540), Vector2(1447, 450), Vector2(1442, 412)]]], S)
	await shot("200_king_sits")
	await steer(p, Vector2(1442, 380) * S, 10.0, 200)
	await wait(1.6)
	var film := _film(lv)
	check("a film starts and the level stands still", film != null and get_tree().paused and film.shots.size() == 7)
	for i in Films.LIST.king.shots.size():
		await wait([6.2, 5.0, 3.3, 3.6, 6.6, 1.35, 2.2][i])
		await shot("201_film_king_%d" % (i + 1))
		await tap("interact")
	await wait(1.6)
	check("after the film he stands and speaks", not get_tree().paused and lv.dialogue.visible and not boss.seated and lv.get_node("Hud/Dialogue/Text/Name").text == "Gorath")
	await wait(0.8)
	await shot("202_king_talks")
	for i in Game.npcs.king.meet.size():
		await tap("interact")
	await wait(1.2)
	await shot("203_king_roars")
	await wait(2.0)
	check("the first life begins", lv.fight.part == BossFight.Part.FIGHT and lv.hud.boss == boss and not boss.passive)
	await _king_moves(p, boss, [["combo", 70.0, 0.9], ["leap", 170.0, 1.1], ["fissure", 120.0, 0.9], ["roar", 150.0, 1.2]], "204_king")
	# falling down: he sits again, no second film
	p._invulnerable = 0.0
	p.take_hit(999.0)
	await wait(1.2)
	await tap("reset_room")
	await wait(0.6)
	await wait_scene("Palace")
	lv = scene()
	p = lv.player
	boss = lv.get_node("World/King")
	check("after falling you stand at the foot of the great stairs, he sits again", p.position.distance_to(lv.get_node("World/BossStart").position) < 8.0 and lv.fight.seen and boss.seated)
	await steer(p, Vector2(1447, 450) * S, 14.0, 400)
	await steer(p, Vector2(1442, 380) * S, 10.0, 200)
	await wait(2.4)
	check("the second time no film, one line", _film(lv) == null and lv.dialogue.visible and lv._pages.is_empty())
	await tap("interact")
	await wait(3.0)
	var first := await _fight_king(lv, p, boss, func() -> bool: return boss.broken)
	check("his first life can be used up with the battle axe and three potions, in three tries", first)
	if not first:
		p.health = 100.0
		if p.state == Player.State.DOWN:
			p.rise()
			lv.down_panel.hide()
		boss._incapacitate()
	await wait(2.0)
	await shot("205_king_kneels")
	await wait(1.2)
	film = _film(lv)
	check("he breaks: the second film", film != null and film.shots.size() == 4 and not boss.burning)
	for i in Films.LIST.change.shots.size():
		await wait([4.4, 6.2, 1.9, 1.9][i])
		await shot("206_film_change_%d" % (i + 1))
		await tap("interact")
	await wait(1.4)
	await shot("207_king_burning")
	check("what stands up again burns, with a second life", boss.burning and boss.health == boss.max_health and boss.enemy_id == "gorath_burning")
	await wait(1.6)
	check("the second life begins, with other music", lv.fight.part == BossFight.Part.FIGHT and lv.hud.boss == boss and Audio._current == "music_king")
	await _king_moves(p, boss, [["combo", 70.0, 0.9], ["leap", 170.0, 1.1], ["burst", 120.0, 1.5], ["flames", 150.0, 0.9], ["heart", 150.0, 2.2]], "208_burning")
	var second := await _fight_king(lv, p, boss, func() -> bool: return boss.state == Enemy.State.DOWN)
	check("his second life can be used up too", second)
	if not second:
		if p.state == Player.State.DOWN:
			p.rise()
			lv.down_panel.hide()
		boss.take_hit(9999.0)
	await wait(3.4)
	check("on his knees he speaks to you", lv.dialogue.visible and lv.get_node("Hud/Dialogue/Text/Name").text == "Gorath")
	await shot("209_king_beaten")
	for i in Game.npcs.king.beaten.size():
		await tap("interact")
	await wait(0.9)
	check("he gives you his cloak and the gate to the sea is open", "king" in Game.read_save().outfits and p.outfit == "king" and lv.get_node("World/Gate").is_open)
	await _walk(lv, "palace", [["from the ring to the gate to the sea", [Vector2(1600, 330), Vector2(1614, 214)]]], S)
	await wait(0.5)
	await shot("210_sea_gate")
	await hold("move_up", 1.0)
	await wait(1.2)
	film = _film(lv)
	check("behind the gate: the film with the boat and the next island", film != null and film.shots.size() == 4)
	for i in Films.LIST.sea.shots.size():
		await wait([7.6, 7.0, 4.0, 7.0][i])
		await shot("211_film_sea_%d" % (i + 1))
		await tap("interact")
	await wait(1.6)
	var end: Node = lv.get_node("Menus").get_child(-1)
	check("level 4 and the island of the ogres are done", Game.is_done("palace") and end is LevelComplete and end._buttons.size() == 1 and end._buttons[0].text == "Save game")
	await shot("212_level_4_complete")
	await tap("ui_accept")
	await wait_scene("MainMenu")


func _film(lv: Level) -> Film:
	for c: Node in lv.get_children():
		if c is CanvasLayer and c.get_child_count() > 0 and c.get_child(0) is Film:
			return c.get_child(0)
	return null


## Every move ends by itself and is felt by somebody who does not step aside.
func _king_moves(p: Player, boss: Ogre, moves: Array, tag: String) -> void:
	var rest := {"combo": 99.0, "leap": 99.0, "fissure": 99.0, "roar": 99.0, "burst": 99.0, "flames": 99.0, "heart": 99.0, "pause": 99.0}
	for m: Array in moves:
		var hurt := 0
		var ended := true
		for t in 4:
			if boss.act != "":
				boss._finish()
			boss._cool = rest.duplicate()
			boss.position = Vector2(1442, 300) * 2.16
			boss.collision_layer = 2
			p.position = boss.position + Vector2([-1, 1, 0, 0][t] * m[1], [0, 0, 1, -1][t] * minf(m[1], 80.0))
			p.velocity = Vector2.ZERO
			p.health = 100.0
			p._invulnerable = 0.0
			p.camera.reset_smoothing()
			await wait(0.1)
			boss.start(m[0], 99.0)
			await wait(m[2])
			await shot("%s_%s_%d" % [tag, m[0], t])
			for i in 180:
				if boss.act == "":
					break
				await wait(0.05)
			ended = ended and boss.act == ""
			boss._cool = rest.duplicate()
			await wait(0.5)
			hurt += int(p.health < 100.0)
		check("%s: move %s ends by itself and hurts who stands still (%d of 4)" % [boss.enemy_id, m[0], hurt], ended and hurt >= 3)
	boss._cool = {}


## Fights like a careful player: steps aside when a blow is announced, hits when he is close or out of breath.
func _fight_king(lv: Level, p: Player, boss: Ogre, over: Callable) -> bool:
	for attempt in 3:
		if p.state == Player.State.DOWN:
			p.rise()
			lv.down_panel.hide()
		if over.call():
			return true
		boss._cool = {}
		boss.health = boss.max_health
		p.give_weapon("battle_axe")
		p.health = 100.0
		p.potions_health = 3
		p._invulnerable = 0.0
		p.position = Vector2(1442, 400) * 2.16
		var low := 100.0
		var start := Time.get_ticks_msec()
		for i in 6000:
			if over.call() or p.state == Player.State.DOWN:
				break
			var d := boss.position - p.position
			p.aim = d.normalized()
			p._face(d)
			var tired: bool = boss.visual.animation.begins_with("hurt") and boss.act in ["leap", "heart"]
			var danger := Vector2.INF
			for b: Node in get_tree().get_nodes_in_group("projectiles"):
				if b is GroundBlast and not b._done and b.position.distance_to(p.position) < b.radius + 22.0:
					danger = b.position
			if danger != Vector2.INF:
				var away := (p.position - danger).normalized() if p.position.distance_to(danger) > 4.0 else d.orthogonal().normalized()
				await steer(p, (p.position + away * 40.0).clamp(boss.arena.position, boss.arena.end), 6.0, 8)
			elif not tired and ((boss.act == "combo" and boss.act_time < 1.2) or (boss.act == "heart" and d.length() < 250.0)):
				await steer(p, (p.position + d.orthogonal().normalized() * 14.0 - d.normalized() * 40.0).clamp(boss.arena.position, boss.arena.end), 6.0, 8)
			elif d.length() < 62.0:
				await tap("attack")
			else:
				await steer(p, p.position + d.limit_length(24.0), 6.0, 10)
			if p.health < 45.0 and p.potions_health > 0:
				await tap("potion_health")
			low = minf(low, p.health)
		print("        %s: %.0f s, lowest health %d, potions left %d, boss health %d" % [boss.enemy_id, (Time.get_ticks_msec() - start) / 1000.0, int(low), p.potions_health, int(boss.health)])
		if over.call():
			return true
	return over.call()


## Sun, rain and thunder: how often, that it never changes while you are somewhere, its own volume, and what ogres hear.
func _weather() -> void:
	var kept: Dictionary = Game.progress.duplicate(true)
	Weather.forced = ""
	var many := {"sun": 0, "rain": 0, "storm": 0}
	for i in 3000:
		many[Weather.pick()] += 1
	print("        out of 3000: ", many)
	check("most days are sunny, thunder is the rarest", many.sun > 1700 and many.rain > many.storm and many.storm > 250)
	var bus := AudioServer.get_bus_index("Weather")
	var was := Settings.weather_volume
	var sfx := AudioServer.get_bus_volume_db(AudioServer.get_bus_index("SFX"))
	Settings.set_option("weather_volume", 0.3)
	check("the weather has its own volume and leaves the other sounds alone", is_equal_approx(AudioServer.get_bus_volume_db(bus), linear_to_db(0.3)) and is_equal_approx(sfx, AudioServer.get_bus_volume_db(AudioServer.get_bus_index("SFX"))))
	Settings.set_option("weather_volume", 0.0)
	check("at zero the weather is silent", AudioServer.is_bus_mute(bus))
	Settings.set_option("weather_volume", was)
	for kind: String in ["rain", "storm"]:
		Weather.forced = kind
		Game.progress = Game.fresh_progress()
		Game.progress.completed = ["level_1", "level_2", "level_3", "level_4", "level_5"]
		Game.change_scene("res://scenes/world/level_6.tscn")
		await wait_scene("Level6")
		var lv: Level = scene()
		check("%s: heard on its own bus, noise carries less far" % kind, Audio._sky.playing and Audio._sky.bus == "Weather" and Audio._sky_now == kind and lv.stealth.hearing < 1.0)
		lv.stealth.make_noise(100.0)
		check("%s: running is heard from less far away" % kind, lv.stealth.loud < 70.0)
		await wait(0.6)
		await shot("180_%s" % kind)
		var falling := lv.weather._drops.filter(func(d: Array) -> bool: return d[0] != Vector2.INF).size()
		check("%s: drops fall in the picture (%d)" % [kind, falling], falling > 120)
		if kind == "storm":
			lv.weather._next_flash = 0.0
			var bright := 0.0
			for i in 60:
				await get_tree().process_frame
				bright = maxf(bright, lv.weather._tone.color.r)
			check("storm: lightning lights up the place and thunder follows", bright > Weather.TONE.storm.r + 0.2 and (not lv.weather._rolls.is_empty() or Audio._thunder.playing))
		# the kind is kept: after falling, and also when chance would say something else
		lv.save_state()
		Weather.forced = "sun"
		lv.retry()
		await wait(0.6)
		await wait_scene("Level6")
		lv = scene()
		check("%s: after falling down it is still the same weather" % kind, lv.weather.kind == kind)
	# a house: the rain stays outside
	Weather.forced = "rain"
	Game.progress = Game.fresh_progress()
	Game.change_scene("res://scenes/world/level_1.tscn")
	await wait_scene("Level1")
	var lv: Level = scene()
	lv.enter_house(lv.get_node("World/LongHouseDoor"))
	await wait(1.4)
	check("in a house no drops fall and the rain sounds dull", lv.inside != null and not lv.weather.visible and AudioServer.is_bus_effect_enabled(bus, 0) and lv.weather._tone.color == Color.WHITE)
	await shot("181_house_in_rain")
	Weather.forced = "sun"
	Game.change_scene(Game.MENU_SCENE)
	await wait_scene("MainMenu")
	Game.progress = kept
	Game.save_progress()
	check("on the start screen it is quiet", Audio._sky_now == "" and not Audio._sky.playing and not AudioServer.is_bus_effect_enabled(bus, 0))
