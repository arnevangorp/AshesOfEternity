extends Ogre
## King Gorath, the biggest of them all, in two lives.
## First life, in armour: three-hit combo, leap, ground fissure, roar that brings down rocks. Slow, and every blow is told in advance.
## At zero he goes down on one knee, but the potion of infinite life does not let him go (signal broke, then rise()).
## Second life, burning: combo with fire behind it, pillars of light, a sweep of flames, three leaps in a row, and near the end his heart beats so hard
## that it can be felt through the floor. After the three leaps and after the heart he is out of breath: that is your moment.

signal broke

const BURNING := "gorath_burning"
const SEAT := 40.0

## Two lives in the story, one in the test room (both forms can be chosen there).
@export var two_lives := false
## Set by the level: he sits until the film is over.
@export var on_throne := false
var burning := false
var seated := false
var broken := false        # on his knee, between the two lives
var enraged := false
var _hot := 0.0
var _leap_from := Vector2.ZERO
var _leap_to := Vector2.ZERO
var _leaps := 0
var _last := ""
var _music_low := false


func _ready() -> void:
	super()
	burning = enemy_id == BURNING
	enraged = burning
	_asked = true      # nobody sneaks up on a king
	aware = true
	if on_throne and passive:
		seated = true
		air = SEAT
	if burning:
		_glow_up()


func speaker() -> String:
	return "Gorath"


func set_talking(_on: bool) -> void:
	pass


func prompt() -> String:
	return "Talk" if state == State.DOWN else ""


func interact(room: Node) -> void:
	var lines: Array = Game.npcs.king["king" if Game.is_done("palace") else "after"]
	room.talk(self, [lines[_said % lines.size()]])
	_said += 1


var _said := 0


func look_at_point(at: Vector2) -> void:
	if not seated:
		_dir = (at - global_position).normalized()
		_face(_dir)


func stand_up() -> void:
	seated = false
	air = 0.0
	_dir = Vector2.DOWN
	_face(_dir)


func show_roar() -> void:
	stand_up()
	start("roar_only", 0.0)


func lay_down() -> void:
	if two_lives:
		_change_body()
	super()
	seated = false
	air = 0.0
	_let_cool()


func _play(action: String) -> void:
	super("sit" if seated and action == "idle" else action)


# --- the two lives ----------------------------------------------------------

func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	return false if broken or seated else super(amount, knock)


func _incapacitate() -> void:
	if not two_lives or burning:
		super()
		_let_cool()
		return
	broken = true
	passive = true
	health = 1.0
	_cancel_blasts()
	_knock = Vector2.ZERO
	collision_layer = 2
	Audio.play("incapacitated")
	start("kneel", 0.0)
	broke.emit()


func _move_kneel(_player: Player, _delta: float) -> bool:
	air = 0.0
	var fall := int(visual.meta.get("fall", 6))
	_hold("down", mini(int(act_time * 9.0), fall))
	return not broken


## He gets up again, and what stands there now is not a king any more.
func rise() -> void:
	broken = false
	_change_body()
	max_health = data.hp
	health = max_health
	_glow_up()
	Burst.spawn(get_parent(), position + Vector2(0, -70), Color("ffce58"), 60, 240.0)
	Shockwave.spawn(get_parent(), position, 260.0, 0.0, 300.0)._hit = true
	start("roar_only", 0.0)


func _change_body() -> void:
	burning = true
	enraged = true
	enemy_id = BURNING
	data = Game.enemies[BURNING]
	radius = data.radius
	visual.setup("res://assets/characters/enemies/%s" % data.body, data.body)


func _glow_up() -> void:
	glow.visible = true
	glow.modulate = Color(GLOW.fire, 0.3)
	glow.position.y = -visual.body_size().y * 0.62
	glow.scale = Vector2.ONE * 4.0


func _let_cool() -> void:
	glow.modulate.a = 0.1


func _physics_process(delta: float) -> void:
	super(delta)
	if burning and state != State.DOWN:
		_hot -= delta
		if _hot <= 0.0:
			_hot = 0.12
			Burst.spawn(get_parent(), position + Vector2(randf_range(-34, 34), -randf_range(40, 130) - air), [Color("ffce58"), Color("ff8a2c")].pick_random(), 2, 24.0, true)


# --- what he does -----------------------------------------------------------

func _think(_player: Player, dist: float, _delta: float) -> void:
	if not enraged and health < max_health * 0.5:
		enraged = true
		start("roar", 7.0)
		return
	if burning and health < max_health * 0.4 and ready_for("heart"):
		start("heart", 15.0)
		return
	var options: Array[String] = []
	if dist < radius + 54.0 and ready_for("combo"):
		options.append("combo")
	if dist > 130.0 and dist < 460.0 and ready_for("leap"):
		options.append("leap")
	if not burning:
		if dist > 50.0 and dist < 320.0 and ready_for("fissure"):
			options.append("fissure")
		if dist > 80.0 and ready_for("roar"):
			options.append("roar")
	else:
		if ready_for("burst"):
			options.append("burst")
		if dist > 70.0 and dist < 360.0 and ready_for("flames"):
			options.append("flames")
	if options.size() > 1:
		options.erase(_last)
	if not options.is_empty() and ready_for("pause"):
		_last = options.pick_random()
		_cool["pause"] = 0.0
		start(_last, {"combo": 2.6, "leap": 6.5 if burning else 5.0, "fissure": 4.0, "roar": 11.0, "burst": 6.0, "flames": 4.0}[_last])
	elif dist > radius + 28.0:
		walk_toward(_dir, 1.15 if enraged and not burning else 1.0)
	else:
		walk_toward(_dir, 0.0)


func start(move: String, cooldown: float) -> void:
	_leaps = 0
	super(move, cooldown)


func _finish() -> void:
	super()
	_cool["pause"] = 0.55 if burning else 0.45 if enraged else 0.8


func _move_combo(player: Player, _delta: float) -> bool:
	const FPS := 13.0
	var f := act_time * FPS
	if f < 5.0 or (f > 7.5 and f < 8.5) or (f > 10.5 and f < 13.0):
		track(player)
	if (f > 5.0 and f < 6.5) or (f > 8.2 and f < 9.6):
		velocity = _dir * 140.0
	if at_frame("one", 6, FPS):
		strike(player, radius + 54.0, 130.0, 14.0, 90.0)
	if at_frame("two", 9, FPS):
		strike(player, radius + 54.0, 130.0, 14.0, 90.0)
	if at_frame("warn", 11, FPS):
		_track(GroundBlast.spawn(get_parent(), position + _dir * 54.0, 62.0, 22.0, 5.0 / FPS, "fire" if burning else "stone"))
	if burning and at_frame("trail", 16, FPS):      # the last blow runs on through the floor
		for i in 3:
			_track(GroundBlast.spawn(get_parent(), (position + _dir * (130.0 + 58.0 * i)).clamp(arena.position, arena.end), 28.0, 13.0, 0.25 + 0.16 * i, "fire", true))
	return play_move("combo", FPS)


## One leap in armour. Burning he leaps three times, each time to where you are, and then has to breathe.
func _move_leap(player: Player, _delta: float) -> bool:
	var crouch := 0.55 if _leaps == 0 else 0.3
	var fly := 0.85 if not burning else 0.72
	if act_time < crouch:
		track(player)
		_hold("leap", mini(4, int(act_time * (9.0 if _leaps == 0 else 16.0))))
		_leap_from = position
		_leap_to = (player.global_position if player else position).clamp(arena.position, arena.end)
		return false
	var k := (act_time - crouch) / fly
	if k < 1.0:
		if at_frame("off", 0, 1.0):
			dust(14, 90.0)
			Audio.play("charge")
			_track(GroundBlast.spawn(get_parent(), _leap_to, 66.0, 24.0 if not burning else 19.0, fly, "fire" if burning else "stone"))
		position = _leap_from.lerp(_leap_to, k)
		air = sin(k * PI) * 150.0
		collision_layer = 0 if air > 30.0 else 2
		_hold("leap", 5 + mini(2, int(k * 3.0)))
		return false
	air = 0.0
	collision_layer = 2
	if at_frame("wave", 0, 1.0):
		dust(20, 120.0)
		if not burning or _leaps == 2:
			Shockwave.spawn(get_parent(), position, 190.0, 10.0, 150.0)
	var after := act_time - crouch - fly
	if burning and _leaps < 2:
		_hold("land", mini(3, int(after * 12.0)))
		if after > 0.3:
			_leaps += 1
			act_time = 0.0
			_fired.clear()
		return false
	if burning:      # out of breath
		_hold("hurt", 1 + int(act_time * 3.0) % 2)
		_out_of_breath()
		return after > 2.0
	_hold("land", mini(7, int(after * 9.0)))
	return after > 0.95


func _out_of_breath() -> void:
	if at_frame("breath", 0, 1.0):
		Popup2D.spawn(get_parent(), position + Vector2(0, -150), "out of breath", Color("cbbbe0"))


func _move_fissure(player: Player, _delta: float) -> bool:
	const FPS := 13.0
	if act_time * FPS < 6.5:
		track(player)
	if at_frame("quake", 8, FPS):
		Audio.play("slam")
		if player:
			player.shake(5.0)
		var n := 5 if enraged else 3
		for i in n:
			StoneSpikes.cast(get_parent(), position + _dir * radius, _dir.rotated(deg_to_rad(22.0) * (i - (n - 1) / 2.0)), 10, 15.0)
	return play_move("fissure", FPS)


## The roar at the start of a life: only noise.
func _move_roar_only(player: Player, _delta: float) -> bool:
	const FPS := 9.0
	if at_frame("roar", 5, FPS):
		Audio.play("roar")
	if act_time * FPS > 5.0 and act_time * FPS < 13.0 and player:
		player.shake(2.0)
	return play_move("roar", FPS)


func _move_roar(player: Player, _delta: float) -> bool:
	const FPS := 9.0
	if at_frame("roar", 5, FPS):
		Audio.play("roar")
		Shockwave.spawn(get_parent(), position, 90.0, 0.0, 240.0)._hit = true
	var f := act_time * FPS
	if f > 5.0 and f < 13.0 and player:
		player.shake(2.5)
		var n := 9 if enraged else 6
		for i in n:
			if at_frame("rock%d" % i, 5 + int(i * 8.0 / n), FPS):
				var spot := player.global_position + (Vector2.ZERO if i % 3 == 0 else Vector2.from_angle(randf() * TAU) * randf_range(30.0, 110.0))
				spot = spot.clamp(arena.position, arena.end)
				LobbedRock.throw(get_parent(), spot + Vector2(10, 0), spot, 260.0, 1.0, 24.0, 13.0, true, 0.0)
	return play_move("roar", FPS)


## Both hands into the floor: light comes up where you stand, then in a ring around it. Stay out of the ring, then step in.
func _move_burst(player: Player, _delta: float) -> bool:
	const FPS := 11.0
	if act_time * FPS < 8.0:
		track(player)
	if at_frame("mark", 8, FPS) and player:
		var at := player.global_position
		_track(GroundBlast.spawn(get_parent(), at.clamp(arena.position, arena.end), 40.0, 16.0, 0.75, "fire", true))
		for i in 8:
			var spot := at + Vector2.from_angle(TAU * i / 8.0) * Vector2(104, 74)
			_track(GroundBlast.spawn(get_parent(), spot.clamp(arena.position, arena.end), 27.0, 13.0, 1.55, "fire", true))
	if at_frame("quake", 13, FPS):
		Audio.play("slam")
		dust(18, 120.0)
		if player:
			player.shake(5.0)
	return play_move("burst", FPS)


## An open hand through the air, and the fire on it flies on. Twice, the second time through the gaps of the first.
func _move_flames(player: Player, _delta: float) -> bool:
	const FPS := 10.0
	var turn := act_time - (0.0 if act_time * FPS < 12.0 else 12.0 / FPS)
	var second := act_time * FPS >= 12.0
	if turn * FPS < 5.0:
		track(player)
	if at_frame("throw_b" if second else "throw_a", 18 if second else 6, FPS):
		Audio.play("fire")
		var n := 6 if second else 7
		for i in n:
			var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
			p.setup("fire", _dir.rotated(deg_to_rad(18.0) * (i - (n - 1) / 2.0)), 165.0, 10.0, false)
			p.position = position + _dir * (radius + 10.0)
			get_parent().add_child(p)
	_hold("sweep", mini(11, int(turn * FPS)))
	return act_time * FPS > 25.0


## Near the end his heart beats so hard that the floor feels it: rings, one after the other, with a gap to walk through. Then he has nothing left for a while.
func _move_heart(player: Player, _delta: float) -> bool:
	const BEAT := 1.05
	if act_time < BEAT * 4.0 + 0.6:
		_hold("roar", 4 + int(act_time * 6.0) % 2)
		glow.modulate.a = 0.9 if fposmod(act_time, BEAT) < 0.25 else 0.4
		for i in 4:
			if act_time > 0.6 + BEAT * i and at_frame("beat%d" % i, 0, 1.0):
				Audio.play("hit_heavy", 0.0)
				Audio.play("slam", 0.0)
				if player:
					player.shake(3.0)
				Shockwave.spawn(get_parent(), position, 230.0, 11.0, 120.0)
		return false
	_hold("hurt", 1 + int(act_time * 3.0) % 2)
	_out_of_breath()
	return act_time > BEAT * 4.0 + 3.2


func _update_visual() -> void:
	super()
	if burning and state == State.DOWN:
		glow.modulate.a = 0.08
