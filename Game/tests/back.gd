extends "res://tests/self_test.gd"
## Every way back: walk off the picture where you came in, stand at the gate of the place before, walk on again, and nothing is forgotten.
func _come(id: String) -> Level:
	for i in 60:
		await wait(0.1)
		var l := get_tree().current_scene as Level
		if l and l.level_id == id and l.player and l.player.controls_enabled and not l._moving:
			await wait(0.6)
			return l
	return null
func _stroll(l: Level, to: Vector2, last: String) -> void:
	var p := l.player
	for i in 400:
		if not is_instance_valid(l) or l._moving or l.finished: break
		var d := to - p.position
		for a: Array in [["move_left", d.x < -5], ["move_right", d.x > 5], ["move_up", d.y < -5], ["move_down", d.y > 5]]:
			if a[1]: Input.action_press(a[0])
			else: Input.action_release(a[0])
		if d.length() < 8.0: break
		await get_tree().physics_frame
	for a in ["move_left", "move_right", "move_up", "move_down"]: Input.action_release(a)
	if last != "":
		Input.action_press(last)
		for i in 40:
			await get_tree().physics_frame
			if not is_instance_valid(l) or l._moving: break
		Input.action_release(last)
func _run() -> void:
	RenderingServer.render_loop_enabled = false
	var order: Array = Game.story().filter(func(n: Dictionary) -> bool: return n.scene != "" and Game.level_row(n.id).level != 0 or n.id == "palace")
	var ids: Array = ["level_1", "level_2", "level_3", "level_4", "level_5", "level_6", "level_7", "level_8", "palace"]
	for k in range(1, ids.size()):
		Game.progress = Game.fresh_progress()
		Game.progress.completed = ids.slice(0, k)
		Game.arrival = ""
		Game.change_scene(Game.level_row(ids[k]).scene)
		var l := await _come(ids[k])
		var start := l.player.position
		check(ids[k] + ": you do not walk out by yourself", l != null and not l._moving)
		var foe: Enemy = null
		for e: Enemy in get_tree().get_nodes_in_group("enemies"):
			if foe == null and l.get_node("World").has_node(String(e.name)): foe = e
		var name_of := String(foe.name) if foe else ""
		if foe: foe.lay_down()
		var goal: Vector2 = {"palace": Vector2(321, 1724), "level_3": Vector2(180, 1780), "level_2": Vector2(24, 1750), "level_4": Vector2(24, 1724), "level_5": Vector2(24, 1690), "level_6": Vector2(24, 1700)}.get(ids[k], Vector2(24, start.y))
		await _stroll(l, goal, l.WAYS_BACK[ids[k]][1])
		var b := await _come(ids[k - 1])
		check("%s: back in %s" % [ids[k], ids[k - 1]], b != null)
		if b == null: continue
		var at := b.player.position
		check("   in front of the gate, as it was left", b.visiting and at.distance_to(b._gate_side()) < 3.0 and not b.player.test_move(b.player.global_transform, Vector2.ZERO))
		RenderingServer.render_loop_enabled = true
		await wait(0.2); await shot("back_" + ids[k - 1])
		RenderingServer.render_loop_enabled = false
		var road: bool = ids[k - 1] == "level_4"
		await _stroll(b, at + (Vector2(120, 0) if road else Vector2(0, -90)), "")
		var again := await _come(ids[k])
		check("   and on again to %s" % ids[k], again != null)
		if again and name_of != "":
			check("   " + name_of + " is still on his knees", (again.get_node("World/" + name_of) as Enemy).state == Enemy.State.DOWN)
	Game.progress = Game.fresh_progress(); Game.progress.completed = ids.slice(0, 5)
	Game.change_scene("res://scenes/world/secret_1.tscn")
	var s := await _come("secret")
	await _stroll(s, Vector2(24, 1735), "move_left")
	check("secret place: back at the boat", await _come("level_5") != null)
