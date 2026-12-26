extends "res://tests/self_test.gd"
## Can you walk to every spot of the missions? Flood fill with the player's own body.
func _run() -> void:
	RenderingServer.render_loop_enabled = false
	Game.progress = Game.fresh_progress()
	for n: Dictionary in Game.islands[0].nodes: Game.progress.completed.append(n.id)
	Game.progress.mission = "done"
	Errands.row()
	var jobs := {}
	for r: Dictionary in Errands.words.steps:
		if r.has("at"): jobs[Game.level_row(r.place).scene] = jobs.get(Game.level_row(r.place).scene, []) + [[r.id, Vector2(r.at[0], r.at[1])]]
	for c: Vector2 in Errands.CHAINS + [Errands.TREE]: jobs["res://scenes/world/secret_1.tscn"].append(["chain", c])
	jobs["res://scenes/world/level_4.tscn"] = [["stone", Errands.STONE]]
	for path: String in jobs:
		Game.change_scene(path)
		await wait(2.0)
		var lv: Level = get_tree().current_scene
		for e in get_tree().get_nodes_in_group("enemies"): e.queue_free()
		await wait(0.2)
		var space := lv.player.get_world_2d().direct_space_state
		var q := PhysicsShapeQueryParameters2D.new()
		q.shape = lv.player.get_node("Shape").shape
		q.collision_mask = lv.player.collision_mask
		q.exclude = [lv.player.get_rid()]
		var off: Vector2 = lv.player.get_node("Shape").position
		var seen := {}
		var todo: Array[Vector2i] = [Vector2i(lv.player.position / 8.0)]
		if lv.has_node("World/GoldSpot"): todo = [Vector2i(lv.get_node("World/GoldSpot").position / 8.0)]
		seen[todo[0]] = true
		while not todo.is_empty():
			var c: Vector2i = todo.pop_back()
			for d: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
				var n := c + d
				if seen.has(n) or n.x < 0 or n.y < 0 or n.x * 8 > lv.level_size.x or n.y * 8 > lv.level_size.y: continue
				q.transform = Transform2D(0.0, Vector2(n) * 8.0 + off)
				seen[n] = space.intersect_shape(q, 1).is_empty()
				if seen[n]: todo.append(n)
		for j: Array in jobs[path]:
			var best := 9999.0
			for c: Vector2i in seen:
				if seen[c]: best = minf(best, (Vector2(c) * 8.0).distance_to(j[1]))
			if lv.level_id == "level_4": print("hole ", get_tree().get_nodes_in_group("interactable").map(func(n): return [n.name, n.position]).slice(0, 12))
			check("%s %s %s: nearest step %d px" % [path.get_file(), j[0], j[1], best], best < 40.0)
	for r: Dictionary in Errands.words.steps:
		for k in ["goal", "goal_lock", "goal_cave", "fight", "ghosts", "stones", "more", "free", "take", "shield"]:
			if r.has(k):
				for l in Objective.lines_of(r[k]):
					if UiKit.BODY.get_string_size(l, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x > 440: print("LONG ", l)
