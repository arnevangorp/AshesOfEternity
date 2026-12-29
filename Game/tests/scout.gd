extends "res://tests/hollow.gd"
## Pictures of places, for designs. WHERE = "level,x,y,name;..."  (x y in game pixels; a name of a person works too)

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	var last := ""
	for row: String in OS.get_environment("WHERE").split(";", false):
		var w := row.split(",")
		if w[0] != last:
			Game.progress = Game.fresh_progress()
			for n: Dictionary in Game.story():
				if n.id.begins_with("hollow_3"): break
				Game.progress.completed.append(n.id)
			Game.progress.completed.append("hollow_secret")
			Game.progress.mission = "done"
			Game.change_scene("res://scenes/world/%s.tscn" % w[0])
			await wait(1.6)
			lv = get_tree().current_scene
			lv.hud.visible = false
			lv.player.visible = false
			for e: Node in get_tree().get_nodes_in_group("enemies"):
				if e is Enemy and not e.passive: e.queue_free()
			last = w[0]
		var at_ := Vector2(float(w[1]), float(w[2]))
		lv.player.position = at_
		lv.player.reset_physics_interpolation()
		lv.player.camera.reset_smoothing()
		await wait(0.4)
		await pic("sc_" + w[3])
