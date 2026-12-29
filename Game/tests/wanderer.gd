extends "res://tests/ashen.gd"
## The secret quest of the old wanderer, from Mother Cinder to the first village. Pictures: user://self_test/wq_*.png

func pic(n: String) -> void:
	RenderingServer.render_loop_enabled = true
	await wait(0.1)
	await shot("wq_" + n)
	RenderingServer.render_loop_enabled = false

func go(id: String) -> void:
	Game.change_scene("res://scenes/world/%s.tscn" % id)
	await wait(1.6)
	lv = get_tree().current_scene

func until(what: Callable, most := 8.0) -> bool:
	var t := 0.0
	while t < most and not what.call():
		await wait(0.1)
		t += 0.1
	return what.call()

func speak() -> void:
	for i in 60:
		if lv.dialogue.visible: await tap("interact")
		await wait(0.12)
		if not lv.dialogue.visible and lv._pages.is_empty(): return

func use(at: Vector2) -> void:
	lv.player.position = at
	await wait(0.35)
	await tap("interact")
	await wait(0.2)

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	Game.progress = Game.fresh_progress()
	Game.progress.completed = ["level_1", "level_2", "level_3", "level_4", "level_5", "level_6", "level_7", "level_8", "palace", "secret", "ashen_1", "ashen_2"]
	Game.progress.outfits = ["traveler", "wanderer", "ashbound"]
	Game.progress.outfit = "wanderer"
	Game.progress.mission = "done"
	Game.dress_up()
	await go("ashen_1")
	var w := lv.wanderer
	var cinder: Npc = lv.get_node("World/Cinder")
	lv.player.position = cinder.position + Vector2(24, 14)
	await wait(0.6)
	check("the key glows", w._belt.on)
	await pic("1_glow")
	await tap("interact")
	await wait(0.4)
	await pic("1b_talk")
	await speak()
	check("Cinder told it", WandererQuest.step() == WandererQuest.Step.TOLD)
	lv.player.position = Vector2(1560, 980)
	await wait(0.5)
	lv.player.position = Vector2(1670, 980)
	await wait(2.6)
	await pic("2_key")
	await wait(1.2)
	await pic("2b_key")
	check("the key flew away", await until(func() -> bool: return lv.player.controls_enabled) and WandererQuest.step() == WandererQuest.Step.KEY)
	check("garb without key", Game.outfit("wanderer").folder == "player_wanderer_nokey")
	await wait(0.3)
	lv.player.position = lv.get_node("World/LavaSpot").position
	await wait(0.4)
	check("only looking down", lv._interact_target != null and lv._interact_target.prompt() == "Look down")
	await tap("interact")
	await speak()
	# the helmet
	var seen := floor_from(lv.player.position)
	all_near(seen, ["HelmTree", "LavaSpot"])
	check("lava is shut (%d)" % nearest(seen, WandererQuest.FALL), nearest(seen, WandererQuest.FALL) > 20.0)
	lv.player.position = lv.get_node("World/HelmTree").position + Vector2(-34, 16)
	await wait(0.6)
	await pic("3_tree")
	await tap("interact")
	await wait(0.5)
	check("helmet on", lv.player.is_lava_proof() and Game.outfit("ashbound").folder == "player_ashhelm")
	await pic("3b_helm")
	# walking in lava
	lv.player.position = Vector2(1650, 1240)
	await wait(0.5)
	check("stands in lava", lv.player.in_lava)
	Input.action_press("move_right")
	await wait(0.5)
	await pic("4_lava")
	Input.action_release("move_right")
	lv.player.position = lv.get_node("World/LavaSpot").position
	await wait(0.4)
	check("can jump", lv._interact_target != null and lv._interact_target.prompt() == "Jump into the lava")
	await tap("interact")
	await wait(1.2)
	await pic("5_jump")
	check("in the cave", await until(func() -> bool: return get_tree().current_scene is Level and get_tree().current_scene.level_id == "ashen_secret"))
	await wait(1.4)
	lv = get_tree().current_scene
	await pic("6_cave")
	Input.action_press("move_left")
	await wait(0.7)
	await pic("6b_lava")
	Input.action_release("move_left")
	lv.player.position = lv.get_node("World/Landing").position
	seen = floor_from(lv.player.position)
	all_near(seen, ["Gate"])
	check("lake shut without armor", nearest(seen, Vector2(1300, 1370)) > 100.0)
	lv.player.position = Vector2(700, 1440)
	await wait(0.5)
	await pic("7_lake")
	lv.player.position = lv.get_node("World/GateFront").position + Vector2(20, 70)
	seen = floor_from(lv.player.position)
	all_near(seen, ["WandererSpot", "KeyGate", "LilyFont", "PotionCamp", "MarksText2", "BedText", "StonesText"])
	lay_all_but("Sylval")
	await wait(0.5)
	await pic("8_gate")
	await use(lv.get_node("World/WandererSpot").position + Vector2(10, 22))
	await pic("8b_him")
	await speak()
	check("met him", WandererQuest.step() == WandererQuest.Step.MET)
	await use(lv.get_node("World/GateFront").position)
	check("gate open", lv.get_node("World/KeyGate").is_open)
	Input.action_press("move_up")
	await wait(1.6)
	Input.action_release("move_up")
	check("in the hall", lv.player.position.x > WandererQuest.WALL_X)
	await wait(0.4)
	await pic("9_hall")
	seen = floor_from(lv.player.position)
	all_near(seen, ["GoldenBowl", "PotionHall"])
	lv.player.position = Vector2(2660, 1290)
	check("he talks", await until(func() -> bool: return lv.dialogue.visible, 5.0))
	await pic("9b_talk")
	await speak()
	check("fight", await until(func() -> bool: return lv.fight.part == BossFight.Part.FIGHT, 5.0))
	var s: Sylval = lv.get_node("World/Sylval")
	lv.player.safe_time = 0.8
	var did := {}
	var shots := {"dash": 2, "cut": 2, "stream": 2, "pant": 1}
	var n := 0
	for i in 1500:
		await get_tree().physics_frame
		lv.player.health = 100.0
		if s.act != "" and not did.has(s.act): did[s.act] = 0
		if s.act in shots and shots[s.act] > 0 and s.act_time > {"dash": 0.3, "cut": 0.16, "stream": 0.86, "pant": 0.4}[s.act] and i % 9 == 0:
			shots[s.act] -= 1
			n += 1
			await pic("f%d_%s" % [n, s.act])
		if i % 200 == 0: lv.player.position = Vector2(2660 + 200 * sin(i), 1060 + 160 * cos(i))
		if i == 1100: s.take_hit(260.0)
	check("all his moves (%s)" % [did.keys()], ["dash", "cut", "stream", "pant"].all(func(k: String) -> bool: return did.has(k)))
	check("inside the hall", Rect2(2090, 500, 1150, 1100).has_point(s.position))
	while s.state != Enemy.State.DOWN:
		s.take_hit(999.0)
		await wait(0.1)
	check("beaten words", await until(func() -> bool: return lv.dialogue.visible, 6.0))
	await pic("10_beaten")
	await speak()
	await wait(0.6)
	await pic("10b_sword")
	for d in get_tree().get_nodes_in_group("interactable"):
		if d is WeaponDrop: d.interact(lv)
	check("his sword", "molten_greatsword" in Game.progress.weapons)
	lv.player.position = lv.get_node("World/GoldenBowl").position + Vector2(0, 40)
	await wait(0.5)
	await pic("11_bowl")
	await tap("interact")
	check("golden water", WandererQuest.step() == WandererQuest.Step.WATER)
	lv.player.position = Vector2(2560, 1100)
	lv.player.aim = Vector2.RIGHT
	lv.player._face(Vector2.RIGHT)
	await wait(0.4)
	await tap("ability")
	await wait(0.62)
	await pic("12_stream")
	lv.player.position = lv.get_node("World/HallEnd").position + Vector2(0, 6)
	Input.action_press("move_down")
	await wait(1.4)
	Input.action_release("move_down")
	check("back in the cave", lv.player.position.x < WandererQuest.WALL_X)
	await use(lv.get_node("World/WandererSpot").position + Vector2(10, 22))
	await speak()
	await wait(1.0)
	await pic("13_heal")
	check("he speaks again", await until(func() -> bool: return lv.dialogue.visible, 6.0))
	await speak()
	check("healed", WandererQuest.step() == WandererQuest.Step.HEALED and Game.is_done("ashen_secret"))
	await pic("13b_healed")
	lv.player.position = lv.get_node("World/Gate").position + Vector2(20, 10)
	await wait(0.5)
	await tap("interact")
	check("on the bridge again", await until(func() -> bool: return get_tree().current_scene is Level and get_tree().current_scene.level_id == "ashen_1", 5.0))
	await wait(1.0)
	await go("level_1")
	check("he is home", lv.wanderer._him != null)
	await use(lv.wanderer._him.position + Vector2(10, 24))
	await pic("14_home")
	await speak()
	check("Sword of Death", "sword_of_death" in Game.progress.weapons and WandererQuest.step() == WandererQuest.Step.DONE)
	await tap("ability")
	await wait(0.7)
	await pic("14b_ghost")
	await tap("inventory")
	await wait(0.4)
	await pic("15_inventory")
	await tap("inventory")
	await go("secret_1")
	seen = floor_from(lv.get_node("World/BossStart").position + Vector2(0, -80))
	check("chest can be reached (%d)" % nearest(seen, WandererQuest.CHEST), nearest(seen, WandererQuest.CHEST) < 34.0)
	lv.player.position = WandererQuest.CHEST + Vector2(-10, 26)
	await wait(0.5)
	await pic("16_chest")

func lay_all_but(n: String) -> void:
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if String(e.name) != n: e.lay_down()
