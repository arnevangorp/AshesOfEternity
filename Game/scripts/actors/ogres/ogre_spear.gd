extends Ogre
## Guard with a spear: keeps you at the length of his shaft, a long straight thrust, and throws when you stay away.
## Step to the side of the point, then he is open.

const LENGTH := 42.0
var _side := 1.0
var _empty := 0.0          # seconds until he has a new spear in his hand
var _push := 0.0           # how far the spear is in front of the hand


func _ready() -> void:
	super()
	weapon.scale = Vector2(2, 2)
	weapon.region_enabled = true
	weapon.region_rect = Rect2(0, 0, weapon.texture.get_width(), LENGTH)
	weapon.offset = Vector2(-weapon.texture.get_width() / 2.0, -28.0)


func _physics_process(delta: float) -> void:
	_empty = maxf(0.0, _empty - delta)
	super(delta)


func _think(_player: Player, dist: float, delta: float) -> void:
	if randf() < delta * 0.4:
		_side = -_side
	if crowded():
		walk_toward((_dir * (0.5 if dist > 130.0 else -0.5 if dist < 100.0 else 0.0) + _dir.orthogonal() * _side).normalized(), 0.8)
	elif _empty > 0.0:
		walk_toward((-_dir + _dir.orthogonal() * _side * 0.6).normalized(), 0.9 if dist < 150.0 else 0.0)
	elif dist < 92.0 and ready_for("thrust"):
		start("thrust", 1.7)
	elif dist > 130.0 and dist < 270.0 and ready_for("hurl"):
		start("hurl", 5.0)
	elif dist < 58.0:
		walk_toward(-_dir, 0.8)
	elif dist > 84.0:
		walk_toward(_dir, 1.0)
	else:
		walk_toward(_dir.orthogonal() * _side, 0.7)


## The point follows you for a moment, stands still, then comes.
func _move_thrust(player: Player, _delta: float) -> bool:
	const AIM := 0.42
	const HOLD := 0.60
	if act_time < AIM:
		track(player)
	if act_time < HOLD:
		_push = lerpf(0.0, -18.0, clampf(act_time / AIM, 0.0, 1.0))
		_hold("jab", mini(2, int(act_time * 8.0)))
		return false
	if at_frame("hit", 0, 1.0):
		Audio.play("swing", 0.1)
		_push = 34.0
		if player:
			var to := player.global_position - global_position
			var along := to.dot(_dir)
			if along > 0.0 and along < radius + 82.0 and absf(to.cross(_dir)) < 17.0:
				player.take_hit(12.0, _dir * 170.0)
	velocity = _dir * maxf(0.0, 190.0 - (act_time - HOLD) * 900.0)
	_push = move_toward(_push, 0.0 if act_time > HOLD + 0.35 else 30.0, 2.4)
	_hold("jab", 3 if act_time < HOLD + 0.35 else 9)
	return act_time > HOLD + 0.75


func _move_hurl(player: Player, _delta: float) -> bool:
	const FPS := 11.0
	if act_time * FPS < 6.5:
		track(player)
	if at_frame("release", 8, FPS) and player:
		var way := player.global_position + player.velocity * 0.25 - global_position
		ThrownSpear.throw(get_parent(), position + way.normalized() * 16.0, way, 330.0, 10.0)
		Audio.play("swing", 0.15)
		_empty = 1.6
	return play_move("throw", FPS)


func _update_visual() -> void:
	super()
	if state == State.DOWN:
		return
	weapon.visible = _empty <= 0.0
	var h := visual.hand("N" if facing == "right" else "R")
	if h.is_empty() or not weapon.visible:
		return
	weapon.flip_h = false
	weapon.offset = Vector2(-weapon.texture.get_width() / 2.0, -28.0)
	weapon.position = h.pos
	if act in ["thrust", "hurl"]:
		weapon.rotation = _dir.angle() + PI / 2.0
		weapon.position = Vector2(0, -26) + _dir * (12.0 + _push) + Vector2(0, -14.0 if act == "hurl" else 0.0)
	elif aware or stealth == null and state == State.CHASE:
		weapon.rotation = lerp_angle(weapon.rotation, _dir.angle() + PI / 2.0 - 0.35 * signf(_dir.x), 0.2)
	else:
		weapon.rotation = (-0.10 if visual.flip_h else 0.10)
	var behind := facing == "up"
	if behind != (weapon.get_index() < visual.get_index()):
		move_child(weapon, visual.get_index() if behind else visual.get_index() + 1)
