extends "res://tests/self_test.gd"
func _run() -> void:
	RenderingServer.render_loop_enabled = true
	for id: String in ["level_1","level_2","level_3","level_4","level_5","level_6","level_7","level_8","palace","secret_1"]:
		Game.progress = Game.fresh_progress()
		Game.change_scene("res://scenes/world/%s.tscn" % id)
		await wait(1.2)
		var room: Node = get_tree().current_scene
		var cam: Camera2D = room.player.camera
		print(id, " size ", cam.limit_right, "x", cam.limit_bottom, " start ", room.player.position)
		for c in room.get_children():
			if c is CanvasLayer: c.visible = false
		get_tree().paused = true
		var s := Vector2(cam.limit_right, cam.limit_bottom)
		var z := minf(640.0 / s.x, 360.0 / s.y)
		cam.position_smoothing_enabled = false
		cam.limit_left = -100000; cam.limit_top = -100000; cam.limit_right = 100000; cam.limit_bottom = 100000
		cam.zoom = Vector2.ONE * z
		cam.global_position = s / 2.0
		cam.reset_smoothing()
		await wait(0.3)
		await shot("whole_" + id)
		get_tree().paused = false
