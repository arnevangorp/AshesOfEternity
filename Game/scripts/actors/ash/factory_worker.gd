extends AshFoe
## Small, and never alone. Runs at you with a hammer as long as himself. The hammer needs a moment to come up, and a moment to come out of the floor.


func _think(_player: Player, dist: float, delta: float) -> void:
	if dist < 48.0 and ready_for("smash") and not crowded():
		start("smash", 1.7)
	elif crowded() or (dist < 60.0 and not ready_for("smash")):
		circle(dist, 84.0, delta, 0.85)
	else:
		walk_toward((_dir + _dir.orthogonal() * _side * 0.18).normalized(), 1.0)


func _move_smash(player: Player, _delta: float) -> bool:
	const FPS := 9.0
	var f := act_time * FPS
	if f < 3.0:
		track(player)
	elif f < 4.2:
		velocity = _dir * 130.0
	if at_frame("hit", 4, FPS):
		strike(player, radius + 34.0, 100.0, 11.0, 170.0)
		Audio.play("hit", 0.15)
		dust(6, 60.0)
		GroundBreak.hit(get_parent(), position + _dir * 34.0, _dir, 0.35)
	return play_move("smash", FPS) and act_time > 0.95
