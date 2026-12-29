class_name Ogre
extends Enemy
## Shared body of the four Ironfang ogres. Each ogre has its own script that decides what to do (_think)
## and one _move_<name>() function per move. Moves play their own animation from the character folder.

## Walks between these points (measured from where it stands) until it notices the player.
@export var patrol: PackedVector2Array = []
## Where a guard without a patrol looks. He turns his head slowly to both sides.
@export var look := Vector2.DOWN

## Sneaking, only in levels with a Stealth node. alert 0..1 is how sure he is, aware = he knows you are here.
var stealth: Stealth
var aware := false
var alert := 0.0
var gaze := Vector2.DOWN
var last_spot := Vector2.ZERO
## Seconds until he answers the shout of another ogre.
var called := 0.0
var _lost := 0.0           # seconds since he last saw you
var _sign_time := 9.0
var _asked := false

var act := ""              # current move, empty while walking around
var act_time := 0.0
var _fired := {}           # events already triggered in this move
var _cool := {}            # move name -> seconds left
var _anim_speed := 1.0
var _home := Vector2.INF
var _leg := 0
var _pause := 1.0
var _walked := 0.0


func _physics_process(delta: float) -> void:
	_time += delta
	act_time += delta
	_flash = maxf(0.0, _flash - delta * 7.0)
	_stagger = maxf(0.0, _stagger - delta)
	_knock = _knock.move_toward(Vector2.ZERO, 600.0 * delta)
	for k: String in _cool:
		_cool[k] = maxf(0.0, _cool[k] - delta)
	velocity = Vector2.ZERO
	var player: Player = get_tree().get_first_node_in_group("player")
	if _home == Vector2.INF:
		_home = position
	if not _asked:
		_asked = true
		stealth = get_tree().get_first_node_in_group("stealth")
		gaze = look.normalized()
	if stealth:
		_watch(player, delta)
	if state == State.DOWN:
		air = move_toward(air, 0.0, 300.0 * delta)
		var fall := int(visual.meta.get("fall", 6))
		var total := visual.sprite_frames.get_frame_count("down_" + facing)
		var f := int(_time * 12.0)
		_hold("down", f if f < fall else fall + int((_time - fall / 12.0) * 4.0) % (total - fall))
	elif asleep:
		act = ""
		state = State.IDLE
		_play("idle")
	elif act != "":
		if call("_move_" + act, player, delta):
			_finish()
	elif state == State.HURT:
		_hold("hurt", mini(2, int(_time * 12.0)))
		if _time > 0.24:
			state = State.CHASE
	elif passive or not _can_see(player):
		state = State.IDLE
		if passive:
			_play("idle")
		else:
			_wander(delta)
	else:
		state = State.CHASE
		var to := player.global_position - global_position
		_dir = to.normalized()
		_face(_dir)
		_think(player, to.length(), delta)
		velocity += _separation()
	held = maxf(0.0, held - delta)
	in_dark = in_dark and held > 0.0
	asleep = asleep and held > 0.0
	if held > 0.0 and air < 1.0:
		velocity = Vector2.ZERO
	velocity += _knock * (1.0 if act == "" or state == State.DOWN else 0.3)
	move_and_slide()
	if state != State.DOWN:
		position = position.clamp(arena.position, arena.end)
	_update_visual()


# --- sneaking -----------------------------------------------------------------

func _can_see(player: Player) -> bool:
	if stealth == null:
		return super(player)
	return aware and _lost < 1.0 and player != null and player.state != Player.State.DOWN and arena.grow(12.0).has_point(player.global_position)


## Does he see the player at this moment?
func _spots(player: Player) -> bool:
	if player == null or player.state == Player.State.DOWN or not arena.grow(12.0).has_point(player.global_position):
		return false
	var to := player.global_position - global_position
	var reach := sight * (1.5 if aware else 1.0)
	if stealth.covered:
		reach = 80.0 if aware else 24.0
	if to.length() > reach:
		return false
	if not aware and to.length() > 26.0 and absf(rad_to_deg(gaze.angle_to(to))) > Stealth.HALF_VIEW:
		return false
	return stealth.clear_line(global_position, player.global_position)


func _watch(player: Player, delta: float) -> void:
	_sign_time += delta
	if state == State.DOWN or passive:
		return
	gaze = Vector2.from_angle(rotate_toward(gaze.angle(), _dir.angle(), delta * (6.0 if alert > 0.3 else 2.4)))
	var sees := _spots(player)
	if called > 0.0 and not aware:
		called -= delta
		if called <= 0.0 and player and arena.grow(12.0).has_point(player.global_position):
			_notice(false)
	if aware:
		if sees:
			_lost = 0.0
			last_spot = player.global_position
		else:
			_lost += delta
			if _lost > 5.0:
				aware = false
				alert = 0.0
				_pause = 0.6
		return
	if sees:
		last_spot = player.global_position
		alert += delta * lerpf(4.0, 1.3, clampf(global_position.distance_to(last_spot) / sight, 0.0, 1.0))
	elif stealth.loud > 0.0 and player and global_position.distance_to(player.global_position) < stealth.loud and arena.grow(12.0).has_point(player.global_position):
		last_spot = player.global_position      # hears something: turns around, does not know yet
		alert = minf(0.8, alert + delta * 1.6)
	else:
		alert = maxf(0.0, alert - delta * 0.35)
	if alert >= 1.0:
		_notice(true)


## Something happened over there.
func wonder(at: Vector2, how_sure: float) -> void:
	if not aware:
		last_spot = at
		alert = maxf(alert, how_sure)


func _notice(shouts: bool) -> void:
	aware = true
	alert = 1.0
	called = 0.0
	_lost = 0.0
	_sign_time = 0.0
	if act == "" and state == State.IDLE:
		state = State.CHASE
	for m in ["tackle", "throw", "bull"]:      # a moment to react before the first big move
		_cool[m] = maxf(_cool.get(m, 0.0), 0.7)
	if shouts:
		Audio.play("alert")
		stealth.shout(self)


## Nobody to fight: walk the patrol, or go back to the own place and stand there.
func _wander(delta: float) -> void:
	if stealth and (alert > 0.3 or aware):
		var there := last_spot - position
		_dir = there.normalized() if there.length() > 4.0 else _dir
		_face(_dir)
		if aware and there.length() > 14.0:      # lost you: goes to where you were and looks around
			walk_toward(_dir, 0.75)
		else:
			_play("idle")
			if aware:
				_dir = _dir.rotated(delta * 1.4)
		return
	var goal := _home if patrol.is_empty() else _home + patrol[_leg]
	var to := goal - position
	_pause -= delta
	if _pause > 0.0 or to.length() < 6.0 or _walked > 7.0:
		if _pause <= 0.0 and not patrol.is_empty():      # arrived, or something is in the way: look around, then turn
			_leg = (_leg + 1) % patrol.size()
			_pause = randf_range(1.2, 2.6)
		_walked = 0.0
		if stealth and patrol.is_empty():
			_dir = look.normalized().rotated(sin(_time * 0.7) * 0.75)
			_face(_dir)
		_play("idle")
		return
	_walked += delta
	_dir = to.normalized()
	_face(_dir)
	walk_toward(_dir, 0.45)


## True when two other ogres are already attacking. The rest wait for their turn.
func crowded() -> bool:
	var busy := 0
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e != self and e is Ogre and e.act != "":
			busy += 1
	return busy >= 2


## Override: walk around and call start("move") when it makes sense.
func _think(_player: Player, _dist: float, _delta: float) -> void:
	pass


func ready_for(move: String) -> bool:
	return _cool.get(move, 0.0) <= 0.0


func start(move: String, cooldown: float) -> void:
	act = move
	act_time = 0.0
	_fired.clear()
	_cool[move] = cooldown * randf_range(0.85, 1.2)
	state = State.WINDUP


func _finish() -> void:
	act = ""
	air = 0.0
	state = State.CHASE
	_time = 0.0


## True exactly once per move for each name, when the animation reaches the frame.
func at_frame(event: String, frame_number: int, fps: float) -> bool:
	if _fired.has(event) or act_time * fps * _anim_speed < frame_number:
		return false
	_fired[event] = true
	return true


## Shows an animation by time. Returns true when it is over.
func play_move(anim: String, fps: float) -> bool:
	var n := visual.sprite_frames.get_frame_count("%s_%s" % [anim, facing])
	var f := int(act_time * fps * _anim_speed)
	_hold(anim, mini(f, n - 1))
	return f >= n


func loop_move(anim: String, fps: float) -> void:
	var n := visual.sprite_frames.get_frame_count("%s_%s" % [anim, facing])
	_hold(anim, int(act_time * fps * _anim_speed) % n)


func walk_toward(dir: Vector2, speed_scale := 1.0) -> void:
	velocity = dir * float(data.speed) * speed_scale
	_play("walk" if speed_scale != 0.0 else "idle")


## Hits the player if he is within reach and inside the arc in front of the ogre.
func strike(player: Player, reach: float, arc: float, damage: float, knock: float) -> bool:
	Audio.play("swing", 0.15)
	if player == null:
		return false
	var to := player.global_position - global_position
	if to.length() > reach + 8.0:
		return false
	if to.length() > radius and absf(rad_to_deg(_dir.angle_to(to))) > arc * 0.5:
		return false
	return player.take_hit(damage, to.normalized() * knock)


func track(player: Player) -> void:
	if player:
		_dir = (player.global_position - global_position).normalized()
		_face(_dir)


func hand_point(which: String) -> Vector2:
	var h := visual.hand(which if facing != "right" else "N")
	return h.pos if not h.is_empty() else Vector2(0, -visual.body_size().y * 0.6)


func dust(count := 6, speed := 50.0) -> void:
	Burst.spawn(get_parent(), position + Vector2(randf_range(-radius, radius), 0), Color("9a90a4"), count, speed)


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if state == State.DOWN:
		return false
	var busy := act != ""
	var unseen := stealth != null and not aware
	if unseen:      # he never saw it coming: small ogres go down at once, big ones feel it four times
		amount = maxf(amount * 4.0, health if max_health <= 60.0 else 0.0)
	var ok := super(amount, knock)
	if unseen:
		if state == State.DOWN:
			stealth.fell(self)
		else:
			_notice(true)
	if busy and state == State.HURT:
		state = State.WINDUP      # an ogre in the middle of a move does not flinch
	return ok


func _incapacitate() -> void:
	act = ""
	super()


func _draw_overlay() -> void:
	super()
	if stealth == null or state == State.DOWN:
		return
	var at := Vector2(0, -visual.body_size().y - 18.0 - air).round()
	if aware and _sign_time < 1.1:
		var hop := roundf(maxf(0.0, 1.0 - _sign_time * 5.0) * 8.0)
		_sign(at - Vector2(0, hop), ["11", "11", "11", "11", "00", "11"], Color("ff8a5c"), 1.0)
	elif aware and _lost > 1.0:
		_sign(at, QUESTION, Color("f2c868"), 1.0)
	elif not aware and alert > 0.06:
		_sign(at, QUESTION, Color("ffb05c"), alert)


const QUESTION := ["0110", "1001", "0001", "0010", "0000", "0010"]


## A little sign of big pixels above the head, filled from below.
func _sign(at: Vector2, rows: Array, color: Color, full: float) -> void:
	var w: int = rows[0].length()
	for pass_ in 2:
		for y in rows.size():
			for x in w:
				if rows[y][x] == "1":
					var p := at + Vector2(x * 2 - w, y * 2 - rows.size() * 2)
					if pass_ == 0:
						overlay.draw_rect(Rect2(p - Vector2(2, 2), Vector2(6, 6)), Color("1b1628"))
					else:
						overlay.draw_rect(Rect2(p, Vector2(2, 2)), color if float(rows.size() - y) / rows.size() <= full + 0.01 else Color("8d84a0"))


func _update_visual() -> void:
	super()
	queue_redraw()
