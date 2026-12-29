class_name Vorath
extends AshFoe
## Vorath. The first star is in him, and he is the one somebody once asked for a little of his power. The hardest fight of the game, on a floor that is not there (Cosmos).
## First half: three cuts whose lines stay in the air and burst, a hole that pulls, a step through one of three doors, a constellation, thrown light, a thrust, rings with a gap, stars that
## seek you, and everything that slides to one side. Half way his mask breaks open (signal broke, VorathFight).
## Second half: all of that faster, and four quick cuts, two others of him, planets, he falls out of the sky, and the black sun. At the very end he gathers everything once more ("last").
## THE PLAYER CANNOT JUMP OR ROLL, ONLY RUN (205 a second). Every attack shows itself first, does not turn any more at the end, and leaves a way out: tests/hollow.gd PART=6 measures it.
## Pictures and moments: Tools/pixel_kit/build_vorath.py.

signal broke

const TIRED := 1.45
const REACH := 176.0
const SKY_SHEET := "res://assets/characters/enemies/vorath/vorath_sky.png"
const COOL := {"cuts": 4.0, "hole": 9.0, "doors": 6.0, "chart": 7.0, "fling": 5.0, "thrust": 5.0, "plant": 8.0, "seek": 8.0, "pull": 12.0, "fast": 5.0, "mirror": 9.0, "planets": 17.0, "sky": 10.0, "sun": 19.0}

var centre := Vector2.ZERO
var cosmos: Node2D
var lit := false
var broken := false
var _second: SpriteFrames
var ending := false
var pose: Array = []
var _since := 0.0
var _count := 0
var _going := Vector2.ZERO
var _aim := Vector2.RIGHT
var _to := Vector2.ZERO
var _from := Vector2.ZERO
var _recent: Array[String] = []
var _step := 0
var _left := 0
var _gap := 0.0
var _word := 0
var _wide := 1.0             # how much of him there is while he steps through a star
var _doors: Array = []


func _ready() -> void:
	super()
	_asked = true
	aware = true
	_dir = Vector2.DOWN
	_second = _with_sheet(load(SKY_SHEET))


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


func speaker() -> String:
	return Game.npcs.vorath.name


func set_talking(_on: bool) -> void:
	pass


func prompt() -> String:
	return "Talk" if state == State.DOWN else ""


func interact(room: Node) -> void:
	var lines: Array = Game.npcs.vorath.after
	room.talk(self, [lines[_word % lines.size()]])
	_word += 1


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
	visual.scale = Vector2(2.0 * _wide, 2.0)
	visual.visible = _wide > 0.02
	glow.visible = false
	if pose.is_empty():
		return
	_since += get_physics_process_delta_time()
	var anim := "%s_side" % pose[0]
	var n := visual.sprite_frames.get_frame_count(anim)
	var f := int(_since * float(pose[1]))
	visual.animation = anim
	visual.stop()
	visual.frame = mini(f, n - 1) if pose[2] else f % n


func show_pose(anim: String, fps: float, stay := false) -> void:
	pose = [anim, fps, stay]
	_since = 0.0


# --- being hit ------------------------------------------------------------------------

func is_tired() -> bool:
	return act == "pant"


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if broken or not pose.is_empty() or air > 40.0 or _wide < 0.5 or act == "last":
		return false
	if is_tired():
		amount = roundf(amount * TIRED)
	if not lit:
		amount = minf(amount, health - max_health * 0.5)
	elif not ending:
		amount = minf(amount, health - max_health * 0.10)
	var ok := super(maxf(amount, 0.0), knock * 0.06)
	if not ok or state == State.DOWN:
		return ok
	if not lit and health <= max_health * 0.5:
		_break()
	elif lit and not ending and health <= max_health * 0.10:
		ending = true
		_clear()
		start("last", 0.0)
	return ok


func hold_fast(_seconds: float) -> void:
	pass


func _clear() -> void:
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	_cancel_blasts()


func _break() -> void:
	broken = true
	passive = true
	_clear()
	_knock = Vector2.ZERO
	velocity = Vector2.ZERO
	air = 0.0
	_wide = 1.0
	act = ""
	state = State.IDLE
	Audio.play("incapacitated")
	show_pose("down", 18.0, true)
	broke.emit()


func rise() -> void:
	broken = false
	lit = true
	pose = []
	_count = 0
	_cool.clear()
	_cool["breath"] = 0.6
	_cool["sun"] = 9.0
	act = ""


func turn_to_sky() -> void:
	var now := visual.animation
	var at := visual.frame
	visual.sprite_frames = _second
	visual.animation = now
	visual.frame = at


func _incapacitate() -> void:
	air = 0.0
	_wide = 1.0
	_clear()
	super()
	Burst.spawn(get_parent(), position + Vector2(0, -90), Color("f4dcff"), 80, 240.0, true)


# --- the fight ------------------------------------------------------------------------

func _hard() -> bool:
	return lit


func _think(player: Player, dist: float, delta: float) -> void:
	if ending:
		start("pant", 0.0)
		return
	if _count >= (6 if lit else 5):
		_count = 0
		start("pant", 0.0)
		return
	if ready_for("breath"):
		var options: Array[String] = []
		if dist < 215.0:
			options.append_array(["cuts", "cuts"])
			if lit:
				options.append_array(["fast", "fast"])
		if dist > 130.0:
			options.append_array(["thrust", "fling"])
		if dist > 180.0:
			options.append("doors")
		options.append_array(["hole", "chart", "plant", "seek", "doors", "pull", "fling"])
		if lit:
			options.append_array(["mirror", "planets", "sky", "sun", "mirror", "sky"])
		options = options.filter(func(o: String) -> bool: return ready_for(o) and o not in _recent)
		if not options.is_empty():
			var pick: String = options.pick_random()
			_recent.append(pick)
			if _recent.size() > 3:
				_recent.pop_front()
			_count += 2 if pick in ["planets", "sun", "pull"] else 1
			_going = Vector2.ZERO
			start(pick, COOL[pick] * (0.75 if lit else 1.0))
			return
	var side := signf(position.x - player.position.x)
	var way := player.position + Vector2((side if side != 0.0 else 1.0) * 128.0, 0) - position
	var want := way.limit_length(1.0) if way.length() > 30.0 else Vector2.ZERO
	_going = _going.lerp(want * float(data.speed) * (1.25 if lit else 1.0), minf(1.0, delta * 4.0))
	velocity = _going
	if _going.length() > 14.0:
		_play("walk")
		visual.speed_scale = clampf(_going.length() / 78.0, 0.6, 1.4)
	else:
		visual.speed_scale = 1.0
		_play("idle")


func start(move: String, cooldown: float) -> void:
	super(move, cooldown)
	visual.speed_scale = 1.0
	_from = position
	_step = 0


func _finish() -> void:
	super()
	_wide = 1.0
	_cool["breath"] = 0.2 if lit else 0.42


func _take_aim(player: Player, delta: float, turn := 99.0) -> void:
	if player == null:
		return
	var to := player.global_position - global_position
	var want := Vector2(signf(to.x if to.x != 0.0 else 1.0) * maxf(absf(to.x), absf(to.y) * 0.7 + 4.0), to.y).normalized()
	_aim = Vector2.from_angle(rotate_toward(_aim.angle(), want.angle(), delta * turn)) if turn < 90.0 and _aim.dot(want) > -0.2 else want
	_dir = _aim
	_face(_aim)


## A wide blow in front of him: half a circle, not behind his back.
func _swing(player: Player, reach: float, damage: float, knock := 230.0) -> bool:
	Audio.play("swing", 0.05)
	if player == null:
		return false
	player.shake(2.5)
	var to := player.global_position - global_position
	if StarFx.flat(to).length() > reach or (to.length() > 20.0 and absf(rad_to_deg(_aim.angle_to(to))) > 82.0):
		return false
	if player.take_hit(damage, to.normalized() * knock):
		player.shake(5.0)
		Audio.play("hit_heavy", 0.1)
		return true
	return false


func _move_greet(_player: Player, _delta: float) -> bool:
	_show("greet", act_time)
	if _now("point", _mark("greet", "point")):
		Audio.play("charge", 0.0)
	return act_time > _long("greet")


## Three big cuts. Get out of his reach or behind him; then get off the line that the cut leaves in the air.
func _move_cuts(player: Player, delta: float) -> bool:
	var pace := 1.18 if lit else 1.0
	act_time += delta * (pace - 1.0)
	_show("cuts", act_time)
	for i in 3:
		var hit := _mark("cuts", "hit%d" % (i + 1))
		var lock := _mark("cuts", "lock%d" % (i + 1))
		var before := 0.0 if i == 0 else _mark("cuts", "hit%d" % i) + 0.12
		if act_time > before and act_time < lock:
			_take_aim(player, delta, 6.0 if i else 99.0)
			if i and player and player.global_position.distance_to(global_position) > 110.0:
				velocity = _aim * 120.0
		if act_time >= hit - 0.10 and act_time < hit + 0.05:
			velocity = _aim * 300.0
		if _now("ready%d" % i, before + 0.1):
			Audio.play("charge", 0.06)
		if _now("cut%d" % i, hit):
			_swing(player, REACH, 20.0 if i < 2 else 26.0)
			var way := _aim.rotated([0.62, -0.62, 0.0][i])
			var mid := position + _aim * 118.0
			var side := way.orthogonal() if i < 2 else _aim
			StarFx.Cut.leave(get_parent(), mid - side * 205.0, mid + side * 205.0, 0.92 if lit else 1.05)
			if i == 2:
				Audio.play("slam")
				dust(16, 140.0)
				if player:
					player.shake(6.0)
	return act_time > _long("cuts") - (0.3 if lit else 0.0)


## Second half: four quick ones while he walks at you. Do not walk backwards, run.
func _move_fast(player: Player, delta: float) -> bool:
	if act_time < 0.40:
		act_time -= delta * 0.35
		_take_aim(player, delta)
	elif act_time < _mark("fast", "hit4") - 0.2:
		_take_aim(player, delta, 2.2)
	_show("fast", act_time)
	if _now("ready", 0.1):
		Audio.play("charge", 0.05)
	for i in 4:
		var hit := _mark("fast", "hit%d" % (i + 1))
		if act_time >= hit - 0.14 and act_time < hit + 0.08 and (player == null or player.global_position.distance_to(global_position) > 70.0):
			velocity = _aim * 255.0
		if _now("c%d" % i, hit):
			_swing(player, REACH - 32.0, 16.0, 190.0)
	if _now("line", _mark("fast", "hit4")):
		var mid := position + _aim * 100.0
		StarFx.Cut.leave(get_parent(), mid - _aim.orthogonal() * 190.0, mid + _aim.orthogonal() * 190.0, 0.8)
	return act_time > _long("fast")


## Light flies off the sword, three times. Step to the side of it.
func _move_fling(player: Player, delta: float) -> bool:
	_show("fling", act_time)
	if act_time < _mark("fling", "f3"):
		_take_aim(player, delta, 7.0)
	if _now("ready", 0.2):
		Audio.play("gather", 0.05)
	for i in 3:
		if _now("t%d" % i, _mark("fling", "f%d" % (i + 1))) and player:
			var way := (player.global_position - global_position).normalized()
			if lit:
				for a: float in [-0.42, 0.42] if i % 2 else [0.0]:
					StarFx.Sickle.throw(get_parent(), position + way * 40.0, way.rotated(a * 0.8), 56.0 if i % 2 == 0 else 44.0, 330.0)
			else:
				StarFx.Sickle.throw(get_parent(), position + way * 40.0, way, 54.0, 285.0)
	return act_time > _long("fling")


## The sword straight forward, and he behind it, right through the whole place. A road shows where. In the second half twice.
func _move_thrust(player: Player, delta: float) -> bool:
	var go := _mark("thrust", "go")
	if _step == 0:
		if act_time < 0.62:
			act_time -= delta * (0.15 if lit else 0.30)
		if act_time < _mark("thrust", "lock"):
			var to := (player.global_position - global_position).normalized() if player else _aim
			_aim = to
			_dir = to
			_face(to)
		_show("thrust", act_time)
		if _now("ready", 0.12):
			Audio.play("charge", 0.04)
		if act_time < go:
			return false
		_step = 1
		_to = position + _aim * 540.0
		Audio.play("swing", 0.0)
		_fired.erase("hit")
	if _step == 1:
		_loop("lunge", act_time)
		velocity = _aim * 800.0
		if int(act_time * 60.0) % 6 == 0:
			_shade()
		if player and not _fired.has("hit"):
			var d := player.global_position - global_position
			if absf(d.cross(_aim)) < 29.0 and d.dot(_aim) > -30.0 and d.dot(_aim) < 178.0:
				_fired["hit"] = true
				player.take_hit(24.0, _aim.orthogonal() * -signf(d.cross(_aim)) * 240.0)
		if position.distance_to(_from) > 520.0 or act_time > go + 0.85 or not _inside(position + _aim * 26.0):
			_step = 2
			act_time = 0.0
			dust(10, 120.0)
		return false
	_show("thrust_end", act_time)
	if act_time > (0.40 if lit and _left == 0 else _long("thrust_end")):
		if lit and _left == 0:
			_left = 1
			start("thrust", 4.0)
			return false
		_left = 0
		return true
	return false


func _inside(at: Vector2) -> bool:
	return cosmos == null or cosmos.is_inside(at, 0.93)


func _shade() -> void:
	var s := AfterImage.new()
	s.texture = visual.sprite_frames.get_frame_texture(visual.animation, visual.frame)
	s.centered = false
	s.offset = visual.offset
	s.scale = visual.scale
	s.flip_h = visual.flip_h
	s.position = position
	s.modulate = Color(0.6, 0.4, 1.2, 0.4)
	get_parent().add_child(s)


## The sword goes into the floor that is not there, and rings roll out. Every ring has one gap, between two bright stars.
func _move_plant(player: Player, delta: float) -> bool:
	if act_time < 0.6:
		_take_aim(player, delta)
	_show("plant", act_time if act_time < 1.8 else maxf(1.8, act_time - (1.7 if lit else 1.2)))
	if _now("ready", 0.3):
		Audio.play("charge", 0.05)
	if _now("hit", _mark("plant", "hit")):
		Audio.play("slam")
		dust(18, 150.0)
		if player:
			player.shake(7.0)
	var n := 4 if lit else 3
	var beat := 0.78 if lit else 0.9
	for i in n:
		if _now("ring%d" % i, _mark("plant", "hit") + i * beat):
			_ring(player, i, 170.0 if lit else 156.0)
	return act_time > _long("plant") + (1.7 if lit else 1.2)


## The gap of the next ring is never further from the last one than you can run.
func _ring(player: Player, i: int, speed: float) -> void:
	if i == 0:
		_gap = (StarFx.flat(player.global_position - global_position).angle() if player else 0.0) + (0.55 if randf() < 0.5 else -0.55)
	else:
		_gap += randf_range(0.55, 0.8) * (1.0 if randf() < 0.5 else -1.0)
	StarFx.Halo.send(get_parent(), position, _gap, speed)


## He throws a hole in the night. It pulls all the time. In the second half stars fall while it does.
func _move_hole(player: Player, delta: float) -> bool:
	var into := _long("to_reach")
	if act_time < into:
		_take_aim(player, delta)
		_show("to_reach", act_time)
		if _now("ready", 0.2):
			Audio.play("gather", 0.0)
		return false
	if _now("open", into) and player:
		var at := player.position + (centre - player.position).limit_length(96.0)
		if at.distance_to(player.position) < 60.0:
			at = player.position + _aim * 84.0
		StarHole.open(get_parent(), at, 3.9, 380.0, 1.0 if lit else 0.85)
	if act_time < into + 3.5:
		_loop("reach", act_time - into)
		if player:
			for i in (7 if lit else 4):
				if _now("s%d" % i, into + 0.9 + i * (0.36 if lit else 0.6)):
					StarFx.Fall.drop(get_parent(), player.position + player.velocity * (0.5 if i % 2 else 0.0), 0.95, 34.0, 17.0)
		return false
	_show("from_reach", act_time - into - 3.5)
	return act_time > into + 3.5 + _long("from_reach")


## He steps into a star and is gone. Three doors open around you; the one that flickers is the one.
func _move_doors(player: Player, _delta: float) -> bool:
	match _step:
		0:
			_show("vanish", act_time)
			_wide = clampf(1.0 - (act_time - 0.34) / 0.16, 0.0, 1.0)
			if _now("gone", 0.34):
				Audio.play("souls", 0.0)
				Burst.spawn(get_parent(), position + Vector2(0, -90), Color("d48cff"), 40, 160.0, true)
			if act_time > 0.75 and player:
				_step = 1
				act_time = 0.0
				_doors.clear()
				var turn := randf() * TAU
				for i in 3:
					var a := turn + i * TAU / 3.0
					var at := player.position + Vector2(cos(a) * 176.0, sin(a) * 118.0)
					if cosmos:
						at = cosmos.pull_in(at, 0.90)
					_doors.append(at)
				_left = randi() % 3
				position = _doors[_left]
				Audio.play("shrine", 0.1)
		1:
			_wide = 0.0
			if player:
				_take_aim(player, 1.0)
			if act_time > (0.75 if lit else 0.95):
				_step = 2
				act_time = 0.0
				_to = player.position if player else position
				Audio.play("swing", 0.0)
				_track(GroundBlast.spawn(get_parent(), _to, 66.0, 25.0, _mark("smite", "hit") + 0.02, "shade"))
		2:
			_wide = minf(1.0, act_time / 0.12)
			_show("smite", act_time)
			var hit := _mark("smite", "hit")
			if act_time > hit - 0.26 and act_time < hit:
				var want := _to - _aim * 118.0
				velocity = (want - position) / maxf(0.03, hit - act_time)
				velocity = velocity.limit_length(700.0)
			if _now("boom", hit):
				dust(16, 150.0)
				StarFx.Cut.leave(get_parent(), _to - _aim * 170.0, _to + _aim * 230.0, 0.75)
			if act_time > _long("smite"):
				if lit and _word % 2 == 0 and not _fired.has("twice"):      # sometimes he does it again at once
					_word += 1
					start("doors", 6.0)
					_fired["twice"] = true
					return false
				_word += 1
				return true
	return false


## Stars on the floor, and lines between them. Stand where nothing is drawn. In the second half three of them one after the other.
func _move_chart(player: Player, _delta: float) -> bool:
	return _in_sky(player, 2.0 if not lit else 3.6, func(t: float) -> void:
		for i in (3 if lit else 1) + (1 if not lit else 0):
			if _now("chart%d" % i, 0.05 + i * (1.15 if lit else 1.5)) and player:
				StarFx.Chart.draw_one(get_parent(), arena.grow(-14.0), player.position, 11 if lit else 9, 1.25 if lit else 1.45)
		if t < 0.0:
			pass)


## Arms up, hold it, arms down. what(t) runs while he stands like that.
func _in_sky(player: Player, stay: float, what: Callable) -> bool:
	var into := _long("to_sky")
	if act_time < into:
		_show("to_sky", act_time)
		if player and act_time < 0.3:
			_take_aim(player, 1.0)
		if _now("ready", 0.2):
			Audio.play("charge", 0.03)
		return false
	if act_time < into + stay:
		_loop("sky", act_time - into)
		act_time -= into
		what.call(act_time)
		act_time += into
		return false
	_show("from_sky", act_time - into - stay)
	return act_time > into + stay + _long("from_sky")


func _move_seek(player: Player, _delta: float) -> bool:
	return _in_sky(player, 1.6, func(_t: float) -> void:
		if _now("call", 0.05):
			StarFx.Seekers.call_up(get_parent(), self, 9 if lit else 6, 0.34 if lit else 0.48))


## He opens his hand and everything slides to one side. Run against it, and watch the lines: stars come along them.
func _move_pull(player: Player, delta: float) -> bool:
	var into := _long("to_reach")
	if act_time < into:
		_take_aim(player, delta)
		_show("to_reach", act_time)
		return false
	if _now("open", into):
		StarFx.Drift.blow(get_parent(), arena, Vector2.RIGHT if player and player.position.x < centre.x else Vector2.LEFT, 10 if lit else 8)
	if act_time < into + 4.3:
		_loop("reach", act_time - into)
		return false
	_show("from_reach", act_time - into - 4.3)
	return act_time > into + 4.3 + _long("from_reach")


# --- second half ------------------------------------------------------------------------

## Two others of him stand up around you, and all three thrust, one after the other.
func _move_mirror(player: Player, _delta: float) -> bool:
	return _in_sky(player, 3.0, func(_t: float) -> void:
		for i in 5:
			if _now("m%d" % i, 0.05 + i * 0.46) and player:
				var a := randf() * TAU
				var from := player.position + Vector2(cos(a) * 270.0, sin(a) * 170.0)
				if cosmos:
					from = cosmos.pull_in(from, 0.98)
				StarFx.Double.stand(get_parent(), self, from, player.position - from, 1.05)
				Audio.play("souls", 0.2))


func _move_planets(player: Player, _delta: float) -> bool:
	if _now("turn", 0.0) and player:
		StarFx.Planets.turn(get_parent(), self)
	return _in_sky(player, 7.4, func(_t: float) -> void:
		for i in 5:
			if _now("star%d" % i, 2.0 + i * 1.0) and player:
				StarFx.Fall.drop(get_parent(), player.position, 1.0, 32.0, 16.0))


## Up into the dark. His shadow follows you, stands still, and he comes down on it. Three times.
func _move_sky(player: Player, _delta: float) -> bool:
	match _step:
		0:
			_show("crouch", act_time)
			if _now("up", _mark("crouch", "up")):
				Audio.play("swing", 0.0)
				dust(18, 150.0)
			if act_time > _mark("crouch", "up"):
				air = (act_time - _mark("crouch", "up")) * 2600.0
			if act_time > _long("crouch") + 0.12:
				_step = 1
				_left = 0
				act_time = 0.0
				_fired.clear()
		1:
			air = 600.0
			_loop("fall", act_time)
			if player and act_time < 0.70:
				position = position.lerp(player.position + player.velocity * 0.10, 0.20)
				if cosmos:
					position = cosmos.pull_in(position, 0.92)
			if _now("lock", 0.70):
				_track(GroundBlast.spawn(get_parent(), position, 84.0, 29.0, 0.60, "shade"))
			if act_time > 1.12:
				air = maxf(0.0, 600.0 * (1.0 - (act_time - 1.12) / 0.18))
			if act_time > 1.30:
				air = 0.0
				_step = 2
				act_time = 0.0
				_left += 1
				Audio.play("slam")
				dust(20, 170.0)
				if player:
					player.shake(8.0)
					StarFx.Halo.send(get_parent(), position, StarFx.flat(player.global_position - global_position).angle() + (0.58 if _left % 2 else -0.58), 158.0)
		2:
			_show("land", act_time)
			if act_time > (0.42 if _left < 3 else _long("land")):
				if _left >= 3:
					return true
				_step = 1
				act_time = 0.0
				_fired.clear()
				air = 600.0
	return false


## All the light goes into one black sun over the middle, and comes out at once. Three stones float around it. Stand behind one, in its shadow.
func _move_sun(player: Player, delta: float) -> bool:
	if act_time < 0.6:
		position = position.lerp(centre + Vector2(0, -8), minf(1.0, delta * 7.0))
		_loop("walk", act_time)
		return false
	if _now("rise", 0.6):
		var stones: Array[Vector2] = []
		var a := randf() * TAU
		for i in 3:
			var b := a + i * TAU / 3.0 + randf_range(-0.2, 0.2)
			stones.append(Vector2(cos(b) * 190.0, sin(b) * 104.0))
		StarFx.Sun.rise(get_parent(), centre, stones)
		if cosmos:
			cosmos.dim(Color(0.42, 0.36, 0.56), 0.8)
	act_time -= 0.6
	var over := _in_sky(player, StarFx.Sun.WARN + StarFx.Sun.BURN - 0.4, func(_t: float) -> void: pass)
	act_time += 0.6
	if _now("light", 0.6 + StarFx.Sun.WARN + StarFx.Sun.BURN) and cosmos:
		cosmos.dim(Color.WHITE, 0.6)
	if over:
		act = ""
		start("pant", 0.0)
	return false


## His last star. The place gets small, and everything he has comes at you for a while. Nobody can hit him now; stay on your feet. After it he has nothing left.
func _move_last(player: Player, delta: float) -> bool:
	const LONG_ := 19.0
	if act_time < 0.7:
		position = position.lerp(centre, minf(1.0, delta * 7.0))
		_loop("walk", act_time)
		return false
	if _now("small", 0.7):
		Audio.play("roar")
		if cosmos:
			cosmos.shrink(0.66, 2.0)
			cosmos.dim(Color(0.74, 0.66, 0.9), 1.0)
	air = 26.0 * clampf((act_time - 0.7) / 0.8, 0.0, 1.0) * clampf((LONG_ - act_time) / 0.5, 0.0, 1.0)
	position = centre
	_loop("hover", act_time)
	if player == null:
		return false
	# one thing after the other, and a little of the next one already in it
	for i in 5:
		if _now("f%d" % i, 2.0 + i * 0.85):
			StarFx.Fall.drop(get_parent(), player.position + player.velocity * (0.45 if i % 2 else 0.0), 0.95, 34.0, 15.0)
	for i in 3:
		if _now("c%d" % i, 6.0 + i * 1.7):
			StarFx.Chart.draw_one(get_parent(), arena.grow_individual(-120, -70, -120, -70), player.position, 7, 1.4)
	if _now("seek", 10.6):
		StarFx.Seekers.call_up(get_parent(), self, 7, 0.40)
	for i in 4:
		if _now("r%d" % i, 13.4 + i * 1.0):
			_ring(player, i, 150.0)
		if _now("g%d" % i, 14.6 + i * 1.1):
			StarFx.Fall.drop(get_parent(), player.position, 1.05, 32.0, 15.0)
	if act_time < LONG_:
		return false
	air = 0.0
	_clear()
	if cosmos:
		cosmos.shrink(1.0, 2.5)
		cosmos.dim(Color.WHITE, 2.0)
	Audio.play("incapacitated")
	act = ""
	start("pant", 0.0)
	return false


## Out of breath: he leans on his sword. This is your moment. After his last star he does not get up from it any more.
func _move_pant(_player: Player, _delta: float) -> bool:
	_loop("pant", act_time)
	return act_time > (1.8 if lit else 2.2) and not ending


# --- signs ------------------------------------------------------------------------------

func _draw() -> void:
	if state != State.DOWN and air > 90.0:      # high up: only his shadow is still here
		var k := clampf(act_time / 0.7, 0.3, 1.0)
		PixelShapes.disc(self, Vector2.ZERO, 58.0 * k, Color(0.02, 0.0, 0.07, 0.55))
		PixelShapes.ring(self, Vector2.ZERO, 58.0 * k, Color(0.8, 0.6, 1.0, 0.8), 2.0)
		return
	if _wide > 0.5:
		super()
	if state == State.DOWN or broken:
		return
	if act == "thrust" and _step == 0 and act_time > 0.12:
		var sure := act_time > _mark("thrust", "lock")
		var side := _aim.orthogonal() * 27.0
		for q: Vector2 in [side, -side]:
			StarFx.line(self, _aim * 40.0 + q, _aim * 560.0 + q, 4.0, Color(StarFx.PALE if sure else StarFx.VIOLET, 0.9 if sure else 0.45), 0 if sure else 3)
	elif act == "doors" and _step == 1:
		for i in _doors.size():
			var at: Vector2 = _doors[i] - position
			var mine := i == _left
			var w := (15.0 + (5.0 * sin(_time * 38.0) if mine else 1.0 * sin(_time * 5.0 + i))) * clampf(act_time / 0.25, 0.0, 1.0)
			for y in range(-46, 47, 2):
				var half := roundf(w * sqrt(maxf(0.0, 1.0 - pow(y / 47.0, 2.0))))
				draw_rect(Rect2(at.x - half - 3.0, at.y - 60.0 + y, half * 2.0 + 6.0, 2.0), StarFx.PALE if mine and int(_time * 24.0) % 2 else StarFx.VIOLET)
				draw_rect(Rect2(at.x - half, at.y - 60.0 + y, half * 2.0, 2.0), Color("10062a"))
			PixelShapes.ring(self, at, 24.0, Color(StarFx.VIOLET, 0.7), 2.0)
