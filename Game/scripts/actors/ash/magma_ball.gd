extends AshFoe
## Runs straight at you, swells up, jumps and bursts. After that it is only a cold stone. Beat it before it glows, or step aside.

const SWELL := 0.62
const FLY := 0.44


func _think(_player: Player, dist: float, delta: float) -> void:
	if dist < 92.0 and ready_for("burst"):
		start("burst", 9.0)
	elif dist > 92.0:
		if randf() < delta * 1.6:
			_side = -_side
		walk_toward((_dir + _dir.orthogonal() * _side * 0.45).normalized(), 1.0)
	else:
		walk_toward(_dir, 0.6)


func _move_burst(player: Player, _delta: float) -> bool:
	if act_time < SWELL:
		if act_time < SWELL * 0.8:
			track(player)
		_hold("swell", mini(6, int(act_time / SWELL * 7.0)))
		return false
	if at_frame("jump", 0, 1.0):
		Audio.play("charge")
	var k := (act_time - SWELL) / FLY
	air = sin(minf(k, 1.0) * PI) * 22.0
	_hold("leap", int(act_time * 14.0) % 4)
	velocity = _dir * 250.0
	if k >= 1.0 or is_on_wall() or (k > 0.25 and player and player.global_position.distance_to(global_position) < radius + 12.0):
		_burst(player)
	return false


func _burst(player: Player) -> void:
	air = 0.0
	Audio.play("fire_hit")
	Burst.spawn(get_parent(), position + Vector2(0, -14), Color("ffb45c"), 26, 130.0)
	Burst.spawn(get_parent(), position + Vector2(0, -10), Color("e0522c"), 18, 80.0)
	if player:
		var d := player.global_position - global_position
		if Vector2(d.x, d.y / PixelShapes.GROUND).length() < 46.0:
			player.take_hit(13.0, d.normalized() * 210.0)
			player.shake(3.0)
	GroundFire.light(get_parent(), position + Vector2(0, 1), 2.4, 4.0, 15.0)
	health = 0.0
	_incapacitate()
