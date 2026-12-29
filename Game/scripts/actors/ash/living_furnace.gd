extends AshFoe
## Opens its door and breathes fire in a wide fan that turns with you, slowly. While the door is open every blow counts double.

var open := 0.0


func _think(_player: Player, dist: float, _delta: float) -> void:
	if dist < 62.0 and ready_for("punch"):
		start("punch", 2.2)
	elif dist < 175.0 and ready_for("breath"):
		start("breath", 4.6)
	elif dist > 90.0:
		walk_toward(_dir, 1.0)
	else:
		walk_toward(_dir, 0.0 if dist < 58.0 else 0.8)


func _physics_process(delta: float) -> void:
	super(delta)
	open = move_toward(open, 1.0 if act == "breath" and act_time < 2.5 else 0.0, delta * 3.0)


func _move_breath(player: Player, delta: float) -> bool:
	const READY := 0.75
	const DONE := READY + 1.7
	if act_time < READY:
		track(player)
		_hold("attack", 0)
		if at_frame("rattle", 0, 1.0):
			Audio.play("gather")
		return false
	if act_time < DONE:
		if player:
			var want := (player.global_position - global_position).angle()
			_dir = Vector2.from_angle(rotate_toward(_dir.angle(), want, delta * 0.75))
			_face(_dir)
		_hold("idle", int(act_time * 8.0) % 4)
		if at_frame("p%d" % int((act_time - READY) * 26.0), 0, 1.0):
			var way := _dir.rotated(randf_range(-0.34, 0.34))
			FlamePuff.blow(get_parent(), position + Vector2(0, -34) + way * 18.0, way * randf_range(190.0, 250.0))
		if at_frame("s%d" % int((act_time - READY) * 2.5), 0, 1.0):
			Audio.play("fire", 0.1)
		if player and at_frame("h%d" % int((act_time - READY) * 3.0), 0, 1.0):
			var to := player.global_position - global_position
			if to.length() < 160.0 and absf(rad_to_deg(_dir.angle_to(to))) < 27.0:
				player.take_hit(8.0, to.normalized() * 90.0)
		return false
	if at_frame("left", 0, 1.0):
		for i in 3:
			GroundFire.light(get_parent(), position + _dir.rotated((i - 1) * 0.36) * randf_range(70.0, 120.0), 2.6, 4.0, 13.0)
	_hold("attack", 4)
	return act_time > DONE + 0.7


func _move_punch(player: Player, _delta: float) -> bool:
	const HIT := 0.62
	if act_time < HIT:
		if act_time < 0.4:
			track(player)
		_hold("attack", 0 if act_time < 0.25 else 1)
		return false
	if at_frame("hit", 0, 1.0):
		strike(player, radius + 44.0, 150.0, 17.0, 260.0)
		Audio.play("slam", 0.1)
		dust(10, 80.0)
	velocity = _dir * maxf(0.0, 120.0 - (act_time - HIT) * 700.0)
	_hold("attack", 2 if act_time < HIT + 0.15 else 3 if act_time < HIT + 0.45 else 4)
	return act_time > HIT + 0.85


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	return super(amount * (2.0 if open > 0.5 else 1.0), knock)


func _draw_overlay() -> void:
	super()
	if open > 0.0 and state != State.DOWN:
		for i in 3:
			PixelShapes.disc(overlay, Vector2(0, -50), (30.0 - i * 9.0) * open, Color([Color("e0522c"), Color("ff9a3c"), Color("ffe9a0")][i], 0.34 + 0.12 * i))
