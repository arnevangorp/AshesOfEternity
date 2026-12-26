extends Ogre
## Dray. He drank the golden potion and broke Death so that it would work. He wants to stop you before you are the new one. Two lives.
## First life: a greatsword. Three-part night cut, he vanishes and comes back with a thrust, cold fire through the floor, a flying crescent, a fall from
## high up, a whirl. At zero he is on one knee (signal broke), then rise(): he turns into the sky he has looked at for a thousand years.
## Second life: all of that faster, and comet, hunger, falling sky, orbit, crown of swords.
## Every big move is told in advance and leaves him open afterwards.

signal broke
signal says(line: String)

const SKY := "dray_sky"

@export var two_lives := false
## The floor of his hall: middle and radii. Zero = no hall (test room).
var hall := Vector2.ZERO
var hall_size := Vector2.ZERO
var sky := false
var broken := false
var _last := ""
var _gone := false          # not here: cannot be hit
var _spot := Vector2.ZERO
var _again := 0
var _said := {}
var _quiet := 0.0
var _hover := 0.0
var _finale := false


func _ready() -> void:
	super()
	sky = enemy_id == SKY
	_asked = true
	aware = true
	if sky:
		_light_up()


func speaker() -> String:
	return "Dray"


func set_talking(_on: bool) -> void:
	pass


func prompt() -> String:
	return ""


func look_at_point(at: Vector2) -> void:
	_dir = (at - global_position).normalized()
	_face(_dir)


# --- two lives --------------------------------------------------------------

func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if broken or _gone or passive or air > 70.0:
		return false
	var ok := super(amount, knock * 0.4)
	if ok and state != State.DOWN:
		_talk_by_health()
	return ok


func _incapacitate() -> void:
	_gone = false
	visual.modulate.a = 1.0
	if not two_lives or sky:
		super()
		glow.modulate.a = 0.1
		return
	broken = true
	passive = true
	health = 1.0
	_cancel_blasts()
	_knock = Vector2.ZERO
	Audio.play("incapacitated")
	start("kneel", 0.0)
	broke.emit()


func _move_kneel(_player: Player, _delta: float) -> bool:
	air = move_toward(air, 0.0, 12.0)
	var f := int(act_time * 11.0)
	_hold("down", f if f < 11 else 11 + int((act_time - 1.0) * 6.0) % 15)
	return not broken


func rise() -> void:
	broken = false
	sky = true
	enemy_id = SKY
	data = Game.enemies[SKY]
	max_health = data.hp
	health = max_health
	visual.setup("res://assets/characters/enemies/dray_sky", "dray_sky")
	_light_up()
	_dir = Vector2.DOWN
	_face(_dir)
	Burst.spawn(get_parent(), position + Vector2(0, -80), Color("e6ccff"), 80, 320.0)
	Shockwave.spawn(get_parent(), position, 420.0, 0.0, 420.0)._hit = true
	Audio.play("dray_hole", 0.0)
	start("show", 0.0)


func show_himself() -> void:
	_dir = Vector2.DOWN
	_face(_dir)
	start("show", 0.0)


func _light_up() -> void:
	glow.visible = true
	glow.modulate = Color(GLOW.shade, 0.22)
	glow.position.y = -96.0
	glow.scale = Vector2.ONE * 4.0


## Without a word of harm: he only shows what he is now.
func _move_show(player: Player, _delta: float) -> bool:
	if at_frame("boom", 8, 12.0):
		Audio.play("slam")
		Shockwave.spawn(get_parent(), position, 300.0, 0.0, 360.0)._hit = true
		if player:
			player.shake(6.0)
	return play_move("crown" if sky else "wave", 12.0)


# --- what he says while he fights ---------------------------------------------

func _say(key: String) -> void:
	if _said.has(key) or _quiet > 0.0 or not two_lives:
		return
	_said[key] = true
	_quiet = 7.0
	says.emit(Game.npcs.dray.fight[key])


func _talk_by_health() -> void:
	var part := health / max_health
	var steps := [[0.86, "same"], [0.62, "last_one"], [0.36, "stand"], [0.14, "harder"]] if not sky else [[0.88, "scared"], [0.62, "feel"], [0.38, "full"], [0.16, "tired"]]
	if _quiet > 0.0:
		return
	for s: Array in steps:
		if part < float(s[0]) and not _said.has(s[1]):
			_say(s[1])
			return


# --- what he does ---------------------------------------------------------------

func _physics_process(delta: float) -> void:
	_quiet -= delta
	super(delta)
	if hall != Vector2.ZERO and state != State.DOWN:
		var d := (position - hall) / (hall_size * 0.93)
		if d.length() > 1.0:
			position = hall + d.normalized() * hall_size * 0.93
	_hover = move_toward(_hover, (9.0 + sin(_time * 2.6) * 3.0) if sky and state != State.DOWN and act in ["", "cast", "sky", "crown", "show"] else 0.0, 40.0 * delta)
	if sky and state != State.DOWN and not _gone and Engine.get_physics_frames() % 7 == 0:
		Burst.spawn(get_parent(), position + Vector2(randf_range(-36, 36), -randf_range(10, 130) - air), [Color("e6ccff"), Color("b583ff"), Color("ffffff")].pick_random(), 1, 18.0, true)


func _update_visual() -> void:
	super()
	visual.position.y = -roundf(air + _hover)


func _think(_player: Player, dist: float, _delta: float) -> void:
	if sky and not _finale and health < max_health * 0.34:
		_finale = true
		start("crown", 14.0)
		return
	var o: Array[String] = []
	if dist < 135.0 and ready_for("combo"):
		o.append("combo")
	if dist < 110.0 and ready_for("spin"):
		o.append("spin")
	if dist > 90.0 and ready_for("closer"):
		o.append("closer")
	if dist > 70.0 and dist < 420.0 and ready_for("plunge"):
		o.append("plunge")
	if dist > 80.0 and ready_for("wave"):
		o.append("wave")
	if dist > 110.0 and ready_for("leap"):
		o.append("leap")
	if sky:
		for m in ["cast", "sky", "rings", "crown"]:
			if ready_for(m):
				o.append(m)
		if dist > 120.0 and dist < 460.0 and ready_for("dash"):
			o.append("dash")
	if o.size() > 1:
		o.erase(_last)
	if not o.is_empty() and ready_for("pause"):
		_last = o.pick_random()
		start(_last, {"combo": 3.6, "spin": 13.0, "closer": 7.0, "plunge": 8.0, "wave": 6.0, "leap": 12.0, "cast": 17.0, "sky": 15.0, "rings": 17.0, "crown": 16.0, "dash": 8.0}[_last])
	elif dist > 92.0:
		walk_toward(_dir, 1.25 if sky else 1.0)
	else:
		walk_toward(_dir, 0.0)


## In his second life everything hits a little harder.
func bite() -> float:
	return 1.2 if sky else 1.0


func start(move: String, cooldown: float) -> void:
	_again = 0
	super(move, cooldown * (0.88 if sky else 1.0))


func _finish() -> void:
	super()
	_gone = false
	visual.modulate.a = 1.0
	collision_layer = 2
	_cool["pause"] = 0.74 if _finale else 0.95 if sky else 1.5      # his breath between two moves: your chance


func _rate() -> float:
	return 0.95 if sky else 0.8


func _here(at: Vector2) -> Vector2:
	if hall == Vector2.ZERO:
		return at.clamp(arena.position, arena.end)
	var d := (at - hall) / (hall_size * 0.88)
	return hall + (d.normalized() if d.length() > 1.0 else d) * hall_size * 0.88


## A second time from the start of the same move.
func _once_more() -> bool:
	_again += 1
	act_time = 0.0
	_fired.clear()
	return false


func _cut(player: Player, damage: float, reach := 118.0, arc := 140.0) -> void:
	if strike(player, reach, arc, damage * bite(), 120.0):
		player.shake(3.0)
	Audio.play("dray_wave", 0.08)


func _move_combo(player: Player, _delta: float) -> bool:
	var fps := 15.0 * _rate()
	var f := act_time * fps
	if f < 5.0 or (f > 9.5 and f < 11.0) or (f > 15.0 and f < 18.0):
		track(player)
	if (f > 6.0 and f < 8.5) or (f > 12.2 and f < 14.2):
		velocity = _dir * 170.0
	elif f > 21.0 and f < 23.0:
		velocity = _dir * 210.0
	if at_frame("one", 7, fps):
		_cut(player, 8.0)
	if at_frame("two", 13, fps):
		_cut(player, 8.0)
	if at_frame("warn", 18, fps):
		_track(GroundBlast.spawn(get_parent(), _here(position + _dir * 78.0), 52.0, 12.0, 5.0 / fps, "shade"))
	if at_frame("three", 23, fps):
		dust(16, 120.0)
		if sky:
			NightWave.cast(get_parent(), position + _dir * 40.0, _dir, 220.0, 7.0 * bite())
	return play_move("combo", fps)


## He falls apart into stars, a mark shows where he will be, and out of it comes the point of his sword.
func _move_closer(player: Player, _delta: float) -> bool:
	const OUT := 0.62
	const MARK := 0.7
	var times := 1 if not _finale else 2
	if act_time < OUT:
		if at_frame("off", 1, 1000.0):
			Audio.play("dray_vanish")
		_hold("vanish", mini(9, int(act_time * 16.0)))
		if act_time > 0.42:
			_gone = true
			collision_layer = 0
		return false
	if act_time < OUT + MARK:
		visual.modulate.a = 0.0
		if at_frame("place", 0, 1.0) and player:
			var side := 1.0 if randf() < 0.5 else -1.0
			var way := Vector2(side, 0) if randf() < 0.7 else Vector2(0, side)
			_spot = _here(player.global_position + way * (150.0 if way.x != 0.0 else 120.0))
			if _spot.distance_to(player.global_position) < 70.0:
				_spot = _here(player.global_position - way * 150.0)
			position = _spot
			Shockwave.spawn(get_parent(), _spot, 46.0, 0.0, 100.0)._hit = true
			_track(GroundBlast.spawn(get_parent(), _spot, 26.0, 0.0, MARK, "shade"))
		track(player)
		return false
	visual.modulate.a = 1.0
	_gone = false
	collision_layer = 2
	var fps := 15.0 * _rate()
	var f := (act_time - OUT - MARK) * fps
	if at_frame("back", 0, 1.0):
		Audio.play("dray_appear")
		Burst.spawn(get_parent(), position + Vector2(0, -60), Color("b583ff"), 24, 150.0)
	if f < 4.0:
		track(player)
	elif f > 6.0 and f < 9.5:
		velocity = _dir * 520.0
		if at_frame("sound", 0, 1.0):
			Audio.play("dray_wave")
		if player and not _fired.has("thrust"):
			var to := player.global_position - global_position
			var along := to.dot(_dir)
			if along > -10.0 and along < 190.0 and (to - _dir * along).length() < 17.0 and player.take_hit(11.0 * bite(), _dir * 220.0):
				_fired["thrust"] = true
	_hold("thrust", mini(17, int(f)))
	if f >= 14.0 and _again < times - 1:
		return _once_more()
	return f >= 27.0


func _move_plunge(player: Player, _delta: float) -> bool:
	var fps := 14.0 * _rate()
	if act_time * fps < 8.0:
		track(player)
	if at_frame("charge", 2, fps):
		Audio.play("charge")
	if at_frame("in", 10, fps):
		Audio.play("slam")
		dust(20, 140.0)
		if player:
			player.shake(5.0)
		var n := 3
		for i in n:
			GraveLine.cast(get_parent(), position, _dir.rotated(deg_to_rad(25.0) * (i - (n - 1) / 2.0)), 15, 8.0 * bite())
		if sky and health < max_health * 0.6:      # and then one more star of lines between them
			for i in 6:
				GraveLine.cast(get_parent(), position, _dir.rotated(TAU * (i + 0.5) / 6.0), 11, 7.0 * bite(), 0.95)
	return play_move("plunge", fps) and act_time > 2.7


func _move_wave(player: Player, _delta: float) -> bool:
	var fps := 15.0 * _rate()
	var f := act_time * fps
	if f < 6.5:
		track(player)
	if f > 7.0 and f < 11.0:
		velocity = -_dir * 190.0
	if at_frame("fly", 7, fps):
		Audio.play("dray_wave")
		var n := 3 if sky else 1
		for i in n:
			NightWave.cast(get_parent(), position + _dir * 46.0, _dir.rotated(deg_to_rad(24.0) * (i - (n - 1) / 2.0)), 205.0 + 40.0 * _rate(), 8.0 * bite(), 1.0 if n == 1 else 0.8)
	if play_move("wave", fps):
		return _again >= (1 if _finale else 0) or _once_more()
	return false


## Up until you cannot see him, his shadow follows you, and then he comes down with the point first.
func _move_leap(player: Player, _delta: float) -> bool:
	const UP := 0.86
	const HANG := 1.0
	const DOWN_TIME := 0.2
	if act_time < UP:
		var f := act_time * 14.0
		_hold("rise", mini(11, int(f)))
		if f > 5.0:
			air = pow((f - 5.0) / 7.0, 1.4) * 330.0
			visual.modulate.a = clampf(2.0 - air / 170.0, 0.0, 1.0)
			if at_frame("off", 0, 1.0):
				Audio.play("dray_vanish")
				dust(16, 130.0)
				collision_layer = 0
		return false
	if act_time < UP + HANG:
		visual.modulate.a = 0.0
		air = 330.0
		if act_time < UP + HANG - 0.32 and player:
			position = position.lerp(_here(player.global_position), 0.075)
		if at_frame("mark", 0, 1.0):
			pass
		if act_time > UP + HANG - 0.5 and at_frame("ring", 0, 1.0):
			_track(GroundBlast.spawn(get_parent(), position, 62.0, 14.0, 0.5 + DOWN_TIME, "shade"))
			Audio.play("dray_star")
		if at_frame("follow", 0, 1.0):
			pass
		return false
	var t := act_time - UP - HANG
	if t < DOWN_TIME:
		visual.modulate.a = 1.0
		air = 330.0 * (1.0 - t / DOWN_TIME)
		_hold("dive", int(t * 20.0) % 4)
		return false
	air = 0.0
	collision_layer = 2
	if at_frame("land", 0, 1.0):
		dust(26, 190.0)
		if player:
			player.shake(7.0)
		Shockwave.spawn(get_parent(), position, 190.0, 7.0, 130.0)
		if sky:
			for i in 6:
				GraveLine.cast(get_parent(), position, Vector2.from_angle(TAU * i / 6.0), 8, 7.0 * bite(), 0.4)
	var after := t - DOWN_TIME
	_hold("land", mini(6, int(after * 14.0)) if after < 1.9 else mini(11, 7 + int((after - 1.9) * 14.0)))
	return after > 2.25


func _move_spin(player: Player, _delta: float) -> bool:
	const LEN := 2.2
	facing = "down"
	visual.flip_h = false
	if act_time < 0.8:      # he pulls the sword around: get away
		_hold("dash", 4 + int(act_time * 10.0) % 2)
		if at_frame("warn", 0, 1.0):
			Audio.play("charge")
			_track(GroundBlast.spawn(get_parent(), position, 118.0, 0.0, 0.8, "shade"))
		return false
	if act_time < LEN:
		var to := (player.global_position - global_position) if player else Vector2.ZERO
		velocity = to.normalized() * (88.0 if not sky else 100.0)
		_hold("spin", int((act_time - 0.8) * 20.0) % 12)
		if int(act_time / 0.27) != int((act_time - get_physics_process_delta_time()) / 0.27):
			Audio.play("dray_wave", 0.15)
			if player and Vector2(to.x, to.y / 0.7).length() < 118.0:
				player.take_hit(7.0 * bite(), to.normalized() * 190.0)
			if sky and int(act_time / 0.27) % 3 == 0:
				NightWave.cast(get_parent(), position, Vector2.from_angle(act_time * 5.0), 180.0, 7.0 * bite(), 0.7)
		return false
	_hold("down", mini(5, int((act_time - LEN) * 9.0)))
	return act_time > LEN + 1.9


# --- only the sky ------------------------------------------------------------

func _move_dash(player: Player, _delta: float) -> bool:
	const FPS := 13.0
	var f := act_time * FPS
	if f < 3.5:
		track(player)
		_spot = _dir
	elif f > 5.5 and f < 9.0:
		velocity = _dir * 640.0
		if at_frame("go", 0, 1.0):
			Audio.play("dray_vanish", 0.1)
		if Engine.get_physics_frames() % 2 == 0:
			AfterImage.leave(self)
	if at_frame("cut", 8, FPS):
		_cut(player, 9.0, 112.0, 180.0)
	if f >= 12.5 and _again < 1:
		return _once_more()
	return play_move("dash", FPS) and f > 27.0


func _move_cast(player: Player, _delta: float) -> bool:
	if act_time * 12.0 < 7.0:
		track(player)
	if at_frame("open", 9, 12.0) and player:
		_say("hunger")
		Hunger.open(get_parent(), _here(position + (player.global_position - position) * 0.55 + _dir.orthogonal() * randf_range(-60.0, 60.0)))
	return play_move("cast", 12.0)


func _move_sky(player: Player, _delta: float) -> bool:
	const FPS := 12.0
	if at_frame("call", 7, FPS):
		Audio.play("dray_star")
	for i in 13:
		if at_frame("star%d" % i, 7 + int(i * 1.1), FPS) and player:
			var at := player.global_position + player.velocity * 0.45 if i % 3 == 0 else player.global_position + Vector2.from_angle(randf() * TAU) * randf_range(70.0, 230.0) * Vector2(1, 0.7)
			FallingStar.drop(get_parent(), _here(at), 1.2, 8.0 * bite(), 30.0)
	return play_move("sky", FPS)


func _move_rings(player: Player, _delta: float) -> bool:
	const FPS := 12.0
	if at_frame("center", 0, 1.0) and hall != Vector2.ZERO:
		pass
	for i in (3 if _finale else 2):
		if at_frame("ring%d" % i, 7 + i * 16, FPS) and player:
			var d := player.global_position - global_position
			var at := Vector2(d.x, d.y / PixelShapes.GROUND).angle()
			OrbitRing.send(get_parent(), position, 118.0, at + randf_range(0.35, 0.9) * (1.0 if randf() < 0.5 else -1.0), randf_range(-0.12, 0.12), 7.0 * bite())
			player.shake(2.0)
	var f := int(act_time * FPS)
	_hold("rings", (7 + (f - 7) % 24 if f > 7 else f) if f < 40 else 30 if f < 56 else mini(34, 30 + f - 56))      # leans on his sword for a while: your moment
	return f > 61


func _move_crown(_player: Player, _delta: float) -> bool:
	const FPS := 12.0
	const N := 7
	if at_frame("hang", 7, FPS):
		Audio.play("dray_ring")
		for i in N:
			CrownSword.hang(get_parent(), self, float(i) / (N - 1), 1.1 + 0.32 * i)
	return play_move("crown", FPS)
