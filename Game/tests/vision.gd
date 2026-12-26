extends "res://tests/self_test.gd"
## The scene after the forge once, with pictures: godot --path Game res://tests/vision.tscn --fixed-fps 30
func _run() -> void:
	RenderingServer.render_loop_enabled = false
	Game.progress = Game.fresh_progress()
	for n: Dictionary in Game.islands[0].nodes: Game.progress.completed.append(n.id)
	Game.progress.mission = "forge"
	Game.progress.outfits = ["traveler", "wanderer"]; Game.progress.outfit = "wanderer"
	Game.change_scene("res://scenes/world/level_1.tscn")
	await wait(2.0)
	var lv: Level = get_tree().current_scene
	lv.player.position = lv.get_node("World/Hesta").position + Vector2(-26, 14); lv.player.camera.reset_smoothing()
	await wait(0.6)
	lv.errands._hold(true)
	lv.player.give_weapon("star_eater")
	var v := StarVision.new(); lv.add_child(v)
	var done := [false]
	var go := func() -> void:
		await v.play(lv); done[0] = true
	go.call()
	var n := 0
	while not done[0] and n < 110:
		RenderingServer.render_loop_enabled = true
		for i in 3: await get_tree().process_frame
		await shot("v_%02d" % n)
		RenderingServer.render_loop_enabled = false
		await get_tree().create_timer(0.42).timeout
		n += 1
	print("frames ", n)
	check("clothes back", lv.player.outfit == "wanderer")
	check("purple sword", lv.player.weapon_data().id == "star_asleep" and not lv.player.owned.any(func(i): return Game.weapons[i].id == "star_eater"))
