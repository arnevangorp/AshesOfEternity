extends "res://tests/landing.gd"
## How long one picture takes in every place (script time, drawing commands). PLACE=a,b

func _run() -> void:
	var places := OS.get_environment("PLACE")
	for id: String in (places if places != "" else "level_1,level_2,level_5,palace,ashen_1,ashen_2,ashen_8,ashen_boss,hollow_1,hollow_2,landing").split(","):
		await go_to(id, 2)
		await wait(2.0)
		await measure(id)
	if places == "":
		for m: String in ["reach", "light", "cry", "slam", "dive"]:
			var foe := await _arena(true)
			foe.position = Vector2(1400, 1070)
			lv.player.position = Vector2(1180, 1110)
			foe.start(m, 1.0)
			await wait(1.4)
			await measure("boss " + m)

func measure(n: String) -> void:
	var s := [0.0, 0.0, 0.0, 0.0, 0.0]
	var worst := 0.0
	Input.action_press("move_right")
	Input.action_press("sprint")
	for i in 60:
		var t0 := Time.get_ticks_usec()
		await get_tree().process_frame
		var whole := (Time.get_ticks_usec() - t0) / 1000.0
		worst = maxf(worst, whole)
		s[0] += whole
		s[1] += Performance.get_monitor(Performance.TIME_PROCESS) * 1000.0
		s[2] += Performance.get_monitor(Performance.TIME_PHYSICS_PROCESS) * 1000.0
		s[3] += Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME)
		s[4] += Performance.get_monitor(Performance.RENDER_TOTAL_OBJECTS_IN_FRAME)
	Input.action_release("move_right")
	Input.action_release("sprint")
	lv.player.health = 100.0
	print("%-14s frame %6.2f ms (worst %6.1f)  process %6.2f  physics %6.2f  draw calls %5d  objects %5d  nodes %d" % [n, s[0] / 60, worst, s[1] / 60, s[2] / 60, s[3] / 60, s[4] / 60, Performance.get_monitor(Performance.OBJECT_NODE_COUNT)])
