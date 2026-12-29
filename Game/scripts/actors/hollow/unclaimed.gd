class_name Unclaimed
extends AshFoe
## The Unclaimed: everybody who was sent to Death in a boat when nobody was there any more to meet them. They grew together and carry their boats. Easter egg mission, only after Vorath, and easier than him.
## First half: a sweep of his arm, both fists down with a ring that has a gap, arms out of the black, a boat thrown along a road, down into the black and up under you, the lantern that makes people stand up.
## At half health the faces wake up (signal broke, UnclaimedFight). Second half: the same, faster and more of it, a cry with circles of arms, and he drags himself over you.
## After four or five attacks his lantern falls: then he sees nothing and every blow counts more.
## THE PLAYER CANNOT JUMP OR ROLL, ONLY RUN (205 a second): tests/landing.gd PART=3 measures that every attack has a way out.
## Pictures and moments: Tools/pixel_kit/build_unclaimed.py.

signal broke

const TIRED := 1.45
const AWAKE := "res://assets/characters/enemies/unclaimed/unclaimed_awake.png"
const COOL := {"sweep": 3.0, "slam": 5.0, "reach": 7.0, "throw": 5.0, "dive": 9.0, "light": 13.0, "cry": 11.0, "haul": 7.0}
const HAND := 148.0          # how far in front of him his fists come down

var lit := false             # second half
var broken := false
var _second: SpriteFrames
var pose: Array = []
var under := false           # he is down in the black
var _since := 0.0
var _count := 0
var _going := Vector2.ZERO
var _side_now := -1.0
var _aim := Vector2.LEFT
var _to := Vector2.ZERO
var _recent: Array[String] = []
var _step := 0
var _left := 0
var _gap := 0.0
var _mouth: DeadFx.Mouth
var _beam: DeadFx.Beam
var _swing_way := 0.0


func _ready() -> void:
	super()
	_asked = true
	aware = true
	_dir = Vector2.LEFT
	_second = _with_sheet(load(AWAKE))


## The same pictures with the other sheet behind them. Made when he comes into the place, not in the middle of the fight.
func _with_sheet(sheet: Texture2D) -> SpriteFrames:
	var from := visual.sprite_frames
	var to := SpriteFrames.new()
	for anim in from.get_animation_names():
		if anim != &"default":
			to.add_animation(anim)
		to.set_animation_speed(anim, from.get_animation_speed(anim))
		to.set_animation_loop(anim, from.get_animation_loop(anim))
		for i in from.get_frame_count(anim):
			var old: AtlasTexture = from.get_frame_texture(anim, i)
			var pic := AtlasTexture.new()
			pic.atlas = sheet
			pic.region = old.region
			pic.margin = old.margin
			to.add_frame(anim, pic, from.get_frame_duration(anim, i))
	return to


func wake_faces() -> void:
	var now := visual.animation
	var at := visual.frame
	visual.sprite_frames = _second
	visual.animation = now
	visual.frame = at


func look_at_point(at: Vector2) -> void:
	_dir = (at - global_position).normalized()
	_face(_dir)


func show_roar() -> void:
	start("greet", 0.0)


# --- pictures ---------------------------------------------------------------------

func _show(action: String, t: float) -> void:
	var times: Array = visual.meta.times[action]
	var i := clampi(int(t * 30.0), 0, times.size() - 2)
	while i < times.size() - 2 and t >= times[i + 1]:
		i += 1
	while i > 0 and t < times[i]:
		i -= 1
	_hold(action, i)


func _loop(action: String, t: float) -> void:
	_show(action, fmod(t, _long(action)))


func _long(action: String) -> float:
	return visual.meta.times[action].back()


func _mark(action: String, what: String) -> float:
	return visual.meta.marks[action][what]


func _now(event: String, when: float) -> bool:
	return at_frame(event, 0, 1.0) if act_time >= when and not _fired.has(event) else false


func _update_visual() -> void:
	super()
	visual.offset.x = float(visual.meta.foot[0] - visual.meta.frame[0]) if visual.flip_h else -float(visual.meta.foot[0])
	glow.visible = false
	visual.visible = not under
	queue_redraw()
	if pose.is_empty():
		return
	_since += get_physics_process_delta_time()
	if pose[1]:
		_loop(pose[0], _since)
	else:
		_show(pose[0], minf(_since, _long(pose[0]) - 0.001))


func show_pose(anim: String, loop := false) -> void:
	pose = [anim, loop]
	_since = 0.0


## Where his lantern hangs right now, measured from his feet.
func lamp() -> Vector2:
	var list: Array = visual.meta.lamp.get(String(visual.animation).trim_suffix("_side"), [])
	if list.is_empty():
		return Vector2(140, -190)
	var q: Array = list[mini(visual.frame, list.size() - 1)]
	return Vector2(q[0] * (-2.0 if visual.flip_h else 2.0), q[1] * 2.0)


# --- being hit ------------------------------------------------------------------------

func is_tired() -> bool:
	return act == "pant" and act_time > 0.3


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if broken or not pose.is_empty() or under or act == "greet":
		return false
	if is_tired():
		amount = roundf(amount * TIRED)
	if not lit:
		amount = minf(amount, health - max_health * 0.5)
	var ok := super(maxf(amount, 0.0), knock * 0.03)
	if ok and state != State.DOWN and not lit and health <= max_health * 0.5:
		_break()
	return ok


func hold_fast(_seconds: float) -> void:
	pass


func clear() -> void:
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	_cancel_blasts()
	_mouth = null
	_beam = null


func _break() -> void:
	broken = true
	passive = true
	clear()
	_knock = Vector2.ZERO
	velocity = Vector2.ZERO
	act = ""
	state = State.IDLE
	Audio.play("incapacitated")
	show_pose("pant", true)
	broke.emit()


func rise() -> void:
	broken = false
	lit = true
	pose = []
	_count = 0
	_cool.clear()
	_cool["breath"] = 0.7
	act = ""


func _incapacitate() -> void:
	clear()
	super()
	Burst.spawn(get_parent(), position + Vector2(0, -90), Color("c890ff"), 60, 220.0, true)


# --- the fight ------------------------------------------------------------------------

func _think(player: Player, dist: float, delta: float) -> void:
	if _count >= (5 if lit else 4):
		_count = 0
		start("pant", 0.0)
		return
	if ready_for("breath"):
		var options: Array[String] = []
		if dist < 210.0:
			options.append_array(["sweep", "sweep", "slam"])
		else:
			options.append_array(["throw", "throw"])
		options.append_array(["slam", "reach", "reach", "throw", "dive", "light"])
		if lit:
			options.append_array(["cry", "cry", "haul", "dive"])
		options = options.filter(func(o: String) -> bool: return ready_for(o) and o not in _recent)
		if not options.is_empty():
			var pick: String = options.pick_random()
			_recent.append(pick)
			if _recent.size() > 2:
				_recent.pop_front()
			_count += 1
			_going = Vector2.ZERO
			start(pick, COOL[pick] * (0.75 if lit else 1.0))
			return
	# he drags himself to you on his hands
	var side := signf(position.x - player.position.x)
	var way := player.position + Vector2((side if side != 0.0 else 1.0) * 150.0, -4) - position
	var want := way.limit_length(1.0) if way.length() > 34.0 else Vector2.ZERO
	_going = _going.lerp(want * float(data.speed) * (1.3 if lit else 1.0), minf(1.0, delta * 3.0))
	velocity = _going
	if _going.length() > 12.0:
		_play("walk")
		visual.speed_scale = clampf(_going.length() / 60.0, 0.6, 1.6)
	else:
		visual.speed_scale = 1.0
		_play("idle")


func start(move: String, cooldown: float) -> void:
	super(move, cooldown)
	visual.speed_scale = 1.0
	_step = 0


func _finish() -> void:
	super()
	_left = 0
	_cool["breath"] = 0.35 if lit else 0.6


## Which side he looks at.
func _turn(player: Player) -> void:
	if player == null:
		return
	var to := player.global_position - global_position
	if absf(to.x) > 14.0:
		_side_now = signf(to.x)
	_aim = Vector2(_side_now, 0)
	_dir = _aim
	_face(_aim)


func _pace() -> float:
	return 1.15 if lit else 1.0


## From asleep under his boats to all of him.
func _move_greet(_player: Player, _delta: float) -> bool:
	_show("greet", act_time)
	if _now("creak", 0.2) or _now("creak2", 1.3):
		Audio.play("dig", 0.1)
		dust(8, 90.0)
	if _now("eyes", _mark("greet", "eyes")):
		Audio.play("gather", 0.0)
	if _now("roar", _mark("greet", "roar")):
		Audio.play("roar", 0.0)
		dust(20, 170.0)
	return act_time > _long("greet")


## His arm over the ground, half a circle in front of him. Behind him is free.
func _move_sweep(player: Player, delta: float) -> bool:
	act_time += delta * (_pace() - 1.0)
	_show("sweep", act_time)
	if act_time < _mark("sweep", "lock"):
		_turn(player)
	if _now("ready", 0.15):
		Audio.play("charge", 0.05)
	if _now("hit", _mark("sweep", "hit")):
		Audio.play("swing", 0.0)
		Audio.play("hit_heavy", 0.1)
		dust(14, 150.0)
		if player:
			player.shake(3.0)
			var to := player.global_position - global_position
			if DeadFx.flat(to).length() < 214.0 and (absf(rad_to_deg(_aim.angle_to(DeadFx.flat(to)))) < 78.0 or to.length() < 26.0):
				player.take_hit(20.0, to.normalized() * 260.0)
	return act_time > _long("sweep") - (0.25 if lit else 0.0)


## Both fists. Get away from where they come down, then run through the gap of the ring. In the second half three times.
func _move_slam(player: Player, delta: float) -> bool:
	act_time += delta * (_pace() - 1.0)
	var anim := "slam" if _step == 0 else "slam2"
	var hit := _mark(anim, "hit")
	_show(anim, act_time)
	var lock := hit - 0.62
	if act_time < lock:
		_turn(player)
	if _now("ready", 0.1):
		Audio.play("charge", 0.05)
	if _now("mark", maxf(0.02, lock)):
		_to = position + Vector2(_aim.x * HAND, 6)
		_track(GroundBlast.spawn(get_parent(), _to, 80.0, 23.0, (hit - act_time) / _pace(), "shade"))
	if _now("boom", hit):
		dust(18, 170.0)
		if player:
			player.shake(8.0)
		_ring(player, _step, 158.0 if lit else 150.0)
	if lit and _step < 2 and act_time > hit + 0.24:
		_step += 1
		act_time = 0.0
		_fired.clear()
		return false
	return act_time > _long(anim)


## The gap of the next ring is never further from the last one than you can run.
func _ring(player: Player, i: int, speed: float) -> void:
	if i == 0:
		_gap = (DeadFx.flat(player.global_position - _to).angle() if player else 0.0) + (0.5 if randf() < 0.5 else -0.5)
	else:
		_gap += randf_range(0.5, 0.75) * (1.0 if randf() < 0.5 else -1.0)
	StarFx.Halo.send(get_parent(), _to, _gap, speed)


## His hands go into the ground, and come out where you are. Keep walking.
func _move_reach(player: Player, _delta: float) -> bool:
	var into := _long("dig")
	var n := 9 if lit else 6
	var beat := 0.36 if lit else 0.48
	var stay := n * beat + 0.4
	if act_time < into:
		_show("dig", act_time)
		if act_time < 0.4:
			_turn(player)
		if _now("in", _mark("dig", "in")):
			Audio.play("slam")
			dust(16, 130.0)
			if player:
				player.shake(4.0)
		return false
	if act_time < into + stay:
		_loop("digging", act_time - into)
		for i in n:
			if _now("arm%d" % i, into + 0.05 + i * beat) and player:
				var at := player.position + player.velocity * (0.55 if i % 3 == 2 else 0.0)
				DeadFx.PoolArm.grow(get_parent(), at.clamp(arena.position - Vector2(300, 60), arena.end + Vector2(300, 160)), 0.80 if lit else 0.90)
				if lit and i % 3 == 0:
					DeadFx.PoolArm.grow(get_parent(), player.position + Vector2.from_angle(randf() * TAU) * randf_range(90.0, 150.0), 1.0)
		return false
	_show("undig", act_time - into - stay)
	return act_time > into + stay + _long("undig")


## He pulls a boat out of the black and throws it. Two lines show the road; step out of them. In the second half twice.
func _move_throw(player: Player, delta: float) -> bool:
	act_time += delta * (_pace() - 1.0)
	_show("throw", act_time)
	var go := _mark("throw", "go")
	if act_time < go - 0.52:
		_turn(player)
		if player:
			_to = (player.global_position - _from_hand()).normalized()
	if _now("grab", _mark("throw", "grab")):
		Audio.play("dig", 0.0)
		dust(12, 110.0)
	if _now("go", go):
		Audio.play("swing", 0.0)
		DeadFx.DeadBoat.throw(get_parent(), _from_hand() + _to * 96.0, _to, 112.0, 680.0, 440.0 if lit else 400.0)
	if lit and _left == 0 and act_time > go + 0.25:
		_left = 1
		act_time = 0.40
		_fired.clear()
		return false
	return act_time > _long("throw")


func _from_hand() -> Vector2:
	return position + Vector2(_side_now * 50.0, 2)


## Down into the black, and up where the hands are.
func _move_dive(player: Player, _delta: float) -> bool:
	match _step:
		0:
			_show("sink", act_time)
			if _now("in", 0.55):
				Audio.play("slam")
				dust(16, 130.0)
			if _now("own", 0.45):
				var own := DeadFx.Mouth.open(get_parent(), position)
				own.sure = true
				_mouth = own
			if act_time > _long("sink"):
				under = true
				_step = 1
				act_time = 0.0
				if is_instance_valid(_mouth):
					_mouth.closing = 0.0
				Audio.play("hole", 0.0)
		1:
			var follow := 0.75 if lit else 1.0
			if _now("open", 0.3) and player:
				position = player.position.clamp(arena.position, arena.end)
				_mouth = DeadFx.Mouth.open(get_parent(), position)
			if act_time > 0.3 and act_time < 0.3 + follow and player and is_instance_valid(_mouth):
				position = position.lerp(player.position.clamp(arena.position, arena.end), 0.10)
				_mouth.position = position
			if act_time > 0.3 + follow + 0.42:
				_step = 2
				act_time = 0.0
				_fired.clear()
				under = false
				_turn(player)
			elif act_time > 0.3 + follow and is_instance_valid(_mouth) and not _mouth.sure:
				_mouth.sure = true
				Audio.play("alert", 0.0)
		2:
			_show("rise", act_time)
			var hit := _mark("rise", "hit") - 0.12
			if _now("up", hit):
				Audio.play("slam")
				Audio.play("roar", 0.05)
				dust(24, 200.0)
				if player:
					player.shake(9.0)
					var to := player.global_position - global_position
					if DeadFx.flat(to).length() < DeadFx.Mouth.R + 6.0:
						player.take_hit(24.0, to.normalized() * 280.0)
				if is_instance_valid(_mouth):
					_mouth.closing = 0.0
				if lit:
					_to = position
					_ring(player, 0, 150.0)
			if act_time > _long("rise"):
				if lit and _left == 0 and randf() < 0.5:
					_left = 1
					_step = 0
					act_time = 0.0
					_fired.clear()
					return false
				return true
	return false


## His lantern swings. Where the light falls, people stand up and walk to you. Stay out of it, or hit them.
func _move_light(player: Player, _delta: float) -> bool:
	var into := _long("lamp_in")
	var stay := 3.6 if not lit else 4.4
	if act_time < into:
		_turn(player)
		_show("lamp_in", act_time)
		if _now("ready", 0.2):
			Audio.play("gather", 0.0)
		return false
	if _now("on", into) and player:
		_beam = DeadFx.Beam.new()
		_beam.position = position + Vector2(_side_now * 110.0, 0)
		get_parent().add_child(_beam)
		_swing_way = DeadFx.flat(player.global_position - _beam.position).angle()
		Audio.play("beam", 0.0)
	if act_time < into + stay:
		var t := act_time - into
		_loop("lamp", t)
		if is_instance_valid(_beam):
			_beam.from = position + lamp() - _beam.position
			_beam.way = _swing_way + 0.85 * sin(t * TAU / _long("lamp")) * _side_now
			_beam.power = clampf(t / 0.3, 0.0, 1.0) * clampf((stay - t) / 0.3, 0.0, 1.0)
			var n := 10 if lit else 7
			for i in n:
				if _now("w%d" % i, into + 0.4 + i * (stay - 1.0) / n):
					var at := _beam.position + Vector2(cos(_beam.way), sin(_beam.way) * PixelShapes.GROUND) * randf_range(120.0, 360.0)
					if player and _beam.has(player.global_position):
						at = player.position + Vector2.from_angle(randf() * TAU) * Vector2(92, 66)
					DeadFx.Walker.rise(get_parent(), at.clamp(arena.position - Vector2(260, 0), arena.end + Vector2(260, 160)), 92.0 if lit else 80.0)
		return false
	if is_instance_valid(_beam):
		_beam.queue_free()
		_beam = null
	_show("lamp_out", act_time - into - stay)
	return act_time > into + stay + _long("lamp_out")


## Second half: all the faces cry, and circles of arms come up around him, further and further. Stand between two of them.
func _move_cry(player: Player, _delta: float) -> bool:
	var into := _long("cry_in")
	var stay := 2.6
	if act_time < into:
		_turn(player)
		_show("cry_in", act_time)
		if _now("roar", _mark("cry_in", "open")):
			Audio.play("roar", 0.05)
			if player:
				player.shake(6.0)
		return false
	if act_time < into + stay:
		_loop("cry", act_time - into)
		for k in 5:
			if _now("c%d" % k, into + 0.1 + k * 0.42):
				var r := 100.0 + k * 78.0
				var n := 5 + k * 3
				for i in n:
					var a := TAU * (i + (0.5 if k % 2 else 0.0)) / n
					var at := position + Vector2(cos(a), sin(a) * PixelShapes.GROUND) * r
					if arena.grow_individual(330, 60, 330, 190).has_point(at):
						DeadFx.PoolArm.grow(get_parent(), at, 0.95)
		return false
	_show("cry_out", act_time - into - stay)
	return act_time > into + stay + _long("cry_out")


## Second half: he drags himself along a road, right over you.
func _move_haul(player: Player, _delta: float) -> bool:
	if _step == 0:
		_loop("walk", act_time * 0.4)
		if act_time < 0.62 and player:
			_turn(player)
			_to = (player.global_position - global_position).normalized()
		if _now("ready", 0.1):
			Audio.play("roar", 0.1)
		if act_time > 1.05:
			_step = 1
			act_time = 0.0
			_fired.clear()
			Audio.play("charge", 0.0)
		return false
	_loop("walk", act_time * 2.4)
	velocity = _to * 470.0
	if int(act_time * 60.0) % 5 == 0:
		dust(4, 90.0)
	if player:
		player.shake(1.0)
		if not _fired.has("hit"):
			var d := DeadFx.flat(player.global_position - global_position)
			if d.length() < 78.0:
				_fired["hit"] = true
				player.take_hit(22.0, _to.orthogonal() * (signf(_to.cross(d)) if d.cross(_to) != 0.0 else 1.0) * 260.0)
	return act_time > 0.95 or not arena.grow(-4.0).has_point(position + _to * 10.0)


## His lantern falls. Now he sees nothing: hit him.
func _move_pant(_player: Player, _delta: float) -> bool:
	var into := _long("pant_in")
	var stay := 2.3 if lit else 2.9
	if act_time < into:
		_show("pant_in", act_time)
		if _now("clank", _mark("pant_in", "clank")):
			Audio.play("hit_heavy", 0.0)
			Burst.spawn(get_parent(), position + lamp(), DeadFx.BRIGHT, 24, 110.0, true)
		return false
	if act_time < into + stay:
		_loop("pant", act_time - into)
		return false
	_show("pant_out", act_time - into - stay)
	return act_time > into + stay + _long("pant_out")


# --- signs ------------------------------------------------------------------------------

func _draw() -> void:
	if under:
		return
	if act != "dive":
		PixelShapes.shadow(self, Vector2(-_side_now * 14.0, -20), 112.0, 0.42)
	if state == State.DOWN or broken or not pose.is_empty():
		return
	var l := lamp()
	if act == "pant":
		draw_texture_rect(GLOW_TEX, Rect2(l - Vector2(60, 60), Vector2(120, 120)), false, Color(0.6, 0.35, 1.0, 0.4 + 0.15 * sin(_time * 7.0)))
	if act == "sweep" and act_time > 0.12 and act_time < _mark("sweep", "hit"):
		var sure := act_time > _mark("sweep", "lock")
		for i in 79:
			if not sure and i % 6 > 3:
				continue
			var a := deg_to_rad(-78.0 + i * 2.0)
			var p := Vector2(cos(a) * 212.0 * _side_now, sin(a) * 212.0 * PixelShapes.GROUND)
			draw_rect(Rect2((p / 2.0).round() * 2.0 - Vector2(3, 2), Vector2(8, 6)), Color(DeadFx.BRIGHT if sure else DeadFx.EDGE, 0.95 if sure else 0.75))
	elif act == "throw" and act_time > 0.62 and act_time < _mark("throw", "go"):
		_road(_from_hand() - position, _to, 776.0, 33.0, act_time > _mark("throw", "go") - 0.52)
	elif act == "haul" and _step == 0 and act_time > 0.1:
		_road(Vector2.ZERO, _to, 500.0, 62.0, act_time > 0.62)


func _road(from: Vector2, way: Vector2, far: float, half: float, sure: bool) -> void:
	var side := way.orthogonal() * half
	for q: Vector2 in [side, -side]:
		StarFx.line(self, from + way * 40.0 + q, from + way * far + q, 4.0, Color(DeadFx.BRIGHT if sure else DeadFx.EDGE, 0.95 if sure else 0.7), 0 if sure else 3)


const GLOW_TEX := preload("res://assets/effects/fx_glow.png")
