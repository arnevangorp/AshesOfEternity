extends Ogre
## Hit-and-run brawler: circles you, darts in with two quick punches or a flying tackle, backs off, throws stones.

var _side := 1.0
var _retreat := 0.0


func _think(player: Player, dist: float, delta: float) -> void:
	_retreat -= delta
	if randf() < delta * 0.5:
		_side = -_side
	if _retreat > 0.0:
		walk_toward((-_dir + _dir.orthogonal() * _side * 0.7).normalized(), 1.1)
		return
	if crowded():
		walk_toward((_dir * (0.4 if dist > 120.0 else -0.4 if dist < 90.0 else 0.0) + _dir.orthogonal() * _side).normalized(), 0.8)
		return
	if dist < 44.0 and ready_for("jab"):
		start("jab", 1.3)
	elif dist > 60.0 and dist < 150.0 and ready_for("tackle"):
		start("tackle", 3.4)
	elif dist > 110.0 and dist < 260.0 and ready_for("throw"):
		start("throw", 3.0)
	elif dist > 90.0 or ready_for("jab"):
		walk_toward((_dir + _dir.orthogonal() * _side * (0.25 if dist > 90.0 else 0.1)).normalized(), 1.0)
	else:
		walk_toward(_dir.orthogonal() * _side, 0.8)


func _move_jab(player: Player, _delta: float) -> bool:
	const FPS := 14.0
	if at_frame("one", 3, FPS):
		track(player)
		strike(player, radius + 26.0, 90.0, 7.0, 70.0)
	if at_frame("two", 6, FPS):
		track(player)
		strike(player, radius + 30.0, 90.0, 8.0, 150.0)
	var f := act_time * FPS
	if (f > 2.5 and f < 4.0) or (f > 5.5 and f < 7.0):
		velocity = _dir * 120.0
	if play_move("jab", FPS):
		_retreat = randf_range(0.5, 0.9)
		return true
	return false


func _move_tackle(player: Player, _delta: float) -> bool:
	const CROUCH := 0.48
	const LAND := CROUCH + 0.42
	if act_time < CROUCH:                    # crouch, still aiming
		track(player)
		_hold("tackle", mini(3, int(act_time * 10.0)))
	elif act_time < LAND:                    # through the air in a straight line
		if at_frame("jump", 0, 1.0):
			Audio.play("charge")
			dust()
		var k := (act_time - CROUCH) / 0.42
		air = sin(k * PI) * 14.0
		_hold("tackle", 4 + mini(2, int(k * 3.0)))
		velocity = _dir * 330.0
		if not _fired.has("hit") and player and player.global_position.distance_to(global_position) < radius + 14.0 and player.take_hit(11.0, _dir * 230.0):
			_fired["hit"] = true
		if is_on_wall():
			act_time = LAND
	else:                                    # gets up slowly: your opening
		air = 0.0
		if at_frame("land", 0, 1.0):
			dust(10, 60.0)
		velocity = _dir * maxf(0.0, 120.0 - (act_time - LAND) * 400.0)
		_hold("tackle", 7 if act_time < LAND + 0.55 else 8)
	if act_time <= LAND + 0.9:
		return false
	# after a jump he catches his breath: steps back first, no blow straight away
	_retreat = randf_range(0.5, 0.8)
	for move in ["jab", "throw"]:
		_cool[move] = maxf(_cool.get(move, 0.0), 1.1)
	return true


func _move_throw(player: Player, _delta: float) -> bool:
	const FPS := 11.0
	if act_time * FPS < 7.0:
		track(player)
	if at_frame("release", 8, FPS) and player:
		var target := player.global_position + player.velocity * 0.45
		LobbedRock.throw(get_parent(), position, target.clamp(arena.position, arena.end), 60.0, 0.75, 15.0, 8.0)
		Audio.play("swing", 0.15)
	return play_move("throw", FPS)


func _draw_overlay() -> void:
	super()
	if act == "throw" and act_time * 11.0 > 3.0 and act_time * 11.0 < 8.0:
		overlay.draw_texture(preload("res://assets/effects/fx_rock_small.png"), (hand_point("R") - Vector2(5, 9)).round())
