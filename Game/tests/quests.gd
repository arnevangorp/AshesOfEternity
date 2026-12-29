extends "res://tests/hollow.gd"
## The two long quests. PART=1 the letters, 2 the house, 3 the attacks in pictures (WHO=reader|last_shadow, MOVE=name), 4 can everything be dodged, 5 the two weapons, 6 the ink at the black lake, 7 the last fight, Azrael in the morning and Continue, 8 Continue with the save that lies in the folder, 9 his clothes

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	match OS.get_environment("PART"):
		"1": await _letters()
		"2": await _house_()
		"3": await _pictures()
		"4": await _dodge()
		"5": await _weapons()
		"6": await _ink()
		"7": await _end_of_night()
		"8": await _real_save()
		"9": await _his_clothes()

func go(id: String, arrive := "", keep := true) -> void:
	if not keep or Game.progress.completed.is_empty():
		Game.progress = Game.fresh_progress()
		for n: Dictionary in Game.story():
			if n.id.begins_with("hollow_3"): break
			Game.progress.completed.append(n.id)
		Game.progress.completed.append("hollow_secret")
		Game.progress.mission = "done"
		Game.progress.landing = 5
	Game.arrival = arrive
	Game.change_scene("res://scenes/world/%s.tscn" % id)
	await wait(1.8)
	lv = get_tree().current_scene

## Reads everything until `what` is true.
func read(what: Callable, most := 60.0, name_ := "") -> bool:
	var t := 0.0
	var n := 0
	while t < most:
		await wait(0.2)
		t += 0.2
		lv = get_tree().current_scene
		if not lv is Level: continue
		if what.call() and not lv.dialogue.visible and lv.player.controls_enabled: return true
		var ask := lv.find_children("*", "LevelComplete", true, false)
		var paper := lv.find_children("*", "LetterPaper", true, false)
		if not ask.is_empty():
			if name_ != "": await pic(name_ + "_ask")
			ask[0]._buttons[0].pressed.emit()
			await wait(0.3)
		elif not paper.is_empty():
			await wait(1.0)
			if name_ != "" and n < 90:
				await pic(name_ + "_paper")
				n = 99
			await tap("interact")
			await wait(0.4)
		elif lv.dialogue.visible:
			if name_ != "" and n < 14: await pic("%s_%02d" % [name_, n])
			n += 1
			await tap("interact")
	return what.call()

func near(n: Node2D, off := Vector2(-30, 8)) -> void:
	lv.player.position = n.position + off
	lv.player.reset_physics_interpolation()
	lv.player.camera.reset_smoothing()
	await wait(0.4)

func use(label := "") -> bool:
	await wait(0.2)
	var t: Node2D = lv._interact_target
	if t == null:
		check("something to use here (%s)" % label, false)
		return false
	check("%s: %s" % [label, t.prompt()], true)
	t.interact(lv)
	return true

func down_all() -> void:
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e.state != Enemy.State.DOWN and not e.passive: e.take_hit(9999.0)

func _letters() -> void:
	await go("level_1", "", false)
	await near(lv.get_node("World/Emil"))
	await use("Emil")
	check("the bag", await read(func() -> bool: return LettersQuest.step() == 1, 40, "qa_emil"))
	print(LettersQuest.note())
	await go("level_6")
	await near(lv.get_node("World/Fallen2"))
	await use("brother")
	check("letter a read", await read(func() -> bool: return LettersQuest.at("a") == 1, 40, "qa_a"))
	await go("level_8")
	await near(lv.get_node("World/BreadWoman"))
	await use("mother")
	check("mother", await read(func() -> bool: return LettersQuest.at("a") == 2, 40))
	await go("level_6")
	await near(lv.get_node("World/Fallen2"), Vector2(60, 30))
	await pic("qa_ogres")
	down_all()
	check("together", await read(func() -> bool: return LettersQuest.at("a") == 3, 90, "qa_a2"))
	await go("ashen_2")
	await near(lv.get_node("World/Aurelio"))
	await use("aurelio")
	check("letter b read", await read(func() -> bool: return LettersQuest.at("b") == 1, 40, "qa_b"))
	lv.player.position = LettersQuest.HATCH_FACTORY + Vector2(0, 40)
	await wait(0.4)
	await pic("qa_hatch")
	await use("hatch")
	await wait(3.0)
	lv = get_tree().current_scene
	check("cold floor", lv.level_id == "cold_floor")
	await pic("qa_cold")
	await near(lv.get_node("World/CabinetSpot"), Vector2(0, 10))
	await use("too early")
	down_all()
	await wait(1.0)
	await use("paper")
	check("the paper", LettersQuest.at("b") == 2)
	await near(lv.get_node("World/Stairs"), Vector2(0, 14))
	await use("up")
	await wait(3.0)
	lv = get_tree().current_scene
	check("back up at the hatch", lv.player.position.distance_to(LettersQuest.HATCH_FACTORY) < 60.0)
	await near(lv.get_node("World/Aurelio"))
	await use("aurelio")
	check("letter b", await read(func() -> bool: return LettersQuest.delivered("b"), 40, "qa_b2"))
	await go("ashen_boss")
	await near(lv.get_node("World/King"), Vector2(0, 70))
	await use("king")
	check("letter c read", await read(func() -> bool: return LettersQuest.at("c") == 1, 60, "qa_c"))
	await go("ashen_7")
	await near(lv.get_node("World/WaterText"), Vector2(0, 0))
	await use("ink")
	check("ink", LettersQuest.at("c") == 2)
	await go("ashen_boss")
	await near(lv.get_node("World/King"), Vector2(0, 70))
	await use("king")
	await read(func() -> bool: return lv.letters._left > 0.0, 30)
	await wait(12.0)
	await pic("qa_writing")
	for i in 60:
		lv.player.health = 100.0
		if LettersQuest.at("c") >= 3 or lv.letters._left < 0.0: break
		down_all()
		await wait(1.0)
	check("answer", await read(func() -> bool: return LettersQuest.at("c") == 3, 40))
	await go("ashen_1")
	await near(lv.get_node("World/Cinder"))
	await use("cinder")
	check("letter c", await read(func() -> bool: return LettersQuest.delivered("c"), 40, "qa_c3"))
	await go("hollow_2")
	for i in LettersQuest.ROAD.size():
		lv.player.position = LettersQuest.ROAD[i] + Vector2(-24, 24)
		lv.player.camera.reset_smoothing()
		await wait(0.4)
		if i in [0, 3]: await pic("qa_road%d" % i)
	lv.player.position = LettersQuest.ROAD[3] + Vector2(-24, 24)
	await use("the one who hums")
	await read(func() -> bool: return lv.letters._wave == 1 and not lv.letters._busy, 30)
	for i in 40:
		lv.player.health = 100.0
		if i == 1: await pic("qa_ghouls")
		down_all()
		await wait(0.6)
		if lv.letters._busy: break
	check("letter d", await read(func() -> bool: return LettersQuest.delivered("d"), 60, "qa_d"))
	print(LettersQuest.note())
	await go("level_1")
	await near(lv.get_node("World/Emil"))
	await use("Emil")
	await read(func() -> bool: return true, 30)
	await go("level_7")
	lv.player.position = LettersQuest.HATCH_FORT + Vector2(0, 40)
	lv.player.camera.reset_smoothing()
	await wait(0.4)
	await pic("qa_fort")
	await use("hatch")
	await wait(3.0)
	lv = get_tree().current_scene
	check("lost letters", lv.level_id == "lost_letters")
	await pic("qa_lost")
	var f: ReaderFight = lv.letters.get_child(0) if lv.letters.get_child(0) is ReaderFight else lv.letters.get_children().filter(func(n: Node) -> bool: return n is ReaderFight)[0]
	lv.player.position = f.foe.position + Vector2(0, -170)
	check("fight starts", await read(func() -> bool: return f.fighting, 40, "qa_r"))
	await wait(1.0)
	await pic("qa_fight")
	for i in 40:
		lv.player.health = 100.0
		f.foe.take_hit(60.0)
		if f.foe.broken: break
	check("second half", await read(func() -> bool: return f.foe.second and f.fighting, 40, "qa_r2"))
	for i in 40: f.foe.take_hit(60.0)
	check("beaten", f.foe.state == Enemy.State.DOWN)
	check("he gives it", await read(func() -> bool: return Game.progress.reader != "" and not lv.letters._busy, 60, "qa_r3"))
	await wait(0.5)
	await pic("qa_gives")
	await near(f.foe, Vector2(-50, 34))
	await use("last letter")
	check("the last letter", await read(func() -> bool: return LettersQuest.step() == 3, 30, "qa_last"))
	await near(f.foe, Vector2(104, 44))
	await use("stamp")
	check("stamp", "post_stamp" in Game.progress.weapons)
	lv.pause_menu.open()
	await pic("qa_menu")
	lv.pause_menu.close()
	await go("level_1")
	await near(lv.get_node("World/Emil"))
	await use("Emil")
	check("home", await read(func() -> bool: return LettersQuest.step() == 4, 40))

func _house_() -> void:
	await go("level_6", "", false)
	Game.progress.letters = 4
	await go("level_6")
	lv.player.position = HouseQuest.BANK
	lv.player.camera.reset_smoothing()
	await use("key")
	await wait(3.6)
	await pic("qh_water")
	await read(func() -> bool: return HouseQuest.step() == 1, 20)
	await use("go")
	await wait(4.0)
	lv = get_tree().current_scene
	check("garden", lv.level_id == "garden")
	await pic("qh_garden")
	var seen := floor_from(lv.player.position)
	for n: String in ["DoorSpot", "BenchSpot", "BossStart", "WellSpot"]:
		check("reach %s %.0f" % [n, nearest(seen, lv.get_node("World/" + n).position)], nearest(seen, lv.get_node("World/" + n).position) < 40.0)
	await near(lv.get_node("World/DoorSpot"), Vector2(0, 14))
	await pic("qh_door")
	await use("door")
	await wait(3.2)
	lv = get_tree().current_scene
	check("house", lv.level_id == "old_house")
	await pic("qh_hall")
	var h := lv.house
	await near(h._gardener, Vector2(-26, 8))
	await wait(1.2)
	await pic("qh_room1")
	await use("gardener")
	await read(func() -> bool: return h._running == 0, 40, "qh_m")
	for q: Vector2 in [Vector2(56, 60), Vector2(372, 206)]:
		lv.player.position = h._floor(0).position + q
		await use("thing")
	lv.player.position = lv.get_node("World/Door1").position + Vector2(232, 34)
	await use("cup")
	check("three things", h._got.size() == 3)
	await near(h._gardener, Vector2(-26, 8))
	await use("gardener")
	check("room 1", await read(func() -> bool: return HouseQuest.step() == 3, 40))
	lv.player.position = lv.get_node("World/Door2").position + Vector2(0, 40)
	await wait(1.0)
	await pic("qh_door2")
	lv.player.position = h._floor(1).position + Vector2(208, 180)
	await read(func() -> bool: return h._running == 1 and not h._guests.is_empty() and not h._busy, 30)
	await wait(1.0)
	await pic("qh_night")
	for g in h._guests:
		lv.player.position = g.who.position + Vector2(0, 24)
		await use("hand")
		lv.player._invulnerable = 60.0
		await wait(0.3)
		lead((h._exit_of(1) + Vector2(0, -20) - lv.player.position).normalized())
		for i in 40:
			await wait(0.1)
			if i == 6: await pic("qh_walk")
			lead((h._exit_of(1) + Vector2(0, -6) - lv.player.position).limit_length(1.0))
			if g.gone: break
		lead(Vector2.ZERO)
		check("brought home", g.gone)
	check("room 2", await read(func() -> bool: return HouseQuest.step() == 4, 40))
	lv.player.position = h._floor(2).position + Vector2(208, 180)
	await read(func() -> bool: return h._running == 2 and not h._busy and h._left > 0.0, 30)
	await wait(14.0)
	await pic("qh_years")
	for i in 8:
		if h._running != 2: break
		await wait(5.0)
		print("  candles ", h._flames.filter(func(c: Node) -> bool: return c.lit).size(), " left ", int(h._left))
		for c in h._flames: c.light()
	check("room 3", await read(func() -> bool: return HouseQuest.step() == 5, 40))
	lv.player.position = h._floor(3).position + Vector2(300, 140)
	await wait(1.4)
	await pic("qh_room4")
	await use("sit")
	check("evening", await read(func() -> bool: return get_tree().current_scene is Level and get_tree().current_scene.level_id == "garden", 90, "qh_e"))
	lv = get_tree().current_scene
	if lv.level_id != "garden": return
	var f: ShadowFight = lv.house._fight
	check("shadow", await read(func() -> bool: return f.fighting, 40, "qh_s"))
	await wait(0.6)
	await pic("qh_fight")
	for i in 40:
		f.foe.take_hit(80.0)
		if f.foe.broken: break
	check("second half", await read(func() -> bool: return f.foe.second and f.fighting, 40, "qh_s2"))
	for i in 40: f.foe.take_hit(80.0)
	check("morning", await read(func() -> bool: return HouseQuest.step() == 7 and not lv.house._busy and lv.player.controls_enabled and not is_instance_valid(f.foe), 60, "qh_s3"))
	await wait(4.0)
	await near(lv.get_node("World/BenchSpot"), Vector2(0, 16))
	await pic("qh_bench")
	await use("lantern")
	check("lantern", "last_lantern" in Game.progress.weapons and HouseQuest.step() == 8)
	await go("garden")
	await near(lv.get_node("World/BenchSpot"), Vector2(40, 40))
	await pic("qh_after")

# --- the fights ---------------------------------------------------------------------------------------

func _arena(who: String) -> QuestBoss:
	await go("level_6", "", false)
	Game.progress.letters = 1 if who == "reader" else 4
	Game.progress.house = 0 if who == "reader" else 6
	for k in "abcd": Game.progress["letter_" + k] = 9
	await go("lost_letters" if who == "reader" else "garden", "Stairs" if who == "reader" else "")
	var f: QuestFight = lv.letters.get_children().filter(func(n: Node) -> bool: return n is QuestFight)[0] if who == "reader" else lv.house._fight
	if who == "reader": lv.player.position = f.foe.position + Vector2(0, -170)
	await read(func() -> bool: return f.fighting, 60)
	f.foe._cool["breath"] = 999.0
	return f.foe

func _pictures() -> void:
	var who := OS.get_environment("WHO")
	var foe := await _arena(who)
	var only := OS.get_environment("MOVE")
	for m: String in ["stamp", "bag", "storm", "read", "pant"] if who == "reader" else ["reap", "plant", "call", "step", "dark", "pant"]:
		if only != "" and m not in only.split(","): continue
		foe.second = m == "dark" or OS.get_environment("HALF") == "2"
		foe.act = ""
		foe._cool["breath"] = 999.0
		foe.position = foe.arena.get_center() + Vector2(60, -40)
		lv.player.position = foe.position + Vector2(-110, 40)
		lv.player.state = Player.State.MOVE
		lv.player.health = 100.0
		await wait(0.3)
		foe.start(m, 1.0)
		for i in 9:
			await wait(0.32 if m in ["stamp", "bag", "reap", "pant"] else 0.55)
			lv.player.health = 100.0
			await pic("qx_%s_%d" % [m, i])
		foe.clear()

func _dodge() -> void:
	var who := OS.get_environment("WHO")
	var foe := await _arena(who)
	var p: Player = lv.player
	var only := OS.get_environment("MOVE")
	var mid := foe.arena.get_center()
	var room := foe.arena.grow(40.0)
	for half in 2:
		foe.second = half == 1
		for m: String in ["stamp", "bag", "storm", "read"] if who == "reader" else (["reap", "plant", "call", "step"] + (["dark"] if half else [])):
			if only != "" and m not in only.split(","): continue
			var ok := []
			for spot in 4:
				var tries := 0
				for go_ in 4:
					foe.clear()
					await get_tree().physics_frame
					foe.act = ""
					foe._left = 0
					foe.modulate.a = 1.0
					foe.state = Enemy.State.CHASE
					foe._cool["breath"] = 999.0
					foe.position = mid
					p.position = mid + Vector2.from_angle(spot * TAU / 4.0 + 0.3) * (100.0 if spot % 2 == 0 else 200.0) * Vector2(1, 0.7)
					p.velocity = Vector2.ZERO
					p.health = 100.0
					p.state = Player.State.MOVE
					p._invulnerable = 0.0
					lead(Vector2.ZERO)
					Input.action_press("sprint")
					await get_tree().physics_frame
					foe.start(m, 1.0)
					var t := 0.0
					while t < 14.0:
						await get_tree().physics_frame
						t += 1.0 / 60.0
						foe._cool["breath"] = 999.0
						if t > 0.3 and int(t * 60.0) % 4 == 0: lead(_smart(p, foe, room, go_))
						if p.health < 100.0: break
						if foe.act != m and t > 0.5 and get_tree().get_nodes_in_group("projectiles").is_empty(): break
					if p.health >= 100.0: tries += 1
				ok.append(tries)
			check("%s %-6s unhurt out of 4 from four sides: %s" % ["II" if half else "I ", m, ok], ok.min() >= 1)
	lead(Vector2.ZERO)

## Somebody who looks where he walks.
func _smart(p: Player, foe: QuestBoss, room: Rect2, luck: int) -> Vector2:
	var best := Vector2.ZERO
	var least := INF
	for i in 17:
		var v := Vector2.ZERO if i == 16 else Vector2.from_angle(i * TAU / 16.0)
		var bad := 0.03 * luck * absf(sin(i * 3.7 + luck))
		for s: float in [0.1, 0.25, 0.45, 0.7, 1.0]:
			var at := p.position + v * 200.0 * s
			if not room.has_point(at): bad += 3.0
			var to := DeadFx.flat(at - foe.position)
			if foe.act == "bag" and foe.act_time < 1.0 and to.length() < 170.0: bad += 2.0 * (1.0 - to.length() / 400.0)
			if foe.act == "reap" and to.length() < 250.0 and absf(rad_to_deg(foe._aim.angle_to(to))) < 104.0: bad += 2.0 * (1.0 - to.length() / 500.0)
			for n: Node in get_tree().get_nodes_in_group("projectiles"):
				if n is PaperFx.Wax and DeadFx.flat(at - n.position).length() < 84.0: bad += 3.0
				elif n is ShadeFx.Bed and DeadFx.flat(at - n.position).length() < 74.0: bad += 3.0
				elif n is ShadeFx.Mark and DeadFx.flat(at - n.position).length() < 94.0: bad += 3.0
				elif n is DeadFx.PoolArm and DeadFx.flat(at - n.position).length() < 42.0: bad += 3.0
				elif n is ShadeFx.Follower:
					var q: Vector2 = n.position + Vector2.from_angle(n.way) * n.speed * s * 0.8
					bad += clampf(1.0 - at.distance_to(q) / 90.0, 0.0, 1.0) * 1.5
				elif n is ShadeFx.NoMoon:
					var d := INF
					for l: Vector2 in n.spots: d = minf(d, DeadFx.flat(at - l).length())
					if d > 78.0: bad += 1.0 + d / 300.0
				elif n is PaperFx.LetterRow:
					var side: Vector2 = n.dir.orthogonal()
					var d: Vector2 = at - (n.position + n.dir * n.speed * s)
					if absf(d.dot(n.dir)) < 26.0 and absf(d.dot(side) - n.gap) > n.wide - 20.0: bad += 3.0
					bad += absf((at - n.position).dot(side) - n.gap) / 900.0 if (at - n.position).dot(n.dir) > 0.0 else 0.0
				elif n is PaperFx.Line:
					var d: Vector2 = at - n.position
					if absf(d.y) < 24.0: bad += 1.6
		if bad < least:
			least = bad
			best = v
	return best

func _weapons() -> void:
	await go("level_2", "", false)
	Game.progress.completed.erase("level_2")
	await go("level_2")
	for w: String in ["post_stamp", "last_lantern"]:
		var p := lv.player
		p.give_weapon(w)
		var foes := get_tree().get_nodes_in_group("enemies").filter(func(e: Enemy) -> bool: return e.state != Enemy.State.DOWN).slice(0, 3)
		var mid: Vector2 = foes[0].position + Vector2(-60, 20)
		p.position = mid
		p.camera.reset_smoothing()
		for i in foes.size(): foes[i].position = mid + Vector2(50 + 24 * i, -18 + 22 * i)
		await wait(0.4)
		await pic("qw_%s_0" % w)
		p.mana = 100.0
		p.health = 40.0
		p.aim = Vector2.RIGHT
		p._start_cast()
		check("%s costs 60 mana" % w, is_equal_approx(p.mana, 40.0))
		await wait(0.5)
		await pic("qw_%s_1" % w)
		await wait(1.5)
		await pic("qw_%s_2" % w)
		check("%s holds them" % w, foes.filter(func(e: Enemy) -> bool: return e.held > 0.0 or e.state == Enemy.State.DOWN).size() >= 2)
		print("  health ", p.health)
		await wait(4.5)


func _ink() -> void:
	await go("ashen_7", "", false)
	Game.progress.letters = LettersQuest.Step.BAG
	for down: float in [0.0, 130.0, 260.0]:
		Game.progress.letter_c = 1
		await go("ashen_7")
		await near(lv.get_node("World/WaterText"), Vector2(-60, down))
		check("%d: still on the road side" % int(down), lv._interact_target != null)
		await wait(2.6)
		await pic("qi_%d" % int(down))
		await use("ink")
		check("ink", LettersQuest.at("c") == 2)
	Game.progress.letter_c = 1
	Game.progress.letter_a = 1
	Game.progress.letter_b = 1
	lv.pause_menu.open()
	await wait(0.2)
	await pic("qi_menu")


func _end_of_night() -> void:
	await go("level_6", "", false)
	Game.progress.letters = 4
	Game.progress.house = 6
	for k in "abcd": Game.progress["letter_" + k] = 9
	await go("garden")
	var f: ShadowFight = lv.house._fight
	check("shadow", await read(func() -> bool: return f.fighting, 40, "qn_s"))
	await wait(0.6)
	await pic("qn_fight")
	for i in 40:
		if is_instance_valid(f.foe): f.foe.take_hit(300.0)
	if not f.foe.second and f.foe.broken:
		check("second half", await read(func() -> bool: return f.foe.second and f.fighting, 40, "qn_h"))
		for i in 40: f.foe.take_hit(300.0)
	check("morning", await read(func() -> bool: return HouseQuest.step() == 7 and Game.progress.get("azrael_garden", false) and not lv.house._busy and lv.player.controls_enabled, 120, "qn_a"))
	await wait(0.6)
	await pic("qn_free")
	var he: Node2D = get_tree().get_nodes_in_group("interactable").filter(func(n: Node) -> bool: return n is StorySpot and n.prompt() == "Talk to Azrael")[0]
	await near(he, Vector2(-40, 20))
	await use("azrael")
	await read(func() -> bool: return lv.player.controls_enabled, 10)
	await near(lv.get_node("World/BenchSpot"), Vector2(-20, 16))
	await use("lantern")
	check("lantern", HouseQuest.step() == 8)
	await wait(1.0)
	check("continue goes on with the story", Game.quest_place() == "")
	await go("garden")
	await near(lv.get_node("World/BenchSpot"), Vector2(40, 40))
	await pic("qn_later")
	Game.progress.house = 5
	Game.progress.room = {"level": "old_house"}
	check("continue: " + Game.quest_place(), "old_house" in Game.quest_place())
	await go("old_house")
	await wait(1.0)
	await pic("qn_house")


func _real_save() -> void:
	Game.SAVE_PATH = "user://owner_save.json"      # a copy
	Game.continue_game()
	await wait(3.0)
	lv = get_tree().current_scene
	check("in the house, step %d, weapon %s" % [HouseQuest.step(), Game.progress.weapon], lv.level_id == "old_house" and HouseQuest.step() == 5)
	await pic("qr_house")
	if lv.level_id != "old_house": return
	lv.player.position = lv.get_node("World/Door4").position + Vector2(0, 14)
	lv.player.reset_physics_interpolation()
	await wait(1.0)
	await pic("qr_door4")


func _his_clothes() -> void:
	await go("level_6", "", false)
	Game.progress.letters = 4
	Game.progress.azrael_garden = true
	for k in "abcd": Game.progress["letter_" + k] = 9
	Game.progress.house = 5
	await go("old_house")
	check("not before", not lv.world.get_children().any(func(n: Node) -> bool: return n is StorySpot and n.prompt() == "Take his clothes"))
	Game.progress.house = 8
	await go("old_house")
	var at: Vector2 = lv.house._floor(3).position + Vector2(118, 122)
	lv.player.position = at + Vector2(-26, 22)
	lv.player.reset_physics_interpolation()
	await wait(1.6)
	await pic("qc_room")
	await use("clothes")
	check("you wear them", lv.player.outfit == "olddeath" and "olddeath" in Game.progress.outfits)
	await wait(1.0)
	await pic("qc_on")
	lv.player.take_hit(500.0)
	await wait(1.4)
	await pic("qc_down")
	await go("old_house")
	check("gone when you come back", not lv.world.get_children().any(func(n: Node) -> bool: return n is StorySpot and n.prompt() == "Take his clothes"))
