extends AshFoe
## Never stands still: runs around you in a wide curve, ducks, and shoots at you with an open mouth. Hit it while it lies flat after the jump.


func _think(_player: Player, dist: float, delta: float) -> void:
	if dist > 60.0 and dist < 170.0 and ready_for("lunge") and not crowded():
		start("lunge", 2.7)
	else:
		circle(dist, 118.0, delta, 1.0)


func _move_lunge(player: Player, _delta: float) -> bool:
	const DUCK := 0.44
	const LAND := DUCK + 0.36
	if act_time < DUCK:
		if act_time < DUCK * 0.75:
			track(player)
		_hold("lunge", mini(2, int(act_time * 8.0)))
		return false
	if act_time < LAND:
		if at_frame("go", 0, 1.0):
			Audio.play("charge")
			dust(5, 40.0)
		air = sin((act_time - DUCK) / (LAND - DUCK) * PI) * 9.0
		velocity = _dir * 390.0
		_hold("lunge", 3 + int(act_time * 12.0) % 2)
		if not _fired.has("bite") and player and player.global_position.distance_to(global_position) < radius + 15.0 and player.take_hit(10.0, _dir * 170.0):
			_fired["bite"] = true
		if is_on_wall():
			act_time = LAND
		return false
	air = 0.0
	velocity = _dir * maxf(0.0, 150.0 - (act_time - LAND) * 600.0)
	_hold("lunge", 5 if act_time < LAND + 0.2 else 2)
	return act_time > LAND + 0.7
