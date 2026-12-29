extends "res://tests/hollow.gd"
## The Esc menu with the quest list beside it: they may never touch.

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	for row: Array in [["village", {"letters": LettersQuest.Step.BAG}, "", "m1"], ["village", {"letters": LettersQuest.Step.BAG, "letter_a": 1, "letter_b": 1, "letter_c": 3}, "%s", "m2"], ["village", {}, "", "m3"], ["village", {"letters": LettersQuest.Step.READ, "house": 1}, "", "m4"]]:
		Game.progress = Game.fresh_progress()
		for n: Dictionary in Game.story():
			if n.id.begins_with("hollow_3"): break
			Game.progress.completed.append(n.id)
		Game.progress.mission = "done"
		for k: String in row[1]: Game.progress[k] = row[1][k]
		Game.change_scene(Game.story()[0].scene)
		await wait(1.6)
		lv = get_tree().current_scene
		lv.pause_menu.open()
		await wait(0.2)
		var a: Control = lv.pause_menu._panel
		var b: Control = lv.pause_menu._quest_panel
		var full := Rect2(0, 0, 640, 360)
		check("%s: menu %s list %s" % [row[3], a.get_global_rect(), b.get_global_rect() if b.visible else "-"], full.encloses(a.get_global_rect()) and (not b.visible or (full.encloses(b.get_global_rect()) and not a.get_global_rect().intersects(b.get_global_rect()))))
		await pic("menu_" + row[3])
		lv.pause_menu.close()
