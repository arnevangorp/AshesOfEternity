extends AshFoe
## A spear with a blade on both ends. Two long stabs, a step after each, and when you are still close: a spin. Stay beside the point, step back from the spin.

const LONG := 88.0
var _stabs := 0


func _think(_player: Player, dist: float, delta: float) -> void:
	if crowded():
		circle(dist, 125.0, delta, 0.8)
	elif dist < 96.0 and ready_for("stab"):
		_stabs = 0
		start("stab", 2.4)
	elif dist < 62.0 and ready_for("spin"):
		start("spin", 4.5)
	elif dist < 66.0:
		walk_toward(-_dir, 0.8)
	elif dist > 92.0:
		walk_toward((_dir + _dir.orthogonal() * _side * 0.15).normalized(), 1.0)
	else:
		circle(dist, 84.0, delta, 0.7)


func _move_stab(player: Player, _delta: float) -> bool:
	const AIM := 0.40
	var k := act_time - (0.62 if _stabs == 1 else 0.0)
	var aim := AIM if _stabs == 0 else 0.24
	if k < aim:
		if k < aim * 0.7:
			track(player)
		_hold("stab", mini(2, int(k / aim * 3.0)))
		return false
	if at_frame("hit%d" % _stabs, 0, 1.0):
		Audio.play("swing", 0.1)
		if player:
			var to := player.global_position - global_position
			var along := to.dot(_dir)
			if along > 0.0 and along < radius + LONG and absf(to.cross(_dir)) < 17.0:
				player.take_hit(10.0, _dir * 150.0)
	velocity = _dir * maxf(0.0, 200.0 - (k - aim) * 1100.0)
	_hold("stab", 3 if k < aim + 0.08 else 4 if k < aim + 0.16 else 5)
	if k > aim + 0.22 and _stabs == 0:
		_stabs = 1
		act_time = 0.62
		return false
	if k > aim + 0.40:
		if player and player.global_position.distance_to(global_position) < 74.0 and ready_for("spin"):
			start("spin", 4.5)
			return false
		_hold("stab", 6)
	return k > aim + 0.62


func _move_spin(player: Player, _delta: float) -> bool:
	const READY := 0.36
	const TURN := READY + 0.95
	if act_time < READY:
		_hold("spin", 0)
		return false
	if act_time < TURN:
		track(player)
		velocity = _dir * 92.0
		_hold("spin", int((act_time - READY) * 20.0) % 8)
		if at_frame("a", 0, 1.0) or at_frame("b%d" % int((act_time - READY) * 5.0), 0, 1.0):
			Audio.play("swing", 0.2)
		if not _fired.has("cut") and player and player.global_position.distance_to(global_position) < radius + 50.0 and player.take_hit(12.0, (player.global_position - global_position).normalized() * 220.0):
			_fired["cut"] = true
		return false
	_hold("stab", 6)       # out of breath
	return act_time > TURN + 0.8
