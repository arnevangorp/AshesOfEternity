class_name HollowFoe
extends AshFoe
## The undead of the third island. One script, five kinds (enemy_id):
## hollow_wisp: small, circles you and shoots straight through you after a moment of standing still.
## hollow_ghoul: was somebody like you. Shuffles, and suddenly runs the last piece.
## hollow_guard: goes out like a light and comes back beside you, with his blade already up.
## hollow_caller: stays away, throws souls, and calls a wisp now and then.
## hollow_sentinel: big. Two fists on the floor, and a wide blow.
## They lie down like everybody else; nobody dies here.

const WISP := "res://scenes/actors/hollow/hollow_wisp.tscn"

var _to := Vector2.ZERO
var _called := 0
var _seen_time := 0.0


func _think(player: Player, dist: float, delta: float) -> void:
	_seen_time += delta
	match enemy_id:
		"hollow_wisp":
			if dist < 150.0 and ready_for("dart") and not crowded():
				start("dart", 2.6)
			else:
				circle(dist, 96.0, delta, 0.8)
		"hollow_ghoul":
			if dist < 52.0 and ready_for("claw"):
				start("claw", 1.7)
			elif dist > 70.0 and dist < 190.0 and ready_for("run") and not crowded():
				start("run", 4.2)
			elif dist < 40.0:
				circle(dist, 60.0, delta, 0.6)
			else:
				walk_toward(_dir, 1.0)
		"hollow_guard":
			if dist < 230.0 and ready_for("blink") and not crowded():
				start("blink", 3.6)
			elif dist < 58.0 and ready_for("claw"):
				start("claw", 2.2)
			else:
				circle(dist, 130.0, delta, 0.8)
		"hollow_caller":
			if _called < 2 and _seen_time > 2.0 and ready_for("call"):
				start("call", 11.0)
			elif ready_for("souls"):
				start("souls", 2.9)
			elif dist < 120.0:
				walk_toward(-_dir, 1.0)
			else:
				circle(dist, 180.0, delta, 0.6)
		"hollow_sentinel":
			if dist < 88.0 and ready_for("sweep"):
				start("sweep", 2.6)
			elif dist < 170.0 and ready_for("fists"):
				start("fists", 4.4)
			elif dist < 60.0:
				circle(dist, 90.0, delta, 0.6)
			else:
				walk_toward(_dir, 1.0)


func _hit(player: Player, reach: float, half: float, damage: float, knock: float) -> bool:
	if player == null or _fired.has("done"):
		return false
	var to := player.global_position - global_position
	var along := to.dot(_dir)
	if along < -10.0 or along > reach or absf(to.cross(_dir)) > half:
		return false
	if player.take_hit(damage, _dir * knock):
		_fired["done"] = true
		return true
	return false


func _move_dart(player: Player, _delta: float) -> bool:
	if act_time < 0.5:
		if act_time < 0.38:
			track(player)
		_hold("attack", 0 if act_time < 0.25 else 1)
		visual.modulate = Color(1.0, 1.0, 1.0).lerp(Color(1.6, 1.9, 1.9), act_time * 2.0)
		return false
	if at_frame("go", 0, 1.0):
		Audio.play("swing", 0.2)
	visual.modulate = Color.WHITE
	_hold("attack", 2)
	if act_time < 0.86:
		velocity = _dir * 440.0
		_hit(player, 20.0, 15.0, 8.0, 110.0)
		return false
	_hold("attack", 4)
	return act_time > 1.5


func _move_claw(player: Player, _delta: float) -> bool:
	var ready := 0.52 if enemy_id == "hollow_ghoul" else 0.6
	if act_time < ready:
		if act_time < ready - 0.16:
			track(player)
		_hold("attack", 0 if act_time < ready * 0.5 else 1)
		return false
	if at_frame("hit", 0, 1.0):
		Audio.play("swing", 0.1)
		_slash(Color("a8d8e8"))
		_hit(player, 62.0, 30.0, 11.0, 150.0)
	velocity = _dir * maxf(0.0, 190.0 - (act_time - ready) * 900.0)
	_hold("attack", 2 if act_time < ready + 0.12 else 3 if act_time < ready + 0.26 else 4)
	return act_time > ready + 0.62


func _slash(color: Color) -> void:
	var fx := SlashEffect.new()
	fx.setup(_dir.angle(), deg_to_rad(130), 58.0 if radius < 20.0 else 104.0, 1.0 if _dir.x > 0.0 else -1.0, "steel")
	fx.position = position + Vector2(0, -visual.body_size().y * 0.42) + _dir * 6.0
	fx.modulate = color
	get_parent().add_child(fx)


func _move_run(player: Player, delta: float) -> bool:
	if act_time < 0.4:
		track(player)
		_hold("attack", 0)
		return false
	if act_time < 1.35 and player and player.global_position.distance_to(global_position) > 46.0:
		var want := (player.global_position - global_position).angle()
		_dir = Vector2.from_angle(rotate_toward(_dir.angle(), want, delta * 1.6))
		_face(_dir)
		_play("walk")
		visual.speed_scale = 2.4
		velocity = _dir * 178.0
		return false
	visual.speed_scale = 1.0
	act = ""
	start("claw", 1.7)
	return false


func _move_blink(player: Player, _delta: float) -> bool:
	const GONE := 0.45
	const BACK := 0.95
	const HIT := 1.62
	if act_time < GONE:
		_hold("attack", 0)
		visual.modulate.a = 1.0 - act_time / GONE
		return false
	if at_frame("gone", 0, 1.0):
		Audio.play("souls", 0.15)
		if player:
			var side := 1.0 if randf() < 0.5 else -1.0
			_to = (player.position + Vector2(side * 62.0, randf_range(-14, 14))).clamp(arena.position, arena.end)
			Burst.spawn(get_parent(), _to + Vector2(0, -30), Color("8fd6de"), 14, 60.0, true)
	if act_time < BACK:
		visual.modulate.a = 0.0
		return false
	if at_frame("back", 0, BACK) or not _fired.has("back2"):
		_fired["back2"] = true
		if _free(_to):
			position = _to
		track(player)
	if act_time < HIT:
		visual.modulate.a = clampf((act_time - BACK) / 0.2, 0.0, 1.0)
		if act_time < HIT - 0.3:
			track(player)
		_hold("attack", 0 if act_time < BACK + 0.3 else 1)
		return false
	if not _fired.has("cut"):
		_fired["cut"] = true
		Audio.play("swing", 0.1)
		_slash(Color("8fd6de"))
		_hit(player, 74.0, 32.0, 14.0, 170.0)
	velocity = _dir * maxf(0.0, 230.0 - (act_time - HIT) * 1000.0)
	_hold("attack", 2 if act_time < HIT + 0.12 else 3 if act_time < HIT + 0.3 else 4)
	return act_time > HIT + 0.8


func _free(at: Vector2) -> bool:
	var q := PhysicsPointQueryParameters2D.new()
	q.position = at + get_parent().global_position
	q.collision_mask = 1
	return get_world_2d().direct_space_state.intersect_point(q, 1).is_empty()


func _move_souls(player: Player, _delta: float) -> bool:
	track(player)
	_hold("attack", 0 if act_time < 0.35 else 1 if act_time < 0.6 else 2)
	for i in 3:
		if act_time >= 0.6 + i * 0.22 and not _fired.has(i):
			_fired[i] = true
			Audio.play("shoot", 0.15)
			var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
			p.setup("soul", _dir.rotated((i - 1) * 0.16), 176.0, 9.0, false)
			p.position = position + _dir * 16.0
			get_parent().add_child(p)
	return act_time > 1.6


func _move_call(player: Player, _delta: float) -> bool:
	track(player)
	_hold("attack", mini(1, int(act_time * 3.0)))
	visual.modulate = Color.WHITE.lerp(Color(1.5, 1.8, 1.9), 0.5 + 0.5 * sin(act_time * 12.0))
	if act_time > 1.0 and not _fired.has("come"):
		_fired["come"] = true
		_called += 1
		Audio.play("souls")
		var w: HollowFoe = load(WISP).instantiate()
		w.position = position + _dir.orthogonal() * 34.0
		w.arena = arena
		w.sight = 400.0
		w.add_to_group("called")
		get_parent().add_child(w)
		Burst.spawn(get_parent(), w.position + Vector2(0, -20), Color("8fd6de"), 24, 90.0, true)
	if act_time > 1.4:
		visual.modulate = Color.WHITE
		return true
	return false


func _move_sweep(player: Player, _delta: float) -> bool:
	const HIT := 0.78
	if act_time < HIT:
		if act_time < HIT - 0.26:
			track(player)
		_hold("attack", 0 if act_time < 0.4 else 1)
		return false
	if not _fired.has("cut"):
		_fired["cut"] = true
		Audio.play("swing", 0.05)
		_slash(Color("dfe6f2"))
		strike(player, 104.0, 150.0, 17.0, 230.0)
	velocity = _dir * maxf(0.0, 160.0 - (act_time - HIT) * 700.0)
	_hold("attack", 2 if act_time < HIT + 0.14 else 3 if act_time < HIT + 0.4 else 4)
	return act_time > HIT + 1.1


func _move_fists(player: Player, _delta: float) -> bool:
	const HIT := 0.95
	if act_time < HIT:
		if not _fired.has("aim") and act_time > 0.2:
			_fired["aim"] = true
			track(player)
			_to = (player.position if player else position).clamp(arena.position, arena.end)
			_track(GroundBlast.spawn(get_parent(), position + _dir * 50.0, 66.0, 18.0, HIT - act_time, "soul"))
		_hold("attack", 0 if act_time < 0.5 else 1)
		return false
	if not _fired.has("boom"):
		_fired["boom"] = true
		dust(16, 120.0)
		for i in 3:
			_track(GroundBlast.spawn(get_parent(), position + _dir * (118.0 + i * 58.0), 34.0, 12.0, 0.34 + i * 0.2, "soul", true))
	_hold("attack", 3 if act_time < HIT + 0.5 else 4)
	return act_time > HIT + 1.4


func _finish() -> void:
	visual.modulate = Color.WHITE
	super()


func _incapacitate() -> void:
	visual.modulate = Color.WHITE
	super()
