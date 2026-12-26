extends Ogre
## Raging bull: long run-up charge that stuns him if he hits a wall, wide backhand, double-fist pound with a rolling shockwave.


func _think(_player: Player, dist: float, _delta: float) -> void:
	if dist < radius + 34.0 and ready_for("sweep"):
		start("sweep", 1.9)
	elif dist < radius + 44.0 and ready_for("pound"):
		start("pound", 4.2)
	elif dist > 100.0 and dist < 340.0 and ready_for("bull"):
		start("bull", 5.0)
	elif dist > radius + 20.0:
		walk_toward(_dir)
	else:
		walk_toward(_dir, 0.0)


func _move_sweep(player: Player, _delta: float) -> bool:
	const FPS := 13.0
	if act_time * FPS < 5.0:
		track(player)
	if at_frame("hit", 7, FPS):
		strike(player, radius + 46.0, 210.0, 14.0, 290.0)
	return play_move("sweep", FPS)


func _move_pound(player: Player, _delta: float) -> bool:
	const FPS := 13.0
	if act_time * FPS < 6.0:
		track(player)
	if at_frame("warn", 3, FPS):
		_track(GroundBlast.spawn(get_parent(), position + _dir * 30.0, 38.0, 17.0, 6.0 / FPS, "stone"))
	if at_frame("wave", 9, FPS):
		Shockwave.spawn(get_parent(), position + _dir * 30.0, 135.0, 8.0)
		dust(12, 90.0)
	return play_move("pound", FPS)


func _move_bull(player: Player, _delta: float) -> bool:
	if act_time < 0.85:                      # paws the ground
		if act_time < 0.65:
			track(player)
		loop_move("bull_ready", 8.0)
		if at_frame("snort", 2, 8.0) or at_frame("snort2", 5, 8.0):
			dust(5, 40.0)
			Audio.play("hit", 0.2)
		return false
	var t := act_time - 0.85
	if at_frame("go", 0, 1.0):
		Audio.play("charge")
	velocity = _dir * minf(290.0, 120.0 + t * 500.0)
	loop_move("bull_run", 14.0)
	if int(act_time * 60.0) % 7 == 0:
		dust(2, 30.0)
	if player and not _fired.has("hit") and player.global_position.distance_to(global_position) < radius + 13.0 and player.take_hit(18.0, _dir * 320.0):
		_fired["hit"] = true
		player.shake(5.0)
	var out := not arena.grow(-3.0).has_point(position)
	if t > 0.15 and (is_on_wall() or out):   # crashes: long opening for the player
		Audio.play("slam")
		if player:
			player.shake(5.0)
		dust(16, 100.0)
		_knock = -_dir * 120.0
		start("dizzy", 0.0)
		return false
	return t > 1.3


func _move_dizzy(_player: Player, _delta: float) -> bool:
	loop_move("dizzy", 10.0)
	return act_time > 2.0


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	return super(amount * (1.5 if act == "dizzy" else 1.0), knock)


func _draw_overlay() -> void:
	super()
	if act == "dizzy":
		for i in 4:
			var a := act_time * 5.0 + TAU * i / 4.0
			overlay.draw_rect(Rect2((Vector2(cos(a) * 16.0, -88.0 + sin(a) * 5.0)).round(), Vector2(3, 3)), Color("f6e08a") if i % 2 == 0 else Color("fff6d8"))
