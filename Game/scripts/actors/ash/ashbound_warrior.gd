extends AshFoe
## Slow and patient. Where he walks the ground keeps burning, so he takes your room away. Close by he claws, from afar he throws fire.

var _step_fire := 0.0


func _physics_process(delta: float) -> void:
	super(delta)
	if state == State.CHASE and act == "" and velocity.length() > 10.0:
		_step_fire += delta
		if _step_fire > 0.8:
			_step_fire = 0.0
			GroundFire.light(get_parent(), position - velocity.normalized() * 14.0, 3.4, 4.0, 12.0)


func _think(_player: Player, dist: float, delta: float) -> void:
	if dist < 54.0 and ready_for("claw"):
		start("claw", 1.8)
	elif dist > 96.0 and dist < 260.0 and ready_for("cast"):
		start("cast", 3.2)
	elif dist > 44.0:
		walk_toward((_dir + _dir.orthogonal() * _side * 0.2).normalized(), 1.0)
	else:
		circle(dist, 60.0, delta, 0.7)


func _move_claw(player: Player, _delta: float) -> bool:
	const FPS := 9.0
	var f := act_time * FPS
	if f < 2.6:
		track(player)
	elif f < 4.4:
		velocity = _dir * 165.0
	if at_frame("hit", 3, FPS):
		if strike(player, radius + 34.0, 120.0, 14.0, 190.0):
			GroundFire.light(get_parent(), player.position, 1.6, 3.0, 12.0)
	return play_move("claw", FPS) and act_time > 1.0


func _move_cast(player: Player, _delta: float) -> bool:
	const FPS := 7.0
	if act_time * FPS < 2.8:
		track(player)
	if at_frame("go", 3, FPS):
		Audio.play("fire")
		var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
		p.setup("fire", _dir, 185.0, 9.0, false)
		p.position = position + _dir * (radius + 6.0)
		get_parent().add_child(p)
	return play_move("cast", FPS) and act_time > 1.05
