extends "res://tests/landing.gd"
## Does the player shake against the screen and the world while he runs? A pink point on him, a green one in the world.

func _run() -> void:
	await go_to("hollow_2", 0)
	lay_all()
	await wait(1.0)
	var p: Player = lv.player
	p.position = Vector2(620, 4510)
	p.camera.reset_smoothing()
	for c: Array in [[p, Color(1, 0, 1)], [lv, Color(0, 1, 0)]]:
		for i in (1 if c[0] == p else 24):
			var r := ColorRect.new()
			r.color = c[1]
			r.size = Vector2(3, 3)
			r.z_index = 100
			r.position = Vector2(-1, -90) if c[0] == p else Vector2(500 + i * 60, 4380)
			c[0].add_child(r)
	await wait(0.5)
	lead(Vector2.RIGHT)
	Input.action_press("sprint")
	var row := []
	for i in 70:
		await RenderingServer.frame_post_draw
		var im := get_viewport().get_texture().get_image()
		var a := _find(im, Color(1, 0, 1))
		var b := _find(im, Color(0, 1, 0))
		row.append([a, b])
	lead(Vector2.ZERO)
	var s := "you: "
	for q: Array in row: s += "%d " % q[0]
	print(s)
	s = "world step: "
	for i in range(1, row.size()): s += "%d " % (posmod(int(row[i - 1][1] - row[i][1]) + 30, 60) - 30)
	print(s)

func _find(im: Image, c: Color) -> int:
	for y in im.get_height():
		for x in im.get_width():
			var q := im.get_pixel(x, y)
			if absf(q.r - c.r) + absf(q.g - c.g) + absf(q.b - c.b) < 0.75: return x
	return -1
