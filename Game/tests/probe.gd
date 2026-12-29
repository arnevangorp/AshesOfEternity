extends "res://tests/hollow.gd"
## Which points of a place can you reach. WHERE = "level,x,y,name;..." prints the nearest point you can stand on; FREE = "level,count" gives open points far from each other.

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	var last := ""
	var seen := {}
	for row: String in OS.get_environment("WHERE").split(";", false):
		var w := row.split(",")
		if w[0] != last:
			last = w[0]
			Game.progress = Game.fresh_progress()
			for n: Dictionary in Game.story():
				if n.id.begins_with("hollow_3"): break
				Game.progress.completed.append(n.id)
			Game.progress.completed.append("hollow_secret")
			Game.progress.mission = "done"
			Game.change_scene("res://scenes/world/%s.tscn" % w[0])
			await wait(1.4)
			lv = get_tree().current_scene
			for e: Node in get_tree().get_nodes_in_group("enemies"): e.collision_layer = 0
			seen = floor_from(lv.player.position)
			print(w[0], " start ", lv.player.position, " floor ", seen.size())
		if w[1] == "free":
			var got: Array[Vector2] = []
			var keys: Array = seen.keys().filter(func(c: Vector2i) -> bool: return seen[c])
			seed(5)
			for i in 4000:
				var c: Vector2i = keys.pick_random()
				var p := Vector2(c) * 8.0
				var open_ := true
				for d: Vector2i in [Vector2i(4, 0), Vector2i(-4, 0), Vector2i(0, 4), Vector2i(0, -4)]: open_ = open_ and seen.get(c + d, false)
				if open_ and got.all(func(q: Vector2) -> bool: return q.distance_to(p) > float(w[3])): got.append(p)
				if got.size() >= int(w[2]): break
			print("  free ", got)
			continue
		var at_ := Vector2(float(w[1]), float(w[2]))
		var best := Vector2.INF
		for c: Vector2i in seen:
			if seen[c] and (Vector2(c) * 8.0).distance_to(at_) < best.distance_to(at_): best = Vector2(c) * 8.0
		print("  %s %s -> %s (%.0f)" % [w[3], at_, best, best.distance_to(at_)])
