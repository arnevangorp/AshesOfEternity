extends Ogre
## Armoured wall: marches with its bracers up, blocks hits from the front and answers with an uppercut.
## Get behind it, bait the counter, or use a heavy weapon (mace, maul, hammer) to break the guard.

var _blocked := 0


func _think(player: Player, dist: float, _delta: float) -> void:
	if dist < 96.0 and player.state == Player.State.ATTACK and ready_for("guard"):
		_blocked = 0
		start("guard", 3.2)
	elif dist < radius + 38.0 and ready_for("hook"):
		start("hook", 2.2)
	elif dist > 90.0 and dist < 260.0 and ready_for("stomp"):
		start("stomp", 4.0)
	elif dist < 110.0 and ready_for("guard"):
		_blocked = 0
		start("guard", 4.4)
	elif dist > radius + 22.0:
		walk_toward(_dir)
	else:
		walk_toward(_dir, 0.0)


func _move_guard(player: Player, _delta: float) -> bool:
	track(player)
	if act_time < 0.3:
		_hold("guard", int(act_time * 14.0))
	elif _fired.has("struck") and act_time - float(_fired["struck"]) < 0.25:
		_hold("guard_hit", mini(3, int((act_time - float(_fired["struck"])) * 14.0)))
	else:
		_hold("guard", 4)
		if player and player.global_position.distance_to(global_position) > radius + 30.0:
			velocity = _dir * float(data.speed) * 0.8
	if _blocked >= 2 or (act_time > 1.3 and player and player.global_position.distance_to(global_position) < radius + 40.0):
		start("uppercut", 0.0)
		return false
	return act_time > 2.4


func _move_uppercut(player: Player, _delta: float) -> bool:
	const FPS := 13.0
	if act_time * FPS < 3.0:
		track(player)
	elif act_time * FPS < 5.0:
		velocity = _dir * 150.0
	if at_frame("hit", 5, FPS) and strike(player, radius + 38.0, 110.0, 21.0, 340.0):
		player.shake(5.0)
	return play_move("uppercut", FPS)


func _move_hook(player: Player, _delta: float) -> bool:
	const FPS := 12.0
	if act_time * FPS < 5.0:
		track(player)
	if at_frame("hit", 7, FPS):
		strike(player, radius + 40.0, 130.0, 17.0, 220.0)
	return play_move("hook", FPS)


func _move_stomp(player: Player, _delta: float) -> bool:
	const FPS := 12.0
	if act_time * FPS < 6.0:
		track(player)
	if at_frame("quake", 7, FPS):
		Audio.play("slam")
		if player:
			player.shake(3.5)
		StoneSpikes.cast(get_parent(), position + _dir * radius, _dir, 8, 14.0)
	return play_move("stomp", FPS)


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	# knock points away from the attacker, so a frontal hit pushes against the facing direction
	if act == "guard" and act_time > 0.12 and knock.normalized().dot(_dir) < -0.2:
		var player: Player = get_tree().get_first_node_in_group("player")
		if player and player.state == Player.State.ATTACK and (player.weapon_data().get("heavy", false) or player.is_full_blow()):
			Popup2D.spawn(get_parent(), position + Vector2(0, -104), "guard broken", Color("f6e08a"))
			_finish()
			_cool["guard"] = 5.0
			return super(amount * 1.3, knock)
		_blocked += 1
		_fired["struck"] = act_time
		Audio.play("deny", 0.2)
		Burst.spawn(get_parent(), position + _dir * radius + Vector2(0, -46), Color("ffe9b0"), 9, 110.0)
		Popup2D.spawn(get_parent(), position + Vector2(0, -104), "blocked", Color("c8bcd8"))
		return false
	return super(amount, knock)
