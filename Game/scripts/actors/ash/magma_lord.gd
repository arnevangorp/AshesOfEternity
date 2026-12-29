class_name MagmaLord
extends AshFoe
## The Magma Knight, right hand of the King of the volcano. He stands inside the mountain to keep pests away from him.
## He walks at you, never still: three cuts in a row, a stab from far away, a leap that ends in the floor, and the old stone rings that catch fire.
## At half his strength he goes down on one knee (signal broke). Then his cape burns and becomes wings (rise()). Now he also spins, throws burning feathers
## with his wings, and flies: only his shadow follows you, and then he comes down. After a few attacks he leans on his sword: that is your moment.
## Pictures, their times and the moments of the blows: Tools/pixel_kit/build_magma_knight.py. b_ in front = second half, u_ = the sword goes round behind him.

signal broke

const TIRED := 1.4
const FLY_HIGH := 150.0
const LINE := [Color("ffd98a"), Color("f07a34")]
const RINGS := [Vector2(574, 304), Vector2(294, 156), Vector2(434, 230)]      # outer, inner, and the one in between that is only there in the second half

## Middle of the arena, set by the fight.
var centre := Vector2.ZERO
var winged := false
var broken := false
## What the film shows at this moment: [picture, speed, stays at the last one]. Empty = he moves by himself.
var pose: Array = []
var _since := 0.0
var _last := ""
var _tired := 0
var _word := 0
var _shadow := Vector2.ZERO
var _drop := 0.0
var _going := Vector2.ZERO      # his speed, so that he does not start and stop like a machine
var _from := Vector2.ZERO
var _to := Vector2.ZERO
var _again := 0


func _ready() -> void:
	super()
	_asked = true      # nobody sneaks up on him
	aware = true
	_dir = Vector2.DOWN


func speaker() -> String:
	return Game.npcs.magma_lord.name


func set_talking(_on: bool) -> void:
	pass


func prompt() -> String:
	return "Talk" if state == State.DOWN else ""


func interact(room: Node) -> void:
	var lines: Array = Game.npcs.magma_lord.after
	room.talk(self, [lines[_word % lines.size()]])
	_word += 1


func look_at_point(at: Vector2) -> void:
	_dir = (at - global_position).normalized()
	_face(_dir)


func show_roar() -> void:
	start("greet", 0.0)


# --- pictures ---------------------------------------------------------------------

func _named(action: String) -> String:
	var b := "b_" + action
	return b if winged and visual.sprite_frames.has_animation("%s_%s" % [b, facing]) else action


func _play(action: String) -> void:
	super(_named(action))


func _hold(action: String, index: int) -> void:
	super(_named(action), index)


## The picture of a movement that belongs to this moment.
func _show(action: String, t: float) -> void:
	if _dir.y < -0.6 and action in ["combo", "leap"]:
		action = "u_" + action
	var times: Array = visual.meta.times[_named(action)]
	var i := 0
	while i < times.size() - 2 and t >= times[i + 1]:
		i += 1
	_hold(action, i)


func _long(action: String) -> float:
	return visual.meta.times[_named(action)].back()


func _mark(action: String, what: String) -> float:
	return visual.meta.marks[action][what]


## Every blow happens once, at its moment.
func _now(event: String, when: float) -> bool:
	return at_frame(event, 0, 1.0) if act_time >= when and not _fired.has(event) else false


func _update_visual() -> void:
	super()
	if pose.is_empty():
		return
	_since += get_physics_process_delta_time()
	var anim := "%s_%s" % [pose[0], facing]
	var n := visual.sprite_frames.get_frame_count(anim)
	var f := int(_since * float(pose[1]))
	visual.animation = anim
	visual.stop()
	visual.frame = mini(f, n - 1) if pose[2] else f % n


func show_pose(anim: String, fps: float, stay := false) -> void:
	pose = [anim, fps, stay]
	_since = 0.0


## Down already when the place is entered again: without the film he would have wings.
func lay_down() -> void:
	winged = true
	super()


# --- the two halves ------------------------------------------------------------------

func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if broken or not pose.is_empty() or air > 40.0:
		return false
	if is_tired():
		amount = roundf(amount * TIRED)
	if not winged:
		amount = minf(amount, health - max_health * 0.5)
	var ok := super(maxf(amount, 0.0), knock * 0.15)
	if ok and not winged and health <= max_health * 0.5 and state != State.DOWN:
		_break()
	return ok


func _break() -> void:
	broken = true
	passive = true
	_cancel_blasts()
	_knock = Vector2.ZERO
	velocity = Vector2.ZERO
	Audio.play("incapacitated")
	act = ""
	state = State.IDLE
	show_pose("down", 9.0, true)
	broke.emit()


func rise() -> void:
	broken = false
	winged = true
	pose = []
	_tired = 0
	start("greet", 0.0)


func is_tired() -> bool:
	return act == "pant"


func _incapacitate() -> void:
	air = 0.0
	super()
	Burst.spawn(get_parent(), position + Vector2(0, -60), Color("ff9a3c"), 60, 170.0, true)


# --- the fight -------------------------------------------------------------------------

func _think(_player: Player, dist: float, delta: float) -> void:
	if _tired >= (4 if winged else 3):
		_tired = 0
		start("pant", 0.0)
		return
	if ready_for("breath"):
		var options: Array[String] = []
		if dist < 150.0:
			options.append_array(["combo", "combo"])
		if dist > 110.0 and dist < 380.0 and ready_for("leap"):
			options.append("leap")
		if dist > 130.0 and dist < 420.0 and absf(_dir.x) > 0.72 and ready_for("thrust"):
			options.append_array(["thrust", "thrust"])
		if ready_for("rings"):
			options.append("rings")
		if winged:
			if dist < 210.0 and ready_for("whirl"):
				options.append("whirl")
			if dist > 120.0 and ready_for("gust"):
				options.append("gust")
			if ready_for("fly"):
				options.append("fly")
		if options.any(func(o: String) -> bool: return o != _last):
			options = options.filter(func(o: String) -> bool: return o != _last)
		if not options.is_empty():
			_last = options.pick_random()
			_tired += 1
			_going = Vector2.ZERO
			_again = 1 if _last == "gust" else 0
			start(_last, {"combo": 0.6, "leap": 3.0, "thrust": 3.0, "rings": 11.0, "whirl": 7.0, "gust": 6.0, "fly": 10.0}[_last])
			return
	var way := _dir + _dir.orthogonal() * _side * (0.3 if dist > 120.0 else 1.4)
	if dist < 84.0:
		way -= _dir * 0.9
	if randf() < delta * 0.5:
		_side = -_side
	_going = _going.lerp(way.normalized() * float(data.speed) * (1.25 if winged else 1.0), minf(1.0, delta * 4.0))
	velocity = _going
	_play("walk")
	visual.speed_scale = clampf(_going.length() / 78.0, 0.5, 1.3)


func _finish() -> void:
	super()
	_cool["breath"] = 0.22 if winged else 0.45


## Is somebody inside the swing? Measured on the floor, which we see from the side.
func _cut(player: Player, reach: float, arc: float, damage: float, knock: float) -> bool:
	Audio.play("swing", 0.08)
	WeaponSpark.spawn(get_parent(), position + _dir * 70.0 + Vector2(0, -30), "ember", _dir * 60.0, 9, 20.0)
	if player == null:
		return false
	var to := player.global_position - global_position
	var flat := Vector2(to.x, to.y / 0.68).length()
	if flat > reach or (flat > 40.0 and absf(rad_to_deg(_dir.angle_to(to))) > arc * 0.5):
		return false
	if player.take_hit(damage, to.normalized() * knock):
		player.shake(4.0)
		return true
	return false


## Turns after you, but not faster than a man in armour can turn.
func _turn(player: Player, delta: float, speed := 5.0) -> void:
	if player:
		_dir = Vector2.from_angle(rotate_toward(_dir.angle(), (player.global_position - global_position).angle(), delta * speed))
		_face(_dir)


## A step into the blow, but he does not walk through you.
func _step_in(player: Player, from: float, to: float, speed: float) -> void:
	if act_time >= from and act_time < to and (player == null or player.global_position.distance_to(global_position) > 64.0):
		velocity = _dir * speed * sin(PI * (act_time - from) / (to - from))


func _smash(player: Player, wide: float, damage: float) -> void:
	Audio.play("slam")
	var at := position + _dir * 46.0
	if player:
		player.shake(7.0)
		var d := player.global_position - at
		if Vector2(d.x, d.y / 0.68).length() < wide:
			player.take_hit(damage, d.normalized() * 240.0)
	Shockwave.spawn(get_parent(), at, wide + 18.0, 0.0, 280.0)._hit = true
	Burst.spawn(get_parent(), at, Color("ff9a3c"), 34, 180.0, true)
	dust(10, 110.0)
	var n := 5 if winged else 3
	for i in n:
		CrackLine.run(get_parent(), at, _dir.rotated(deg_to_rad(27.0) * (i - (n - 1) / 2.0)), 290.0 if winged else 235.0, 12.0)


func _move_greet(_player: Player, _delta: float) -> bool:
	_show("greet", act_time)
	if _now("fire", _mark("greet", "roar")):
		Audio.play("roar")
		Burst.spawn(get_parent(), position + Vector2(0, -90), Color("ffb850"), 40, 150.0, true)
	return act_time > _long("greet")


## Left, right, and then both hands over his head.
func _move_combo(player: Player, delta: float) -> bool:
	_show("combo", act_time)
	var hits := [_mark("combo", "hit1"), _mark("combo", "hit2"), _mark("combo", "hit3")]
	if act_time < hits[0] - 0.12 or (act_time > hits[1] + 0.12 and act_time < hits[2] - 0.12):
		_turn(player, delta, 6.0)
	elif act_time > hits[0] + 0.08 and act_time < hits[1] - 0.08:
		_turn(player, delta, 3.0)
	_step_in(player, hits[0] - 0.12, hits[0] + 0.10, 330.0)
	_step_in(player, hits[1] - 0.12, hits[1] + 0.10, 330.0)
	_step_in(player, hits[2] - 0.18, hits[2] + 0.02, 300.0)
	if _now("a", hits[0]):
		_cut(player, 142.0, 210.0, 13.0, 130.0)
	if _now("b", hits[1]):
		_cut(player, 142.0, 210.0, 13.0, 130.0)
	if _now("up", hits[1] + 0.3):
		Audio.play("charge", 0.05)
	if _now("c", hits[2]):
		_smash(player, 74.0, 21.0)
	return act_time > _long("combo")


## The sword glows, a line on the floor, and he is there.
func _move_thrust(player: Player, delta: float) -> bool:
	_show("thrust", act_time)
	var go := _mark("thrust", "go")
	var stop := _mark("thrust", "stop")
	if act_time < go - 0.14:
		_turn(player, delta, 7.0)
		_dir = Vector2(signf(_dir.x) * maxf(absf(_dir.x), 0.62), _dir.y).normalized()
		_to = position + _dir * 330.0
		return false
	if _now("ready", go - 0.14):
		Audio.play("charge", 0.05)
	if _now("go", go):
		_from = position
		Audio.play("swing", 0.05)
		dust(16, 120.0)
	if act_time >= go and act_time < stop and not is_on_wall():
		var k := (act_time - go) / (stop - go)
		velocity = _dir * 1330.0 * (1.0 - k)
		if position.distance_to(_from) > 38.0:
			_from = position
			GroundFire.light(get_parent(), position, 1.5, 5.0, 15.0)
		if player and not _fired.has("hit"):
			var to := player.global_position - global_position
			var along := to.dot(_dir)
			if along > -24.0 and along < 120.0 and absf(to.cross(_dir)) < 30.0:
				_fired["hit"] = true
				if player.take_hit(18.0, _dir * 220.0):
					player.shake(5.0)
	return act_time > _long("thrust")


## Down on his knees, up in the air, and the sword into the place where you were.
func _move_leap(player: Player, delta: float) -> bool:
	_show("leap", act_time)
	var up := _mark("leap", "up")
	var land := _mark("leap", "land")
	if act_time < up:
		_turn(player, delta, 8.0)
		return false
	if _now("up", up):
		_from = position
		var to := (player.global_position + player.velocity * 0.22 if player else position) - position
		_to = position + to.normalized() * clampf(to.length() - 52.0, 0.0, 330.0)
		_dir = to.normalized()
		_face(_dir)
		Audio.play("swing", 0.05)
		dust(14, 110.0)
	if act_time < land:
		var k := (act_time - up) / (land - up)
		velocity = (_to - _from) / (land - up) * (0.45 + 1.1 * k)
		air = 96.0 * sin(PI * minf(1.0, pow(k, 0.8)))
		return false
	air = 0.0
	if _now("land", land):
		_smash(player, 78.0, 20.0)
	return act_time > _long("leap")


## The sword goes into the floor, and the old stone rings catch fire: look which one glows.
func _move_rings(_player: Player, _delta: float) -> bool:
	_show("plant", act_time)
	if _now("in", _mark("plant", "hit")):
		Audio.play("slam", 0.05)
		dust(12, 90.0)
		var order: Array = [1, 2, 1] if winged else [0, 1]
		for i in order.size():
			FireRing.light(get_parent(), centre, RINGS[order[i]], 1.15 + i * 1.25, 1.35 if winged else 1.6, 14.0)
	return act_time > _long("plant")


## Round and round, after you. You can run away from it; afterwards he is out of breath.
func _move_whirl(player: Player, delta: float) -> bool:
	_show("whirl", act_time)
	var go := _mark("whirl", "go")
	var stop := _mark("whirl", "stop")
	if act_time < go:
		_turn(player, delta, 8.0)
		if _now("ready", 0.05):
			Audio.play("charge", 0.05)
			_going = Vector2.ZERO
		return false
	if act_time < stop:
		if player:
			_going = _going.lerp((player.global_position - global_position).normalized() * 188.0, minf(1.0, delta * 3.4))
		velocity = _going
		for i in 5:
			if _now("turn%d" % i, go + 0.08 + i * 0.28) and _cut(player, 132.0, 360.0, 10.0, 160.0):
				pass
	else:
		_going = _going.lerp(Vector2.ZERO, minf(1.0, delta * 9.0))
		velocity = _going
		_tired = 9
	return act_time > _long("whirl")


## The wings beat once and lose burning feathers, in your direction. And once more, between the first ones.
func _move_gust(player: Player, delta: float) -> bool:
	_show("gust", act_time)
	if act_time < _mark("gust", "throw") - 0.1:
		_turn(player, delta, 7.0)
	if _now("go", _mark("gust", "throw")):
		Audio.play("fire", 0.05)
		Audio.play("swing", 0.05)
		dust(16, 130.0)
		var n := 6 + _again
		for i in n:
			var way := _dir.rotated(deg_to_rad(15.0) * (i - (n - 1) / 2.0))
			var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
			p.setup("fire", way, 235.0, 10.0, false)
			p.position = position + way * 40.0
			get_parent().add_child(p)
	if _again > 0 and act_time > 0.82:
		_again -= 1
		_fired.clear()
		act_time = 0.16
	return act_time > _long("gust")


## Up. Only his shadow follows you, and the wings lose burning feathers. When the shadow stops he comes down.
func _move_fly(player: Player, delta: float) -> bool:
	var up := _long("rise")
	var fall := up + 2.5
	var hit := fall + 0.52
	if act_time < up:
		_show("rise", act_time)
		air = FLY_HIGH * smoothstep(0.22, 1.0, act_time / up)
		if _now("up", 0.24):
			Audio.play("swing", 0.05)
			dust(18, 130.0)
			_going = Vector2.ZERO
		return false
	if act_time < fall:
		_show("fly", fmod(act_time - up, 0.7))
		air = FLY_HIGH + sin((act_time - up) * 8.976 + 0.6) * 7.0
		if player:
			var way := player.global_position + Vector2(0, 4) - global_position
			_going = _going.lerp(way.limit_length(1.0) * minf(190.0, way.length() * 4.0), minf(1.0, delta * 6.0))
			velocity = _going
			_face(way)
		if _now("beat%d" % int((act_time - up) / 0.7), 0.0):
			Audio.play("swing", 0.2)
		_drop -= delta
		if _drop <= 0.0 and player:
			_drop = 0.24
			var at := player.position + Vector2.from_angle(randf() * TAU) * randf_range(24.0, 150.0) * Vector2(1.0, 0.7)
			if ((at - centre) / RINGS[0]).length() < 0.95:
				SkyDrop.drop(get_parent(), at)
		return false
	if act_time < hit:
		_show("dive", act_time - fall)
		if _now("stop", fall):
			Audio.play("gather", 0.05)
		var k := clampf((act_time - fall - 0.40) / 0.12, 0.0, 1.0)
		air = lerpf(air, FLY_HIGH + 16.0, minf(1.0, delta * 8.0)) if k <= 0.0 else (FLY_HIGH + 16.0) * (1.0 - k * k)
		return false
	air = 0.0
	_show("land", act_time - hit)
	if _now("land", hit):
		Audio.play("slam")
		Burst.spawn(get_parent(), position, Color("ff9a3c"), 46, 210.0, true)
		Shockwave.spawn(get_parent(), position, 200.0, 10.0, 165.0)
		if player:
			player.shake(8.0)
			var d := player.global_position - global_position
			if Vector2(d.x, d.y / 0.68).length() < 88.0:
				player.take_hit(24.0, d.normalized() * 260.0)
	return act_time - hit > _long("land")


## Out of breath. This is your moment.
func _move_pant(_player: Player, _delta: float) -> bool:
	_show("pant", fmod(act_time, _long("pant")))
	return act_time > (2.0 if winged else 2.4)


func _draw() -> void:
	super()
	if act == "thrust" and act_time > 0.2 and not _fired.has("go") and state != State.DOWN:
		var to := _to - position
		var on := _fired.has("ready")
		for i in int(to.length() / 8.0):
			if on or (i + int(_time * 20.0)) % 2:
				draw_rect(Rect2((_dir * (30.0 + i * 8.0)).round() + Vector2(-4, -2), Vector2(8, 4 if on else 2)), Color(LINE[0] if on and (i + int(_time * 30.0)) % 3 else LINE[1], 0.9 if on else 0.55))


func _draw_overlay() -> void:
	if not pose.is_empty() or broken:
		return
	if act == "fly" and act_time > 2.9 and air > 40.0:      # here he comes down
		for r in [88.0, 74.0]:
			PixelShapes.ring(overlay, Vector2.ZERO, r, Color("ffb04a", 0.9 if int(_time * 16.0) % 2 else 0.5), 2.0)
	super()
