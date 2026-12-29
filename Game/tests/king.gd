extends "res://tests/volcano2.gd"
## Level 4 of the volcano. PART=1 stairs, 2 castle, 3 cold cave and axe, 4 the King with his films, 5 can every attack be dodged by somebody who only runs

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	var part := OS.get_environment("PART")
	if part in ["", "1"]: await _stairs()
	if part in ["", "2"]: await _castle()
	if part in ["", "3"]: await _cave()
	if part in ["", "4"]: await _lord()
	if part in ["", "5"]: await _dodging()

func film() -> Film:
	for c in lv.get_children():
		for k in c.get_children():
			if k is Film: return k
	return null

func _stairs() -> void:
	await open("ashen_8")
	check("opening film", film() != null)
	for i in 6:
		await pic("k1_film%d" % i)
		await wait(2.3)
	await wait(2.0)
	check("film over", film() == null and not get_tree().paused)
	await _reach(things())
	for q: Array in [["a", 1672, 5200], ["b", 1672, 4400], ["c", 1672, 3270], ["d", 1672, 2300], ["e", 1672, 1250], ["f", 3200, 3180]]:
		lv.player.position = Vector2(q[1], q[2])
		lv.player.camera.reset_smoothing()
		await wait(0.5)
		await pic("k1_%s" % q[0])
	lv.player.position = lv.get_node("World/Gate").position + Vector2(0, 90)
	lv.player.camera.reset_smoothing()
	await wait(1.6)
	await pic("k1_gate")
	check("gate is open", lv.get_node("World/Gate").is_open)

func _castle() -> void:
	await open("ashen_boss")
	await pic("k2_start")
	var names := things()
	names.erase("Gate")
	await _reach(names)
	for q: Array in [["hall", 758, 560], ["forge", 270, 230], ["beds", 280, 480], ["store", 606, 200], ["arms", 960, 200], ["map", 1032, 700], ["long", 200, 626], ["train", 320, 740], ["stairs", 1419, 625], ["arena", 1419, 430], ["door", 1500, 330], ["balcony", 758, 180]]:
		lv.player.position = Vector2(q[1], q[2]) * 3.64
		lv.fight.ring = Rect2()
		lv.player.camera.reset_smoothing()
		await wait(0.4)
		await pic("k2_%s" % q[0])

func _cave() -> void:
	await open("ashen_boss")
	lay_all()
	var rock: ColdRock = lv.get_node("World/ColdRock")
	lv.player.position = rock.position + Vector2(120, 30)
	lv.player.camera.reset_smoothing()
	await wait(0.4)
	await pic("k3_rock")
	for i in 5: rock.take_hit(14.0)
	await wait(0.6)
	check("rock is broken", rock.is_open)
	await pic("k3_hole")
	lv.player.position = rock.position + Vector2(0, -50)
	hold("move_up", true)
	await wait(1.2)
	hold("move_up", false)
	check("in the cave", lv.inside != null)
	await wait(0.6)
	await pic("k3_in")
	var axe: Node2D = lv.inside.get_node("Axe")
	var size: Vector2i = lv.level_size
	lv.level_size = Vector2i(14000, 1200)
	var seen := floor_from(lv.player.global_position)
	lv.level_size = size
	check("axe can be reached (%d)" % nearest(seen, axe.global_position), nearest(seen, axe.global_position) < 70.0)
	lv.player.global_position = axe.global_position + Vector2(0, 40)
	await wait(0.7)
	await pic("k3_axe")
	axe.interact(lv)
	await wait(0.6)
	check("you have the axe", "water_axe" in Game.progress.weapons)
	for i in 30:
		if lv.player.weapon_data().get("id", "") == "water_axe": break
		lv.player.next_weapon()
	await wait(3.0)
	await pic("k3_have")
	lv.player.aim = Vector2.RIGHT
	lv.player.mana = 100.0
	await tap("ability")
	for i in 6:
		await wait(0.1)
		await pic("k3_water%d" % i)
	lv.player.global_position = lv.inside.global_position + lv.inside.exit_point + Vector2(-20, 0)
	hold("move_right", true)
	await wait(1.5)
	hold("move_right", false)
	check("out again", lv.inside == null)
	await wait(0.5)
	await pic("k3_out")

func _lord() -> void:
	await open("ashen_boss")
	var fight: VolcanoFight = lv.get_node("BossFight")
	var foe: VolcanoKing = lv.get_node("World/King")
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e != foe: e.take_hit(9999.0)
	lv.player.position = foe.position + Vector2(-20, 420)
	await wait(0.5)
	for i in 5:
		await wait(1.7)
		await pic("k4_wake%d" % i)
	await wait(2.5)
	await pic("k4_meet")
	await skip_talk()
	await wait(0.9)
	await pic("k4_title")
	await wait(3.5)
	check("he fights", fight.part == BossFight.Part.FIGHT and not foe.passive)
	for i in 12:
		await wait(0.5)
		lv.player.health = 100.0
		await pic("k4_f%02d" % i)
	foe.act = ""
	foe.pose = []
	foe.air = 0.0
	foe.take_hit(9999.0)
	await wait(0.3)
	check("he breaks at half", foe.broken and foe.health > 0.0 and fight.part == BossFight.Part.SCENE)
	for i in 26:
		await wait(0.55)
		await pic("k4_c%02d" % i)
	for i in 100:
		if fight.part == BossFight.Part.FIGHT: break
		await wait(0.1)
	check("second half", foe.lit and fight.part == BossFight.Part.FIGHT)
	for m: String in ["ground", "burn", "rain", "sun"]:
		foe._cool.clear()
		foe.start(m, 1.0)
		for i in (12 if m == "sun" else 7):
			lv.player.health = 100.0
			await wait(0.42)
			await pic("k4_%s%02d" % [m, i])
	foe.pose = []
	foe.air = 0.0
	foe.act = ""
	foe.take_hit(9999.0)
	await wait(0.3)
	check("he lies down", foe.state == Enemy.State.DOWN)
	await wait(2.6)
	await pic("k4_down")
	await skip_talk()
	await wait(1.5)
	check("door is open", lv.get_node("World/Gate").is_open)
	lv.player.position = lv.get_node("World/Gate").position + Vector2(0, 60)
	lv.player.camera.reset_smoothing()
	await wait(0.6)
	await pic("k4_door")
	hold("move_up", true)
	await wait(1.0)
	hold("move_up", false)
	check("level is over", lv.finished)
	await wait(1.5)
	check("the boat", film() != null)
	for i in 26:
		await wait(3.0)
		await pic("k5_%02d" % i)
	await wait(6.0)
	await pic("k5_complete")

func lead(v: Vector2) -> void:
	for q: Array in [["move_left", -v.x], ["move_right", v.x], ["move_up", -v.y], ["move_down", v.y]]:
		if q[1] > 0.38: Input.action_press(q[0])
		else: Input.action_release(q[0])

## Every attack, from eight places, with ten ways to run. He starts to run 0.35 seconds after the attack begins. How many ways are safe?
func _dodging() -> void:
	await open("ashen_boss")
	var fight: VolcanoFight = lv.get_node("BossFight")
	var foe: VolcanoKing = lv.get_node("World/King")
	fight.ring = Rect2()
	fight.set_physics_process(false)
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e != foe: e.queue_free()
	for n in lv.get_node("World").get_children():
		if String(n.name).begins_with("Potion"): n.queue_free()
	await wait(0.3)
	foe.aware = true
	var p: Player = lv.player
	var only := OS.get_environment("MOVE")
	for m: String in ["fists", "step", "charge", "ground", "burn", "rain", "sun"]:
		if only != "" and m != only: continue
		var row := []
		for spot in 6:
			var from := Vector2.from_angle(spot * TAU / 6.0 + 0.2) * (105.0 if spot % 2 == 0 else 190.0) * Vector2(1, 0.8)
			var safe := 0
			for way in 10:
				foe.lit = m in ["ground", "burn", "rain", "sun"]
				foe.cold = false
				foe.act = ""
				foe.air = 0.0
				foe.state = Enemy.State.IDLE
				foe.position = fight.middle
				foe.passive = false
				p.position = fight.middle + from
				p.velocity = Vector2.ZERO
				p.health = 100.0
				p._invulnerable = 0.0
				p.controls_enabled = true
				lead(Vector2.ZERO)
				Input.action_press("sprint")
				await get_tree().physics_frame
				foe.start(m, 1.0)
				var t := 0.0
				var hit := false
				while t < 6.5:
					await get_tree().physics_frame
					t += 1.0 / 60.0
					if t > 0.35:
						if way < 8: lead(Vector2.from_angle(way * TAU / 8.0))
						else:
							var off := p.position - fight.middle
							var side := off.normalized().orthogonal() * (1.0 if way == 8 else -1.0)
							lead((side + off.normalized() * clampf((185.0 - off.length()) / 90.0, -0.8, 0.8)).normalized())
					if p.health < 100.0:
						hit = true
						break
					if foe.act != m and foe.act != "" or (foe.act == "" and t > 0.3): break
				foe.passive = true
				foe.act = ""
				for q: Node in get_tree().get_nodes_in_group("projectiles"): q.queue_free()
				for q: Node in lv.get_node("World").get_children():
					if q is LavaFist or q is SunWave or q is GroundFire or q is GroundBlast or q is SkyDrop: q.queue_free()
				if not hit: safe += 1
				if not is_inside_tree(): return
			row.append(safe)
		check("%-7s safe ways out of 10, from six places: %s" % [m, row], row.min() >= 1)
	lead(Vector2.ZERO)
