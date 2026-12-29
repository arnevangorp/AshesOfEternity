extends "res://tests/hollow.gd"
## The easter egg mission. PART=1 the whole story, 2 every attack in pictures (MOVE=name), 3 can everything be dodged (MOVE=a,b), 4 the staff

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	match OS.get_environment("PART"):
		"1": await _story()
		"2": await _attacks()
		"3": await _dodge()
		"4": await _staff_test()
		"5": await _gif_film()

func go_to(id: String, step := 0) -> void:
	Game.progress = Game.fresh_progress()
	for n: Dictionary in Game.story():
		if n.id.begins_with("hollow_3"): break
		Game.progress.completed.append(n.id)
	Game.progress.completed.append("hollow_secret")
	Game.progress.things = ["gold_key"]
	Game.progress.mission = "done"
	Game.progress.landing = step
	Game.change_scene("res://scenes/world/%s.tscn" % id)
	await wait(1.6)
	lv = get_tree().current_scene

func say(n: Node, name_: String) -> void:
	lv.player.position = n.position + Vector2(-30, 8)
	lv.player.camera.reset_smoothing()
	await wait(0.4)
	n.interact(lv)
	await wait(0.3)
	await pic(name_)
	await _talk_on(12)

func _story() -> void:
	await go_to("ashen_1")
	await say(lv.get_node("World/KnotKeeper"), "la1_knots")
	check("the river", LandingQuest.step() == 1)
	lv.travel("res://scenes/world/level_1.tscn")
	await wait(2.5)
	lv = get_tree().current_scene
	await say(lv.get_node("World/Chief"), "la1_chief")
	check("the chief", LandingQuest.step() == 2)
	await pic("la1_quest")
	lv.travel("res://scenes/world/level_5.tscn", "BoatSpot")
	await wait(2.5)
	lv = get_tree().current_scene
	await wait(0.5)
	check("the boat asks", lv._interact_target is StorySpot)
	lv._interact_target.interact(lv)
	await wait(0.8)
	await pic("la1_where")
	lv.find_children("*", "LevelComplete", true, false)[0].chosen.emit("island")
	await wait(3.0)
	lv = get_tree().current_scene
	check("the island", lv.level_id == "landing")
	await wait(1.0)
	await pic("la1_island")
	var seen := floor_from(lv.player.position)
	check("stairs can be reached %.0f" % nearest(seen, lv.get_node("World/OrlaSpot").position), nearest(seen, lv.get_node("World/OrlaSpot").position) < 40.0)
	check("no staff before the fight", get_tree().get_nodes_in_group("interactable").all(func(n: Node) -> bool: return not n is WeaponDrop))
	var foe: Unclaimed = lv.get_node("World/Unclaimed")
	lv.player.position = foe.position + Vector2(-240, 90)
	for i in 8:
		await wait(0.9)
		await pic("la1_wake%d" % i)
	while lv.fight.part != BossFight.Part.FIGHT: await wait(0.2)
	await wait(1.0)
	foe.act = ""
	foe.start("pant", 0.0)
	foe.take_hit(9999.0)
	for i in 13:
		await wait(0.7)
		await pic("la1_break%02d" % i)
	while lv.fight.part != BossFight.Part.FIGHT: await wait(0.2)
	check("second half", foe.lit)
	foe.under = false
	foe.act = ""
	foe.start("pant", 0.0)
	lv.player.health = 100.0
	foe.take_hit(9999.0)
	for i in 10:
		await wait(0.8)
		await pic("la1_end%02d" % i)
	await wait(1.0)
	var drop: Array = get_tree().get_nodes_in_group("interactable").filter(func(n: Node) -> bool: return n is WeaponDrop)
	check("now the staff stands there", drop.size() == 1 and LandingQuest.step() == 3)
	drop[0].interact(lv)
	await wait(0.5)
	check("staff in hand", lv.player.weapon_data().id == "staff_shadows")
	await pic("la1_staff")
	lv.player.position = lv.get_node("World/OrlaSpot").position + Vector2(0, 40)
	await wait(1.2)
	await pic("la1_orla0")
	lv._interact_target.interact(lv)
	await wait(2.0)
	await pic("la1_orla1")
	await _talk_on(10)
	await wait(3.0)
	await pic("la1_orla2")
	await _talk_on(8)
	await wait(3.0)
	await pic("la1_orla3")
	check("she waits at the boat", LandingQuest.step() == 4)
	lv.player.position = lv.get_node("World/BoatSpot").position + Vector2(20, 14)
	await wait(0.6)
	lv._interact_target.interact(lv)
	await wait(0.4)
	await _talk_on(4)
	await wait(3.0)
	lv = get_tree().current_scene
	check("home", lv.level_id == "level_1")
	for i in 30:
		await wait(1.0)
		if i % 2 == 0: await pic("la1_home%02d" % i)
		if i > 3 and lv.dialogue.visible: lv._close_dialogue()
		if LandingQuest.step() == 5 and lv.player.controls_enabled: break
	check("the end", LandingQuest.step() == 5 and lv.player.controls_enabled)
	await say(lv.landing._orla, "la1_after")
	await say(lv.get_node("World/Chief"), "la1_after2")
	lv.travel("res://scenes/world/landing.tscn")
	await wait(3.0)
	lv = get_tree().current_scene
	lv.player.position = Vector2(1300, 1160)
	await wait(1.0)
	await pic("la1_again")

func _arena(second: bool) -> Unclaimed:
	await go_to("landing", 2)
	var foe: Unclaimed = lv.get_node("World/Unclaimed")
	lv.fight.part = BossFight.Part.FIGHT
	foe.pose = []
	foe.passive = false
	foe.state = Enemy.State.CHASE
	lv.hud.boss = foe
	foe.lit = second
	if second: foe.wake_faces()
	foe._cool["breath"] = 999.0
	return foe

func _attacks() -> void:
	var only := OS.get_environment("MOVE")
	var second := OS.get_environment("HALF") == "2"
	var foe := await _arena(second)
	for m: String in ["sweep", "slam", "reach", "throw", "dive", "light", "pant", "cry", "haul"]:
		if only != "" and m not in only.split(","): continue
		foe.act = ""
		foe.position = Vector2(1400, 1070)
		lv.player.position = Vector2(1180, 1110)
		await wait(0.5)
		foe.start(m, 1.0)
		for i in 9:
			await wait({"sweep": 0.2, "slam": 0.3, "throw": 0.28}.get(m, 0.5))
			lv.player.health = 100.0
			foe._cool["breath"] = 999.0
			await pic("la2_%s_%d" % [m, i])
		foe.clear()
		foe.under = false

func _dodge() -> void:
	var foe := await _arena(false)
	var p: Player = lv.player
	var only := OS.get_environment("MOVE")
	var mid := Vector2(1240, 1050)
	for half in 2:
		foe.lit = half == 1
		for m: String in ["sweep", "slam", "reach", "throw", "dive", "light"] + (["cry", "haul"] if half else []):
			if only != "" and m not in only.split(","): continue
			var row := []
			var smart := []
			for spot in 4:
				var from := Vector2.from_angle(spot * TAU / 4.0 + 0.3) * (100.0 if spot % 2 == 0 else 210.0) * Vector2(1, 0.7)
				var safe := 0
				for way in 11:
					foe.clear()
					await get_tree().physics_frame
					foe.act = ""
					foe._left = 0
					foe.under = false
					foe.state = Enemy.State.CHASE
					foe._cool["breath"] = 999.0
					foe.position = mid
					p.position = mid + from
					p.velocity = Vector2.ZERO
					p.health = 100.0
					p.state = Player.State.MOVE
					p._invulnerable = 0.0
					lead(Vector2.ZERO)
					Input.action_press("sprint")
					await get_tree().physics_frame
					foe.start(m, 1.0)
					var t := 0.0
					while t < 16.0:
						await get_tree().physics_frame
						t += 1.0 / 60.0
						foe._cool["breath"] = 999.0
						if t > 0.35:
							if way < 8: lead(Vector2.from_angle(way * TAU / 8.0 + (TAU / 4.0 if t > 2.2 else 0.0)))
							elif way < 10:
								var off := p.position - foe.position
								lead((off.normalized().orthogonal() * (1.0 if way == 8 else -1.0) + off.normalized() * clampf((215.0 - off.length()) / 70.0, -0.8, 0.8)).normalized())
							else: lead(_wise(p, foe))
						if p.health < 100.0: break
						if foe.act != m and t > 0.5 and get_tree().get_nodes_in_group("projectiles").is_empty(): break
					if p.health >= 100.0:
						safe += 1
						if way == 10: smart.append(spot)
				row.append(safe)
			check("%s %-6s safe ways out of 11: %s   who looks: %s" % ["II" if half else "I ", m, row, smart], row.min() >= 1)
	lead(Vector2.ZERO)

func _wise(p: Player, foe: Unclaimed) -> Vector2:
	var best := Vector2.ZERO
	var least := INF
	for i in 17:
		var v := Vector2.ZERO if i == 16 else Vector2.from_angle(i * TAU / 16.0)
		var bad := 0.0
		for s: float in [0.12, 0.3, 0.55, 0.9]:
			var to := p.position + v * 200.0 * s
			if not Rect2(700, 860, 1080, 480).has_point(to): bad += 5.0
			bad += to.distance_to(Vector2(1240, 1080)) / 2600.0
			for n: Node2D in get_tree().get_nodes_in_group("projectiles"):
				var d := to - n.position
				if n is DeadFx.PoolArm and DeadFx.flat(d).length() < 46.0 and n.t < n.wait + 0.5: bad += 4.0 * (1.3 - s)
				elif n is DeadFx.Walker: bad += clampf((60.0 - d.length()) / 20.0, 0.0, 3.0)
				elif n is DeadFx.Beam and n.has(to): bad += 0.8
				elif n is DeadFx.Mouth and n.closing < 0.0: bad += 4.0 if DeadFx.flat(d).length() < 112.0 else 0.0
				elif n is DeadFx.DeadBoat: bad += 4.0 if absf(d.cross(n.dir)) < 46.0 and d.dot(n.dir) > -40.0 else 0.0
				else: bad += _risk(n, to, s) * (1.3 - s)
			var off := to - foe.position
			if foe.act == "sweep" and foe.act_time < 1.0: bad += 4.0 if DeadFx.flat(off).length() < 236.0 and off.x * foe._aim.x > -12.0 else 0.0
			if foe.act == "throw" or (foe.act == "haul" and foe._step == 0) or foe.act == "haul": 
				var side := 48.0 if foe.act == "throw" else 96.0
				bad += 4.0 if absf(off.cross(foe._to)) < side and off.dot(foe._to) > -40.0 else 0.0
			if not foe.under and DeadFx.flat(off).length() < 60.0: bad += 0.5
		if bad < least:
			least = bad
			best = v
	return best

func _staff_test() -> void:
	await go_to("hollow_2")
	Game.progress.weapons.append("staff_shadows")
	var p: Player = lv.player
	p.give_weapon("staff_shadows")
	var foes := get_tree().get_nodes_in_group("enemies")
	var at := Vector2(700, 4500)
	p.position = lv.get_node("World/Ghoul3").position + Vector2(-110, 20)
	lv.get_node("World/Ghoul2").position = p.position + Vector2(-110, -30)
	for e: Enemy in foes:
		if e.state == Enemy.State.DOWN and e.position.distance_to(p.position) < 300.0:
			e.state = Enemy.State.IDLE
			e.health = e.max_health
			e.add_to_group("hittable")
	p.mana = 100.0
	await wait(0.6)
	await pic("la4_hold")
	p._start_cast()
	for i in 8:
		await wait(0.6)
		p.health = 100.0
		await pic("la4_open%d" % i)
	check("costs 60 mana", absf(p.mana - 40.0) < 1.0)
	lv.inventory.open(p)
	await wait(0.6)
	await pic("la4_bag")

## PART=5: the fight as a film, a picture every 1/15 second (for a gif)
func _gif_film() -> void:
	var foe := await _arena(false)
	await wait(4.0)
	var n := 0
	for m: String in ["sweep", "slam", "throw", "dive", "light"]:
		foe.position = Vector2(1400, 1070)
		lv.player.position = Vector2(1120, 1130)
		foe.act = ""
		foe.start(m, 1.0)
		for i in {"sweep": 28, "slam": 40, "throw": 36, "dive": 58, "light": 46}[m]:
			for k in 4: await get_tree().physics_frame
			lead(_wise(lv.player, foe))
			lv.player.health = 100.0
			RenderingServer.render_loop_enabled = true
			await RenderingServer.frame_post_draw
			get_viewport().get_texture().get_image().save_png("user://self_test/lafilm_%03d.png" % n)
			RenderingServer.render_loop_enabled = false
			n += 1
		foe.clear()
		foe.under = false
