class_name VolcanoKing
extends AshFoe
## The King of the Volcano. He has no weapon, only his fists, and he is fast.
## First half: seven fists (six quick ones, a pause, the hard one), one step to your back, open hands (hit him then and he throws you), and the run with the shoulder of rock.
## At half his strength he goes down on one knee (signal broke) and calls the lava of the whole mountain into himself (VolcanoFight). Then his fists burn, arms of lava come out of the
## floor, burning fists fall from the sky, and he lets a small sun fall on the arena.
## THE PLAYER CANNOT JUMP OR ROLL, ONLY RUN (205 a second, 122 when he walks). So every attack shows itself first, turns no more before it lands (marks "lock"), and leaves a way out:
## tests/king.gd measures that. Pictures and moments: Tools/pixel_kit/build_volcano_king.py. b_ = second half, u_ / d_ = to somebody higher up / lower down.

signal broke

const TIRED := 1.4            # what a blow is worth while he is out of breath
const WATER := 1.7            # the axe from the cold cave, only when he burns
const REACH := 132.0
const HALF := 34.0            # half as wide as a blow is
const HIGH := 165.0
const LINE := [Color("d9c4ea"), Color("8c76a8")]
const HOT := [Color("ffd98a"), Color("f07a34")]

## Middle of the arena, set by the fight.
var centre := Vector2.ZERO
## The lava of the mountain is in him.
var lit := false
var broken := false
## His fire is out for a moment.
var cold := false
## What the film shows at this moment: [picture, speed, stays at the last one]. Empty = he moves by himself.
var pose: Array = []
var _since := 0.0
var _last := ""
var _count := 0
var _word := 0
var _going := Vector2.ZERO
var _from := Vector2.ZERO
var _to := Vector2.ZERO
var _aim := Vector2.RIGHT      # where the blow goes: always more to the side than up or down, like his arms
var _look := ""                # u_, d_ or nothing
var _caught := false
var _ball := 0.0
var _steps := 0.0


func _ready() -> void:
	super()
	_asked = true      # nobody sneaks up on him
	aware = true
	_dir = Vector2.DOWN


func speaker() -> String:
	return Game.npcs.volcano_king.name


func set_talking(_on: bool) -> void:
	pass


func prompt() -> String:
	return "Talk" if state == State.DOWN else ""


func interact(room: Node) -> void:
	var lines: Array = Game.npcs.volcano_king.after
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
	var pics := visual.sprite_frames
	return b if pics.has_animation(b + "_side") and ((lit and not cold) or not pics.has_animation(action + "_side")) else action


func _play(action: String) -> void:
	super(_named(action))


func _hold(action: String, index: int) -> void:
	super(_named(action), index)


## The picture of a movement that belongs to this moment.
func _show(action: String, t: float) -> void:
	var times: Array = visual.meta.times[_named(action)]
	var i := clampi(int(t * 30.0), 0, times.size() - 2)
	while i < times.size() - 2 and t >= times[i + 1]:
		i += 1
	while i > 0 and t < times[i]:
		i -= 1
	_hold(action, i)


func _loop(action: String, t: float) -> void:
	_show(action, fmod(t, _long(action)))


func _long(action: String) -> float:
	return visual.meta.times[_named(action)].back()


func _mark(action: String, what: String) -> float:
	return visual.meta.marks[action][what]


## Everything happens once, at its moment.
func _now(event: String, when: float) -> bool:
	return at_frame(event, 0, 1.0) if act_time >= when and not _fired.has(event) else false


func _update_visual() -> void:
	super()
	_stand()
	if pose.is_empty():
		return
	_since += get_physics_process_delta_time()
	var anim := "%s_side" % pose[0]
	var n := visual.sprite_frames.get_frame_count(anim)
	var f := int(_since * float(pose[1]))
	visual.animation = anim
	visual.stop()
	visual.frame = mini(f, n - 1) if pose[2] else f % n


## His feet are not in the middle of his pictures: turned around they still have to stand on the same spot.
func _stand() -> void:
	visual.offset.x = float(visual.meta.foot[0] - visual.meta.frame[0]) if visual.flip_h else -float(visual.meta.foot[0])


func show_pose(anim: String, fps: float, stay := false) -> void:
	pose = [anim, fps, stay]
	_since = 0.0


func lay_down() -> void:
	super()


# --- the two halves ------------------------------------------------------------------

func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if broken or not pose.is_empty() or air > 40.0 or act == "throw":
		return false
	var player: Player = get_tree().get_first_node_in_group("player")
	if act == "wait" and act_time > _mark("wait", "ready"):
		if player and player.global_position.distance_to(global_position) < 150.0:
			_catch(player)
		else:
			Audio.play("hit_heavy", 0.1)
			Popup2D.spawn(get_parent(), position + Vector2(0, -170), "Caught", Color("d8e2f2"))
		return false
	if is_tired():
		amount = roundf(amount * TIRED)
	if lit and player and player.weapon_data().get("water", false):
		amount = roundf(amount * WATER)
	if not lit:
		amount = minf(amount, health - max_health * 0.5)
	var ok := super(maxf(amount, 0.0), knock * 0.12)
	if ok and not lit and health <= max_health * 0.5 and state != State.DOWN:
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
	show_pose("down", 18.0, true)
	broke.emit()


## The film is over: the second half.
func rise() -> void:
	broken = false
	lit = true
	cold = false
	pose = []
	_count = 0
	_cool["breath"] = 0.5
	act = ""


func is_tired() -> bool:
	return act in ["pant", "dizzy", "out"]


func _incapacitate() -> void:
	air = 0.0
	cold = true
	super()
	Burst.spawn(get_parent(), position + Vector2(0, -60), Color("ff9a3c"), 60, 170.0, true)


# --- the fight -------------------------------------------------------------------------

func _think(player: Player, dist: float, delta: float) -> void:
	if _count >= (5 if lit else 4):
		_count = 0
		start("pant", 0.0)
		return
	if ready_for("breath"):
		var options: Array[String] = []
		var beside := absf(_dir.y) < 0.80
		if dist < 185.0 and beside:
			options.append_array(["fists", "fists"])
			if lit:
				options.append_array(["burn", "burn"])
		if dist > 120.0 and ready_for("step"):
			options.append("step")
		if not lit and dist < 260.0 and ready_for("wait"):
			options.append("wait")
		if dist > 150.0 and ready_for("charge"):
			options.append("charge")
		if lit:
			if ready_for("ground"):
				options.append("ground")
			if ready_for("rain"):
				options.append("rain")
			if ready_for("sun") and health < max_health * 0.42:
				options.append("sun")
		if options.any(func(o: String) -> bool: return o != _last):
			options = options.filter(func(o: String) -> bool: return o != _last)
		if not options.is_empty():
			_last = options.pick_random()
			_count += 1
			_going = Vector2.ZERO
			_from = position
			start(_last, {"fists": 0.5, "burn": 0.5, "step": 4.5, "wait": 9.0, "charge": 7.0, "ground": 7.0, "rain": 11.0, "sun": 16.0}[_last])
			return
	# he wants to stand next to you, not above or below: that is where his arms go
	var side := signf(position.x - player.position.x)
	var spot := player.position + Vector2((side if side != 0.0 else 1.0) * 104.0, 0)
	var way := spot - position
	if randf() < delta * 0.4:
		_side = -_side
	var want := way.limit_length(1.0) if way.length() > 26.0 else _dir.orthogonal() * _side * 0.45
	_going = _going.lerp(want * float(data.speed) * (1.2 if lit else 1.0), minf(1.0, delta * 5.0))
	velocity = _going
	if _going.length() > 14.0:
		_play("walk")
		visual.speed_scale = clampf(_going.length() / 86.0, 0.6, 1.35)
	else:
		visual.speed_scale = 1.0
		_play("idle")


func _finish() -> void:
	super()
	_cool["breath"] = 0.28 if lit else 0.42


## Where the fist goes. His arms reach to the side, a bit up and a bit down.
func _take_aim(player: Player, delta: float, turn := 99.0) -> void:
	if player == null:
		return
	var to := player.global_position - global_position
	var want := Vector2(signf(to.x) * maxf(absf(to.x), absf(to.y) * 1.25 + 4.0), to.y).normalized()
	_aim = Vector2.from_angle(rotate_toward(_aim.angle(), want.angle(), delta * turn)) if turn < 90.0 and _aim.dot(want) > -0.2 else want
	_dir = _aim
	_face(_aim)
	_look = "u_" if _aim.y < -0.34 else "d_" if _aim.y > 0.34 else ""


## Is he in front of this fist?
func _punch(player: Player, reach: float, half: float, damage: float, knock: float) -> bool:
	Audio.play("swing", 0.12)
	var at := position + _aim * 92.0 + Vector2(0, -56)
	if lit:
		Burst.spawn(get_parent(), at, Color("ffb04a"), 6, 90.0, true)
	else:
		WeaponSpark.spawn(get_parent(), at, "spark", _aim * 90.0, 5, 8.0)
	if player == null:
		return false
	var to := player.global_position - global_position
	var along := to.dot(_aim)
	if along < -20.0 or along > reach or absf(to.cross(_aim)) > half:
		return false
	if player.take_hit(damage, _aim * knock):
		player.shake(4.0)
		Audio.play("hit_heavy", 0.1)
		return true
	return false


## He pulls his arm back slowly, so that you have the time to run: you cannot jump.
func _slow(until: float, delta: float) -> void:
	if act_time < until:
		act_time -= delta * 0.48


## A step into the blow, but he does not walk through you.
func _step_in(player: Player, from: float, to: float, speed: float) -> void:
	if act_time >= from and act_time < to and (player == null or player.global_position.distance_to(global_position) > 58.0):
		velocity = _aim * speed * sin(PI * (act_time - from) / (to - from))


func _move_greet(_player: Player, _delta: float) -> bool:
	_show("greet", act_time)
	if _now("crack", _mark("greet", "crack")):
		Audio.play("hit_heavy", 0.0)
	if _now("roar", _mark("greet", "roar")):
		Audio.play("roar")
		dust(16, 120.0)
	return act_time > _long("greet")


## Six quick ones that come after you slowly: run to the side, or away. Then he pulls his arm back: a line on the floor, and the seventh.
func _move_fists(player: Player, delta: float) -> bool:
	_slow(0.36, delta)
	if act_time < 0.22:
		_take_aim(player, delta)
	elif act_time < _mark("fists", "hit5"):
		_take_aim(player, delta, 0.9)
	elif act_time > _mark("fists", "wait") and act_time < _mark("fists", "lock"):
		_take_aim(player, delta, 7.0)
	_show(_look + "fists", act_time)
	if _now("ready", 0.12):
		Audio.play("charge", 0.05)
	for i in 6:
		var when := _mark("fists", "hit%d" % (i + 1))
		_step_in(player, when - 0.10, when + 0.06, 190.0)
		if _now("h%d" % i, when):
			_punch(player, REACH, HALF, 8.0, 90.0)
	var last := _mark("fists", "hit7")
	if _now("again", _mark("fists", "wait") + 0.1):
		Audio.play("charge", 0.05)
	if act_time >= last - 0.09 and act_time < last + 0.05:
		velocity = _aim * 980.0
	if _now("last", last):
		_punch(player, REACH + 26.0, HALF, 19.0, 260.0)
		Audio.play("slam", 0.1)
		dust(14, 130.0)
		Burst.spawn(get_parent(), position + _aim * 110.0 + Vector2(0, -50), Color("ffb04a") if lit else Color("d6cad2"), 20, 170.0, lit)
		if player:
			player.shake(3.5)
	return act_time > _long("fists")


## Gone. Only what he left behind in the air is still there. Then he stands at your back and pulls his arm: run on, do not turn around.
func _move_step(player: Player, delta: float) -> bool:
	var go := _mark("step", "go")
	var stop := _mark("step", "stop")
	if act_time < go:
		_take_aim(player, delta)
	if _now("ready", 0.10):
		Audio.play("gather", 0.05)
	if _now("go", go):
		_from = position
		var past := (player.position - position).normalized() if player else _aim
		past = Vector2(signf(past.x if past.x != 0.0 else 1.0) * maxf(absf(past.x), 0.8), past.y * 0.4).normalized()
		_to = (player.position if player else position) + past * 96.0
		_to = _to.clamp(arena.position + Vector2(70, 10), arena.end - Vector2(70, 10))
		if player and _to.distance_to(player.position) < 60.0:      # you stand at the wall: then he comes to this side
			_to = player.position - past * 96.0
		_dir = past
		_face(_dir)
		Audio.play("swing", 0.05)
		dust(18, 130.0)
	if act_time >= go and act_time < stop:
		var k := smoothstep(0.0, 1.0, (act_time - go) / (stop - go))
		if int(act_time * 60.0) % 2 == 0:
			_shade()
		global_position += _from.lerp(_to, k) - position      # through everything: he only steps on the floor
	if _now("there", stop):
		position = _to
		dust(10, 90.0)
		Audio.play("charge", 0.05)
	if act_time >= stop and act_time < _mark("step", "lock"):
		_take_aim(player, delta, 12.0 if act_time > stop + 0.1 else 99.0)
	_show("step", act_time)
	var hit := _mark("step", "hit")
	if act_time >= hit - 0.08 and act_time < hit + 0.05:
		velocity = _aim * 520.0
	if _now("hit", hit):
		_punch(player, REACH + 10.0, HALF + 6.0, 16.0, 220.0)
		Audio.play("slam", 0.1)
	return act_time > _long("step")


func _shade() -> void:
	var s := AfterImage.new()
	s.texture = visual.sprite_frames.get_frame_texture(visual.animation, visual.frame)
	s.centered = false
	s.offset = visual.offset
	s.scale = visual.scale
	s.flip_h = visual.flip_h
	s.position = position
	s.modulate = Color(1.7, 0.75, 0.35, 0.5) if lit else Color(0.8, 0.6, 1.2, 0.5)
	get_parent().add_child(s)


## His hands are open. Do nothing and he drops them; hit him, and he has you.
func _move_wait(player: Player, delta: float) -> bool:
	if act_time < 1.7:
		_take_aim(player, delta, 3.0)
	_show("wait", act_time)
	if _now("ready", _mark("wait", "ready")):
		Audio.play("gather", 0.05)
	if act_time > _long("wait"):
		act = ""
		start("pant", 0.0)
	return false


func _catch(player: Player) -> void:
	start("throw", 0.0)
	_caught = player.state != Player.State.DOWN and player.controls_enabled
	Audio.play("hit_heavy", 0.0)
	Popup2D.spawn(get_parent(), position + Vector2(0, -170), "Caught", Color("ffd98a"))
	_take_aim(player, 1.0)
	_from = player.global_position
	_to = (global_position - Vector2(_aim.x, _aim.y * 0.3).normalized() * 128.0).clamp(arena.position + Vector2(50, 20), arena.end - Vector2(50, 10))
	if _to.distance_to(global_position) < 70.0:
		_to = global_position + Vector2(0, 90)
	if _caught:
		player.controls_enabled = false


## Over his head, and down on the other side.
func _move_throw(player: Player, _delta: float) -> bool:
	_show("throw", act_time)
	var a := _mark("throw", "catch")
	var b := _mark("throw", "slam")
	if _caught and player:
		if act_time >= a and act_time < b:
			var k := (act_time - a) / (b - a)
			player.velocity = Vector2.ZERO
			player.global_position = _from.lerp(_to, smoothstep(0.15, 1.0, k)) + Vector2(0, -130.0 * sin(PI * pow(k, 0.8)))
		elif act_time >= b:
			_caught = false
			player.global_position = _to
			player.controls_enabled = true
			player.take_hit(17.0, Vector2.ZERO)
			player.shake(6.0)
			Audio.play("slam")
			Burst.spawn(get_parent(), _to, Color("a89ab2"), 24, 150.0)
	return act_time > _long("throw")


## The shoulder of rock first, straight on until something stops him. That is the wall, if you are not there.
func _move_charge(player: Player, delta: float) -> bool:
	var lock := _mark("charge", "lock")
	var go := _mark("charge", "go")
	if act_time < lock:
		var to := (player.global_position - global_position).normalized() if player else _dir
		_aim = Vector2.from_angle(rotate_toward(_dir.angle(), to.angle(), delta * 9.0))
		_dir = _aim
		_face(_dir)
	if _now("ready", 0.15):
		Audio.play("charge", 0.05)
	if act_time < go:
		_show("charge", act_time)
		return false
	if _now("go", go):
		Audio.play("roar", 0.1)
		dust(18, 130.0)
	_loop("run", act_time - go)
	velocity = _dir * 640.0
	_steps -= delta
	if _steps <= 0.0:
		_steps = 0.09
		dust(4, 60.0)
		_shade()
		if lit:
			GroundFire.light(get_parent(), position, 1.2, 6.0, 15.0)
	if player and not _fired.has("hit"):
		var to := player.global_position - global_position
		if to.dot(_dir) > -26.0 and to.dot(_dir) < 62.0 and absf(to.cross(_dir)) < HALF:
			_fired["hit"] = true
			if player.take_hit(20.0, _dir * 330.0):
				player.shake(6.0)
	var out := not arena.grow(-4.0).has_point(position + _dir * 12.0)
	if (act_time > go + 0.12 and (is_on_wall() or out)) or act_time > go + 2.2:
		_crash(player)
	return false


func _crash(player: Player) -> void:
	act = ""
	Audio.play("slam")
	Burst.spawn(get_parent(), position + _dir * 40.0 + Vector2(0, -60), Color("a89ab2"), 46, 210.0)
	if player:
		player.shake(9.0)
		for i in 3:
			SkyDrop.drop(get_parent(), (position + Vector2.from_angle(randf() * TAU) * randf_range(70.0, 170.0) * Vector2(1.0, 0.7)).clamp(arena.position, arena.end), true, 9.0, 1.15)
	start("dizzy", 0.0)


## He has run into his own wall. This is your moment.
func _move_dizzy(_player: Player, _delta: float) -> bool:
	if act_time < _long("crash"):
		_show("crash", act_time)
	else:
		_loop("dizzy", act_time - _long("crash"))
	return act_time > (2.3 if lit else 2.8)


## Out of breath. This too.
func _move_pant(_player: Player, _delta: float) -> bool:
	_loop("pant", act_time)
	return act_time > (1.7 if lit else 2.1)


# --- second half -----------------------------------------------------------------------

## His fist goes into the floor, and arms of lava come up where you stand: a ring shows it. Keep walking, and change your way.
func _move_ground(player: Player, delta: float) -> bool:
	if act_time < 0.6:
		_take_aim(player, delta)
	_show("ground", act_time)
	if _now("ready", 0.2):
		Audio.play("charge", 0.05)
	if _now("hit", _mark("ground", "hit")):
		Audio.play("slam")
		dust(16, 120.0)
		Burst.spawn(get_parent(), position + _dir * 40.0, Color("ff9a3c"), 34, 170.0, true)
		if player:
			player.shake(6.0)
	for i in 6:
		if _now("arm%d" % i, _mark("ground", "hit") + 0.05 + i * 0.26) and player:
			var at := player.position + (player.velocity * 0.30 if i % 2 else Vector2.ZERO)
			LavaFist.rise(get_parent(), at.clamp(arena.position, arena.end), 0.78)
	return act_time > _long("ground")


## Two burning punches, and one from below that takes him into the air. Where he comes down there is a ring.
func _move_burn(player: Player, delta: float) -> bool:
	_slow(0.36, delta)
	if act_time < 0.22:
		_take_aim(player, delta)
	elif act_time < 0.66:
		_take_aim(player, delta, 1.1)
	elif act_time > 0.85 and act_time < _mark("burn", "lock"):
		_take_aim(player, delta, 6.0)
	_show("burn", act_time)
	if _now("ready", 0.12):
		Audio.play("charge", 0.05)
	for i in 2:
		var when := _mark("burn", "hit%d" % (i + 1))
		_step_in(player, when - 0.12, when + 0.08, 250.0)
		if _now("h%d" % i, when):
			_punch(player, REACH, HALF, 11.0, 120.0)
			GroundFire.light(get_parent(), position + _aim * 112.0, 1.4, 6.0, 15.0)
	var up := _mark("burn", "hit3")
	var land := _mark("burn", "land")
	if act_time >= up - 0.10 and act_time < up + 0.06:
		velocity = _aim * 560.0
	if _now("up", up):
		_punch(player, REACH - 14.0, HALF, 18.0, 240.0)
		Audio.play("fire", 0.05)
		_track(GroundBlast.spawn(get_parent(), position + _aim * 20.0, 62.0, 11.0, land - up, "fire"))
	air = 64.0 * sin(PI * clampf((act_time - up + 0.05) / (land - up + 0.05), 0.0, 1.0)) if act_time > up - 0.05 and act_time < land else 0.0
	return act_time > _long("burn")


## He hits the sky, and the sky comes down in pieces. Look at the shadows; every third one is meant for you.
func _move_rain(player: Player, _delta: float) -> bool:
	_show("rain", act_time)
	for i in int(_mark("rain", "count")):
		if _now("f%d" % i, _mark("rain", "first") + i * _mark("rain", "beat")):
			Audio.play("swing", 0.2)
			Burst.spawn(get_parent(), position + Vector2(20.0 * signf(_dir.x), -170), Color("ffb04a"), 6, 80.0, true)
			if player:
				for n in 2:
					var at := player.position
					if i % 3 or n:
						at += Vector2.from_angle(i * 2.4 + n * PI + randf_range(-0.3, 0.3)) * randf_range(80.0, 230.0) * Vector2(1.0, 0.72)
					if arena.has_point(at):
						LavaFist.fall(get_parent(), at, 1.0)
	return act_time > _long("rain")


## Up, over the middle. All his fire goes into one ball. Three dark roads on the floor: that is where the rings of fire do not come.
func _move_sun(_player: Player, delta: float) -> bool:
	var up := _long("crouch")
	var fall := up + 2.5
	var land := fall + 0.22
	if act_time < up:
		_show("crouch", act_time)
		if _now("ready", 0.1):
			Audio.play("gather", 0.0)
		if _now("up", _mark("crouch", "up")):
			_from = position
			Audio.play("swing", 0.0)
			dust(20, 140.0)
			var way := randf() * TAU
			SunWave.shine(get_parent(), centre, way, fall + 0.22 - act_time)
			_track(GroundBlast.spawn(get_parent(), centre, 128.0, 26.0, land - act_time, "fire"))
		if act_time > _mark("crouch", "up"):
			air = HIGH * 0.4 * (act_time - _mark("crouch", "up")) / (up - _mark("crouch", "up"))
		return false
	if act_time < fall:
		_show("hover", fmod(act_time - up, _long("hover")))
		air = lerpf(air, HIGH + 6.0 * sin((act_time - up) * 7.0), minf(1.0, delta * 6.0))
		global_position += (centre + Vector2(0, 2) - position) * minf(1.0, delta * 5.0)
		_ball = minf(1.0, (act_time - up) / 1.7)
		if int(act_time * 60.0) % 5 == 0:
			Burst.spawn(get_parent(), position + Vector2(randf_range(-60, 60), -air - 190.0), Color("ffb04a"), 3, 60.0, true)
		return false
	if act_time < land:
		_show("smash", (act_time - fall) * 0.4)
		var k := (act_time - fall) / (land - fall)
		air = HIGH * (1.0 - k * k)
		return false
	air = 0.0
	if _now("land", land):
		_ball = 0.0
		cold = true
		Audio.play("slam")
		Audio.play("fire")
		Burst.spawn(get_parent(), position, Color("ff9a3c"), 80, 300.0, true)
		var player: Player = get_tree().get_first_node_in_group("player")
		if player:
			player.shake(12.0)
	_show("smash", 0.09 + act_time - land)
	if act_time > land + 0.7:
		act = ""
		start("out", 0.0)
	return false


## His fire is out. The best moment of the whole fight.
func _move_out(_player: Player, _delta: float) -> bool:
	cold = act_time < 3.3
	_loop("pant", act_time)
	if _now("back", 3.3):
		Audio.play("fire")
		Burst.spawn(get_parent(), position + Vector2(0, -90), Color("ffb04a"), 40, 150.0, true)
	return act_time > 3.6


# --- signs on the floor ------------------------------------------------------------------

func _draw() -> void:
	super()
	if state == State.DOWN or broken:
		return
	var col: Array = HOT if lit else LINE
	if act == "charge" and act_time > 0.15 and not _fired.has("go"):
		_road(760.0, act_time > _mark("charge", "lock"), col)
	elif act == "fists" and act_time > _mark("fists", "wait") + 0.1 and act_time < _mark("fists", "hit7"):
		_road(REACH + 120.0, act_time > _mark("fists", "lock"), col)
	elif act == "step" and act_time > _mark("step", "stop") + 0.08 and act_time < _mark("step", "hit"):
		_road(REACH + 40.0, act_time > _mark("step", "lock"), col)
	elif act == "burn" and act_time > 0.95 and act_time < _mark("burn", "hit3"):
		_road(REACH + 40.0, act_time > _mark("burn", "lock"), col)


## Where it will go. As long as he still aims it flickers; when it is steady it does not turn any more.
func _road(long: float, sure: bool, col: Array) -> void:
	for i in int(long / 10.0):
		if sure or (i + int(_time * 18.0)) % 2:
			for side: float in [-1.0, 1.0]:
				draw_rect(Rect2((_dir * (34.0 + i * 10.0) + _dir.orthogonal() * side * HALF * 0.8).round() - Vector2(3, 1), Vector2(6, 3)), Color(col[0] if sure else col[1], 0.95 if sure else 0.6))


func _draw_overlay() -> void:
	if not pose.is_empty() or broken:
		return
	if _ball > 0.0:
		var at := Vector2(0, -air - 196.0)
		for i in 4:
			var r: float = [52.0, 44.0, 34.0, 20.0][i] * _ball + sin(_time * (9.0 + i) + i) * 2.0
			PixelShapes.disc(overlay, at, r, [Color("c8401e"), Color("f07a2a"), Color("ffb545"), Color("fff0b0")][i], 1.0)
	super()
