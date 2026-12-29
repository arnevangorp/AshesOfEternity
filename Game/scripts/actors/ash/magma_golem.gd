extends AshFoe
## A walking piece of the mountain. Both fists into the floor, with a wave of stone around them, or a piece of the mountain through the air. Slow: run in, hit, run out.


func _think(_player: Player, dist: float, _delta: float) -> void:
	if dist < radius + 52.0 and ready_for("slam"):
		start("slam", 2.8)
	elif dist > 130.0 and dist < 330.0 and ready_for("rock"):
		start("rock", 3.6)
	elif dist > radius + 26.0:
		walk_toward(_dir, 1.0)
	else:
		walk_toward(_dir, 0.0)


func _move_slam(player: Player, _delta: float) -> bool:
	const HIT := 0.95
	if act_time < HIT:
		if act_time < 0.5:
			track(player)
		_hold("attack", 0 if act_time < 0.34 else 1)
		if at_frame("warn", 0, 1.0):
			_track(GroundBlast.spawn(get_parent(), position + _dir * 46.0, 54.0, 21.0, HIT, "fire"))
		return false
	if at_frame("wave", 0, 1.0):
		Shockwave.spawn(get_parent(), position + _dir * 40.0, 150.0, 8.0)
		GroundBreak.hit(get_parent(), position + _dir * 46.0, _dir, 1.0)
		dust(14, 110.0)
	_hold("attack", 2 if act_time < HIT + 0.12 else 3 if act_time < HIT + 0.7 else 4)
	return act_time > HIT + 1.05


func _move_rock(player: Player, _delta: float) -> bool:
	const HIT := 0.8
	if act_time < HIT:
		track(player)
		_hold("attack", 0 if act_time < 0.4 else 1)
		return false
	if at_frame("throw", 0, 1.0) and player:
		Audio.play("swing", 0.15)
		for i in 3:
			var at := player.global_position + player.velocity * 0.35 + (Vector2.ZERO if i == 0 else Vector2.from_angle(randf() * TAU) * randf_range(46.0, 80.0))
			LobbedRock.throw(get_parent(), position + Vector2(0, -10), at.clamp(arena.position, arena.end), 90.0, 0.85 + 0.16 * i, 21.0, 12.0, true, 64.0)
	_hold("attack", 2 if act_time < HIT + 0.2 else 4)
	return act_time > HIT + 0.8


func _draw_overlay() -> void:
	super()
	if act == "rock" and act_time > 0.4 and act_time < 0.8:
		overlay.draw_texture(preload("res://assets/effects/fx_rock_big.png"), Vector2(-10, -148))
