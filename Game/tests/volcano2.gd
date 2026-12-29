extends "res://tests/ashen.gd"
## Level 2 of the volcano: everything can be reached, key and gate, both halves of the Magma Knight with his films, the escape, the damage afterwards.
## PART=1..4 runs only one of the four parts.

func open(id: String) -> void:
	Game.progress = Game.fresh_progress()
	for n: Dictionary in Game.story():
		if n.id == id:
			break
		Game.progress.completed.append(n.id)
	Game.change_scene("res://scenes/world/%s.tscn" % id)
	await wait(1.5)
	lv = get_tree().current_scene

func pic(n: String) -> void:
	RenderingServer.render_loop_enabled = true
	await wait(0.08)
	await shot(n)
	RenderingServer.render_loop_enabled = false

func _reach(names: Array) -> void:
	var foes := get_tree().get_nodes_in_group("enemies").map(func(e: Enemy) -> Array: return [e.name, e.position])
	lay_all()
	await wait(0.6)
	var seen := floor_from(lv.player.position)
	for f: Array in foes: check("%s stands on free ground (%d)" % [f[0], nearest(seen, f[1])], nearest(seen, f[1]) < 16.0)
	all_near(seen, names, 56.0)

func things() -> Array:
	return lv.get_node("World").get_children().filter(func(n: Node) -> bool: return String(n.name).contains("Text") or String(n.name).begins_with("Potion") or String(n.name).begins_with("Chest") or String(n.name) in ["SunKey", "Gate", "LilyFont"]).map(func(n: Node) -> String: return n.name)

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	var part := OS.get_environment("PART")
	if part in ["", "1"]: await _ruins()
	if part in ["", "2"]: await _knight()
	if part in ["", "3"]: await _escape()
	if part in ["", "4"]: await _damage()

func _ruins() -> void:
	await open("ashen_3")
	await _reach(things())
	var key: Node = lv.get_node("World/SunKey")
	lv.player.position = key.position + Vector2(0, 34)
	await wait(0.2)
	await pic("l2_key")
	key.interact(lv)
	await wait(0.5)
	check("key found, gate opens", lv.quest.step == Quest.Step.DONE)
	lv.player.position = lv.get_node("World/Gate").position + Vector2(0, 70)
	await wait(0.6)
	await pic("l2_gate")

func _knight() -> void:
	await open("ashen_4")
	var fight: MagmaFight = lv.get_node("BossFight")
	var foe: MagmaLord = lv.get_node("World/MagmaLord")
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e != foe: e.take_hit(9999.0)
	lv.player.position = foe.position + Vector2(-60, 230)
	await wait(2.0)
	await pic("l2_meet")
	await skip_talk()
	await wait(0.8)
	await pic("l2_title")
	await wait(3.0)
	check("he fights", fight.part == BossFight.Part.FIGHT and not foe.passive)
	for i in 14:
		await wait(0.7)
		lv.player.health = 100.0
		if i % 2 == 0: await pic("l2_f%d" % (i / 2))
	foe.take_hit(9999.0)
	await wait(0.3)
	check("he breaks at half", foe.broken and foe.health > 0.0 and fight.part == BossFight.Part.SCENE)
	for i in 14:
		await wait(0.95)
		await pic("l2_c%02d" % i)
	for i in 100:
		if fight.part == BossFight.Part.FIGHT: break
		await wait(0.1)
	check("second half with wings", foe.winged and fight.part == BossFight.Part.FIGHT)
	foe._cool.clear()
	foe.start("fly", 1.0)
	for i in 14:
		lv.player.health = 100.0
		await wait(0.45)
		if i < 10: await pic("l2_g%d" % i)
	foe.pose = []
	foe.air = 0.0
	foe.act = ""
	foe.take_hit(9999.0)
	await wait(0.3)
	check("he lies down", foe.state == Enemy.State.DOWN)
	await wait(2.6)
	await pic("l2_down")
	await skip_talk()
	await wait(0.8)
	var film: Node = null
	for c in lv.get_children():
		for k in c.get_children():
			if k is Film: film = k
	check("the film runs", film != null and get_tree().paused)
	for i in 14:
		await pic("l2_e%02d" % i)
		await wait(2.0)
	await wait(4.0)
	check("film over", not get_tree().paused)
	check("the way is open", lv.exit_door() != Vector2.INF)
	await pic("l2_after")
	check("you stand", lv.player.state != Player.State.DOWN)

func _escape() -> void:
	await open("ashen_5")
	var chase: LavaChase = lv.get_node("Chase")
	var from := lv.player.position
	await _reach(things())
	# the shortest way over the free ground, at a little less than sprinting speed
	var seen := floor_from(from)
	var way := path(seen, from, lv.get_node("World/Gate").position)
	check("a way out (%d steps)" % way.size(), way.size() > 100)
	lv.player.position = from
	chase.front = 0.0
	chase.runs = false
	chase._t = 0.0
	var hit := 0
	var gone := 0.0
	var picture := 0
	var at := 0
	while is_inside_tree() and is_instance_valid(lv) and not lv.finished and gone < 60.0:
		await get_tree().physics_frame
		gone += 1.0 / 60.0
		if not is_instance_valid(lv): break
		lv.player.position = lv.player.position.move_toward(way[at], 185.0 / 60.0)
		if lv.player.position.distance_to(way[at]) < 1.0:
			at = mini(at + 1, way.size() - 1)
		if lv.player.health < 100.0:
			hit += 1
			lv.player.health = 100.0
		if gone > picture * 5.0 + 3.0:
			picture += 1
			print("  %4.1f s: %d ahead of the lava" % [gone, chase.far(lv.player.position) - chase.front])
			await pic("l2_r%d" % picture)
	print("  hit ", hit, " times; front ", chase.front if is_instance_valid(chase) else -1.0)
	await wait(5.0)
	await pic("l2_complete")
	await tap("ui_accept")
	await wait(3.0)
	var now: Node = get_tree().current_scene
	print("  now in ", now.scene_file_path)
	await pic("l2_out")
	check("Level 2 complete, and on to the next place", now.scene_file_path.ends_with("ashen_6.tscn"))
	lv = now
	await _reach(things())

func _damage() -> void:
	for id: String in ["ashen_1", "ashen_2", "ashen_3"]:
		await open("ashen_6")
		Game.change_scene("res://scenes/world/%s.tscn" % id)
		await wait(1.6)
		lv = get_tree().current_scene
		check(id + " is a visit", lv.visiting)
		await _reach([])
		var i := 0
		for n: Node in lv.get_node("World").get_children():
			if String(n.scene_file_path).contains("boulder") or String(n.scene_file_path).contains("wreck"):
				lv.player.position = n.position + Vector2(0, 60)
				await wait(0.7)
				await pic("l2_d_%s_%d" % [id, i])
				i += 1
		print("  ", id, " rocks ", i)

const STEP := 8.0

func path(seen: Dictionary, from: Vector2, to: Vector2) -> Array[Vector2]:
	var start := Vector2i(from / STEP)
	var before := {start: start}
	var todo: Array[Vector2i] = [start]
	var end := start
	var k := 0
	while k < todo.size():
		var c := todo[k]
		k += 1
		if (Vector2(c) * STEP).distance_to(to) < (Vector2(end) * STEP).distance_to(to): end = c
		for d: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN, Vector2i(1, 1), Vector2i(-1, 1), Vector2i(1, -1), Vector2i(-1, -1)]:
			if seen.get(c + d, false) and not before.has(c + d):
				before[c + d] = c
				todo.append(c + d)
	var out: Array[Vector2] = []
	while end != start:
		out.push_front(Vector2(end) * STEP)
		end = before[end]
	return out
