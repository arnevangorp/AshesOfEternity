extends "res://tests/landing.gd"
## Which scripts cost time in a place, when nothing is drawn, and what drawing costs per kind. PLACE=a,b

func _run() -> void:
	Engine.max_fps = 0
	for id: String in OS.get_environment("PLACE").split(","):
		await go_to(id, 2)
		await wait(2.0)
		RenderingServer.render_loop_enabled = false
		var kinds := {}
		var todo: Array[Node] = [lv]
		while not todo.is_empty():
			var n: Node = todo.pop_back()
			todo.append_array(n.get_children())
			var s: Script = n.get_script()
			var k: String = s.resource_path.get_file() if s else n.get_class()
			if n.is_processing() or n.is_physics_processing() or (n is AnimatedSprite2D):
				if not kinds.has(k): kinds[k] = []
				kinds[k].append(n)
		var base := await _ms()
		print("== %s  all: %.2f ms" % [id, base])
		var out := []
		for k: String in kinds:
			for n: Variant in kinds[k].filter(func(q: Variant) -> bool: return is_instance_valid(q)): n.process_mode = Node.PROCESS_MODE_DISABLED if k not in ["level.gd", "player.gd"] else n.process_mode
			var now := await _ms()
			out.append([base - now, k, kinds[k].size()])
			for n: Variant in kinds[k].filter(func(q: Variant) -> bool: return is_instance_valid(q)): n.process_mode = Node.PROCESS_MODE_INHERIT if k not in ["level.gd", "player.gd"] else n.process_mode
		out.sort_custom(func(a: Array, b: Array) -> bool: return a[0] > b[0])
		for q: Array in out.slice(0, 9): print("   %.2f ms  %s x%d" % q)
		RenderingServer.render_loop_enabled = true

func _ms() -> float:
	await get_tree().process_frame
	await get_tree().process_frame
	var t := Time.get_ticks_usec()
	for i in 50: await get_tree().process_frame
	return (Time.get_ticks_usec() - t) / 50000.0
