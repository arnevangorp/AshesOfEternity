extends "res://tests/volcano2.gd"
## Third island, level 1. PART=1 the shore, 2 the houses, 3 the road, 4 the one before you, 5 the star room, 6 Vorath's attacks (MOVE=name)

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	var part := OS.get_environment("PART")
	if part in ["", "1"]: await _shore()
	if part in ["", "2"]: await _rooms("hollow_1")
	if part in ["", "3"]: await _road()
	if part in ["", "4"]: await _mirror()
	if part in ["", "5"]: await _star()
	if part in ["", "6"]: await _every_attack()
	if part == "7": await _dodging()
	if part == "8": await _old_save()

func things() -> Array:
	return lv.get_node("World").get_children().filter(func(n: Node) -> bool: return n is Node2D and (n.is_in_group("interactable") or String(n.name).begins_with("Potion") or String(n.name).ends_with("Door") or String(n.name) in ["Gate", "LilyFont"])).map(func(n: Node) -> String: return n.name)

func at(p: Vector2, n: String) -> void:
	lv.player.position = p
	lv.player.camera.reset_smoothing()
	await wait(0.5)
	await pic(n)

func _shore() -> void:
	await open("hollow_1")
	await wait(3.0)
	await pic("ho1_start")
	print("things: ", things())
	await _reach(things())
	var q: Quest = lv.quest
	q.step = Quest.Step.BUSY
	if OS.get_environment("Q") != "":
		await at(lv.get_node("World/Fisher").position + Vector2(-90, 14), "ho1_fisher")
		return
	for l: HollowLantern in get_tree().get_nodes_in_group("lanterns"):
		check("%s can be lit" % l.name, l.prompt().begins_with("Light"))
		lv.player.position = l.position + Vector2(10, 40)
		await wait(0.4)
		l.interact(lv)
		await wait(0.6)
		await pic("ho1_%s" % l.name)
	check("all lanterns: back to the keeper", q.step == Quest.Step.BACK)
	q.step = Quest.Step.DONE
	lv.try_gate()
	await at(lv.get_node("World/Gate").position + Vector2(0, 90), "ho1_gate")
	await at(lv.get_node("World/Fisher").position + Vector2(40, 10), "ho1_fisher")

func _rooms(id: String) -> void:
	await open(id)
	lay_all()
	for d: Node in lv.get_node("World").get_children():
		if not String(d.name).ends_with("Door"): continue
		lv.player.position = d.position + Vector2(0, 14)
		await wait(0.2)
		lv.enter_house(d)
		await wait(1.6)
		check("%s: inside" % d.name, lv.inside != null)
		await pic("ho_%s_%s" % [id, d.name])
		lv.leave_house()
		await wait(1.6)

func _road() -> void:
	await open("hollow_2")
	await wait(2.0)
	await pic("ho2_start")
	await _reach(things())
	for n: String in ["Slab", "BossStart", "Sentinel", "House1Door", "House10Door"]:
		await at(lv.get_node("World/" + n).position + Vector2(20, 60), "ho2_" + n)
	lv.player.give_weapon("star_asleep")
	var slab: SwordSlab = lv.get_node("World/Slab")
	await at(slab.position + Vector2(0, 40), "ho2_slab0")
	check("slab asks for the sword", slab.prompt().begins_with("Put"))
	slab.interact(lv)
	await wait(1.6)
	await pic("ho2_slab1")
	await wait(4.5)
	await pic("ho2_slab2")
	check("slab is open", slab.is_open and lv.player.controls_enabled)

func _mirror() -> void:
	await open("hollow_2")
	var foe: OneBefore = lv.get_node("World/OneBefore")
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e != foe: e.lay_down()
	lv.player.give_weapon(OS.get_environment("WEAPON") if OS.get_environment("WEAPON") != "" else "star_asleep")
	lv.player.position = lv.get_node("World/BossStart").position
	await wait(0.6)
	lv.player.position = foe.position + Vector2(0, 150)
	await wait(1.2)
	await pic("ho4_talk")
	for i in 12:
		if lv.dialogue.visible: lv._close_dialogue()
		await wait(0.25)
	await wait(2.6)
	check("he fights", foe.me != null and not foe.passive)
	var seen := {}
	for i in 46:
		await wait(0.5)
		if i == 22: foe.health = foe.max_health * 0.4
		seen[foe.act] = true
		lv.player.health = 100.0
		if i % 3 == 0: await pic("ho4_f%02d" % i)
	print("moves seen: ", seen.keys())
	foe.take_hit(9999.0)
	if foe.state != Enemy.State.DOWN:
		await wait(1.0)
		foe.me.modulate.a = 1.0
		foe.take_hit(9999.0)
	await wait(2.9)
	await pic("ho4_down")
	for i in 14:
		if lv.dialogue.visible: lv._close_dialogue()
		await wait(0.25)
	await wait(1.0)
	await pic("ho4_after")
	check("the way is free", lv.get_node("World/Gate").is_open)

func _talk_on(times := 16) -> void:
	for i in times:
		if lv.dialogue.visible: lv._close_dialogue()
		await wait(0.25)

func _star() -> void:
	await open("hollow_star")
	lv.player.give_weapon("star_asleep")
	await wait(1.0)
	await pic("ho5_room")
	var star: FirstStar = lv.get_node("World/Star")
	lv.player.position = star.position + Vector2(10, 30)
	await wait(0.8)
	check("star can be touched", star.prompt() != "")
	await pic("ho5_altar")
	star.interact(lv)
	for i in 6:
		await wait(0.75)
		await pic("ho5_touch%d" % i)
	if OS.get_environment("FILM") != "":
		for i in 16:
			await wait(2.6)
			await pic("ho5_film%02d" % i)
	for f: Node in lv.find_children("*", "Film", true, false): f._leave()
	for i in 9:
		await wait(1.0)
		if i % 3 == 0: await pic("ho5_sky%02d" % i)
	while lv.dialogue.visible or lv.fight.part != BossFight.Part.FIGHT:
		lv._close_dialogue()
		await wait(0.2)
		lv.player.health = 100.0
	var foe: Vorath = lv.get_node("World/Vorath")
	check("he fights", lv.fight.part == BossFight.Part.FIGHT and lv.player.controls_enabled)
	foe.start("pant", 0.0)
	foe.take_hit(9999.0)
	await wait(2.4)
	await pic("ho5_break0")
	for i in 13:
		await wait(1.9)
		await pic("ho5_break%02d" % (i + 1))
	await wait(4.0)
	check("second half", foe.lit and lv.fight.part == BossFight.Part.FIGHT)
	foe.air = 0.0
	foe._wide = 1.0
	foe.start("pant", 0.0)
	foe.take_hit(9999.0)
	lv.player.health = 100.0
	for i in 21:
		await wait(1.0)
		lv.player.health = 100.0
		if i % 3 == 0: await pic("ho5_last%02d" % i)
	check("then he has nothing left", foe.act == "pant" and foe.ending)
	foe.take_hit(9999.0)
	await wait(3.0)
	await pic("ho5_down")
	await wait(1.4)
	while lv.dialogue.visible:
		lv._close_dialogue()
		await wait(0.15)
	for i in 15:
		await wait(0.8)
		await pic("ho5_gift%02d" % i)
	await wait(1.0)
	check("star eater and cloak", lv.player.weapon_data().id == "star_eater" and lv.player.outfit == "cosmic" and Game.is_done("hollow_secret"))
	await pic("ho5_end")
	while lv.fight._door == null: await wait(0.3)
	await wait(1.5)
	await pic("ho5_door")
	lv.player.position = lv.fight._door.position + Vector2(4, 4)
	await wait(4.0)
	lv = get_tree().current_scene
	check("back on the long road", lv.level_id == "hollow_2")
	await pic("ho5_road")
	lv.map.open(lv.level_id)
	await wait(1.5)
	await pic("ho5_map")
	lv.map.close()
	await wait(0.4)
	lv.travel("res://scenes/world/hollow_star.tscn")
	await wait(3.0)
	lv = get_tree().current_scene
	await pic("ho5_again")
	check("nothing left to touch", lv.get_node("World/Star").prompt() == "" and lv.visiting)
	lv.player.position = Vector2(832, 1090)
	Input.action_press("move_down")
	await wait(3.0)
	Input.action_release("move_down")
	check("out through the door", get_tree().current_scene.level_id == "hollow_2")

func _every_attack() -> void:
	await open("hollow_star")
	var foe: Vorath = lv.get_node("World/Vorath")
	var f: VorathFight = lv.fight
	f._go_in(false)
	f._scene(false)
	f.part = BossFight.Part.FIGHT
	lv.hud.boss = foe
	lv.look_at_spot = Vector2.INF
	foe.passive = false
	var p: Player = lv.player
	var only := OS.get_environment("MOVE")
	var list := ["cuts", "fling", "thrust", "plant", "hole", "doors", "chart", "seek", "pull", "FAST", "MIRROR", "PLANETS", "SKY", "SUN"]
	for m: String in list:
		if only != "" and m.to_lower() != only: continue
		if m == m.to_upper() and not foe.lit:
			foe.lit = true
			foe.turn_to_sky()
			f._sky.change(0.1)
		foe.act = ""
		foe._cool["breath"] = 99.0
		foe.position = f._sky.position + Vector2(-60, 0)
		p.position = f._sky.position + Vector2(100, 60)
		await wait(0.4)
		foe.start(m.to_lower(), 1.0)
		for i in 9:
			await wait(0.42 if m not in ["PLANETS", "SUN", "SKY", "hole", "pull"] else 0.75)
			p.health = 100.0
			await pic("ho6_%s_%d" % [m.to_lower(), i])
		foe._clear()
		foe.air = 0.0

func lead(v: Vector2) -> void:
	for q: Array in [["move_left", -v.x], ["move_right", v.x], ["move_up", -v.y], ["move_down", v.y]]:
		if q[1] > 0.38: Input.action_press(q[0])
		else: Input.action_release(q[0])

## Every attack from four places with ten or more ways to run, 0.35 s after it begins. The last way is somebody who has seen the attack before.
func _dodging() -> void:
	await open("hollow_star")
	var foe: Vorath = lv.get_node("World/Vorath")
	var f: VorathFight = lv.fight
	f._go_in(false)
	f._scene(false)
	foe.passive = false
	var p: Player = lv.player
	var only := OS.get_environment("MOVE")
	for half in 2:
		foe.lit = half == 1
		for m: String in (["cuts", "fling", "thrust", "plant", "hole", "doors", "chart", "seek", "pull"] if half == 0 else ["cuts", "fast", "fling", "thrust", "plant", "hole", "doors", "chart", "seek", "pull", "mirror", "planets", "sky", "sun", "last"]):
			if only != "" and m not in only.split(","): continue
			var row := []
			var hits := []
			var how := []
			for spot in 4:
				var from := Vector2.from_angle(spot * TAU / 4.0 + 0.3) * (110.0 if spot % 2 == 0 else 200.0) * Vector2(1, 0.75)
				var safe := 0
				for way in ([10] if m == "last" else range(11)):
					var n_hits := 0
					foe._clear()
					await get_tree().physics_frame
					foe.act = ""
					foe._left = 0
					foe.air = 0.0
					foe._wide = 1.0
					foe.state = Enemy.State.CHASE
					foe._cool["breath"] = 999.0
					foe.position = f._sky.position
					f._sky.size_now = 1.0
					p.position = f._sky.position + from
					p.velocity = Vector2.ZERO
					p.health = 100.0
					p.state = Player.State.MOVE
					p._invulnerable = 0.0
					lead(Vector2.ZERO)
					Input.action_press("sprint")
					await get_tree().physics_frame
					foe.start(m, 1.0)
					var t := 0.0
					while t < 21.0:
						await get_tree().physics_frame
						t += 1.0 / 60.0
						foe._cool["breath"] = 999.0
						if t > 0.35:
							if way < 8: lead(Vector2.from_angle(way * TAU / 8.0 + (TAU / 4.0 if t > 2.2 else 0.0)))
							elif way < 10:
								var off := p.position - foe.position
								var side := off.normalized().orthogonal() * (1.0 if way == 8 else -1.0)
								lead((side + off.normalized() * clampf((197.0 - off.length()) / 70.0, -0.8, 0.8)).normalized())
							else: lead(_clever(m, p, foe, f))
						if p.health < 100.0 and m == "last":
							n_hits += 1
							p.health = 100.0
						if p.health < 100.0: break
						if foe.act != m and t > 0.5 and get_tree().get_nodes_in_group("projectiles").is_empty(): break
					if m == "last": hits.append(n_hits)
					if p.health >= 100.0:
						safe += 1
						if way == 10: how.append(spot)
					if not is_inside_tree(): return
				row.append(safe)
			check("%s %-7s safe ways out of 11: %s   clever: %s %s" % ["II" if half else "I ", m, row, how, hits], row.min() >= 1)
	lead(Vector2.ZERO)

## Looks half a second ahead in 17 directions and takes the one where nothing is.
func _clever(m: String, p: Player, foe: Vorath, f: VorathFight) -> Vector2:
	var best := Vector2.ZERO
	var least := INF
	for i in 17:
		var v := Vector2.ZERO if i == 16 else Vector2.from_angle(i * TAU / 16.0)
		var bad := 0.0
		for s: float in [0.12, 0.3, 0.55, 0.9]:
			var at := p.position + v * 200.0 * s
			if not f._sky.is_inside(at, 0.96): bad += 6.0
			for n: Node2D in get_tree().get_nodes_in_group("projectiles"):
				bad += _risk(n, at, s) * (1.3 - s)
			if m in ["cuts", "fast", "doors"]: bad += clampf((215.0 - at.distance_to(foe.position)) / 60.0, 0.0, 3.0)
			if foe.act == "thrust":
				var d := at - foe.position
				bad += 4.0 if absf(d.cross(foe._aim)) < 50.0 and d.dot(foe._aim) > -60.0 else 0.0
			if foe.act == "sky" and foe._step == 1 and foe.act_time > 0.7: bad += 5.0 if StarFx.flat(at - foe.position).length() < 104.0 else 0.0
			bad += at.distance_to(f._sky.position) / 2600.0
		if bad < least:
			least = bad
			best = v
	return best

func _risk(n: Node2D, at: Vector2, s: float) -> float:
	if n is StarFx.Cut:
		return 3.0 if StarFx.flat(at - Geometry2D.get_closest_point_to_segment(at, n.position, n.position + n.to)).length() < n.half + 14.0 else 0.0
	if n is StarFx.Chart:
		for q: Vector2 in n.stars:
			if StarFx.flat(at - q).length() < 42.0: return 3.0
		for l: Array in n.links:
			if StarFx.flat(at - Geometry2D.get_closest_point_to_segment(at, n.stars[l[0]], n.stars[l[1]])).length() < 24.0: return 3.0
	if n is StarFx.Fall: return 3.0 if StarFx.flat(at - n.position).length() < n.radius + 14.0 else 0.0
	if n is GroundBlast: return 4.0 if StarFx.flat(at - n.position).length() < 96.0 else 0.0
	if n is StarFx.Halo:
		var d := StarFx.flat(at - n.position)
		if n.hit or d.length() < n.r - 8.0: return 0.0
		var off := absf(angle_difference(d.angle(), n.gap + n.turn * s))
		return clampf((off - n.open + 0.15) * 3.0, 0.0, 3.0) * clampf(1.6 - (d.length() - n.r) / 260.0, 0.0, 1.6)
	if n is StarFx.Sickle:
		var d: Vector2 = at - n.position
		return 3.0 if absf(d.cross(n.dir)) < n.half + 16.0 and d.dot(n.dir) > -20.0 and d.dot(n.dir) < 330.0 * (s + 0.4) else 0.0
	if n is StarFx.Seekers:
		var r := 0.0
		for q: Array in n.left:
			if q[1] >= 1:
				var d: Vector2 = at + Vector2(0, -14) - q[3]
				if absf(d.cross(q[4])) < 28.0 and d.dot(q[4]) > -10.0: r += 2.5
		return r
	if n is StarFx.Drift:
		var r := 0.0
		for l: Array in n.lanes:
			if n.t > l[1] and absf(at.y - n._y(l[0])) < 26.0 and (n._x(l) - at.x) * n.way.x < 40.0: r = 3.0
		return r
	if n is StarFx.Planets:
		return clampf(absf(StarFx.flat(at - n.position).length() - 197.0) / 14.0, 0.0, 4.0)
	if n is StarFx.Sun:
		var near := 999.0
		for q: Vector2 in n.stones: near = minf(near, (at - n.position).distance_to(q + q.normalized() * 60.0))
		return near / 60.0
	if n is StarFx.Double:
		var d: Vector2 = at - n.position
		return 3.0 if absf(d.cross(n.dir)) < 46.0 and d.dot(n.dir) > -50.0 else 0.0
	if n is StarHole: return clampf((210.0 - at.distance_to(n.position)) / 40.0, 0.0, 5.0)
	return 0.0

## A save from before Vorath (SAVE=path): the long road is a visit, the slab still takes the sword and leads to him.
func _old_save() -> void:
	Game.progress = Game.fresh_progress()
	Game.progress.merge(JSON.parse_string(FileAccess.get_file_as_string(OS.get_environment("SAVE"))), true)
	Game.dress_up()
	Game.change_scene("res://scenes/world/hollow_2.tscn")
	await wait(3.0)
	lv = get_tree().current_scene
	var slab: SwordSlab = lv.find_children("*", "SwordSlab", true, false)[0]
	check("road is a visit", lv.visiting)
	lv.player.position = slab.position + Vector2(0, 24)
	await wait(0.6)
	check("slab asks for the sword", slab.prompt() != "")
	slab.interact(lv)
	await wait(6.0)
	check("open", slab.is_open)
	lv.player.position = slab.position + Vector2(0, -6)
	Input.action_press("move_up")
	await wait(3.0)
	Input.action_release("move_up")
	lv = get_tree().current_scene
	check("the star waits", lv.level_id == "hollow_secret" and lv.get_node("World/Star").prompt() != "")
