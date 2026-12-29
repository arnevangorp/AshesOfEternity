class_name Sylval
extends AshFoe
## Sylval, the knight behind the wanderer's gate. Small, thin and very fast, and he can talk. He dashes across the hall (a glowing line shows where),
## cuts three times, or lifts his sword until it is yellow and lets a stream of lava run at you; the pillars stop it.
## After two or three attacks he has to lean on his sword and catch his breath: then he takes more damage. Half beaten: two dashes, two streams.

const GLOW_LINE := [Color("ffd98a"), Color("f07a34"), Color("8a2f2c")]
const TIRED := 1.5             # damage he takes while he rests

var enraged := false
var _last := ""
var _word := 0
var _gave := false
var _tired := 0                # attacks since the last rest
var _dash_to := Vector2.ZERO
var _dash_from := Vector2.ZERO
var _dashes := 0
var _touched := false
var _ghosts: Array = []        # [position, picture, flipped, seconds left]
var _lines := Node2D.new()


func _ready() -> void:
	super()
	_lines.z_index = -1
	_lines.draw.connect(_draw_lines)
	add_child(_lines)


## He gave his sword away.
func let_go() -> void:
	_gave = true


func _update_visual() -> void:
	super()
	if _gave and state == State.DOWN:
		_hold("bare", int(_time * 4.0) % 6)
	for g: Array in _ghosts:
		g[3] -= get_physics_process_delta_time()
	_ghosts = _ghosts.filter(func(g: Array) -> bool: return g[3] > 0.0)
	_lines.queue_redraw()


# --- he can talk ----------------------------------------------------------------

func speaker() -> String:
	return Game.npcs.sylval.name


func set_talking(_on: bool) -> void:
	pass


func prompt() -> String:
	return "Talk"


func interact(room: Node) -> void:
	var lines: Array = Game.npcs.sylval.after
	room.talk(self, [lines[_word % lines.size()]])
	_word += 1


func look_at_point(at: Vector2) -> void:
	_dir = (at - global_position).normalized()
	_face(_dir)


func show_roar() -> void:
	start("greet", 0.0)


func _move_greet(_player: Player, _delta: float) -> bool:
	loop_move("high", 10.0)
	if at_frame("ring", 6, 10.0):
		Audio.play("fire")
		Burst.spawn(get_parent(), position + Vector2(0, -90), Color("ffb850"), 30, 110.0, true)
		for i in 10:
			GroundFire.light(get_parent(), position + Vector2.from_angle(TAU * i / 10.0) * Vector2(64, 42), 1.2, 0.0, 1.0)
	return act_time > 1.7


# --- the fight --------------------------------------------------------------------

func _think(_player: Player, dist: float, delta: float) -> void:
	if not enraged and health < max_health * 0.5:
		enraged = true
		_tired = 0
		Burst.spawn(get_parent(), position + Vector2(0, -50), Color("ff9a3c"), 40, 130.0, true)
		_begin_dash()
		return
	if _tired >= (4 if enraged else 3) or (_tired == 2 and not enraged and randf() < 0.012):
		_tired = 0
		start("pant", 0.0)
		return
	if ready_for("breath"):
		var options: Array[String] = []
		if dist < radius + 58.0 and ready_for("cut"):
			options.append("cut")
		if dist > 84.0 and ready_for("dash"):
			options.append("dash")
		if dist > 110.0 and ready_for("stream"):
			options.append("stream")
		if options.size() > 1:
			options.erase(_last)
		if not options.is_empty():
			_last = options.pick_random()
			_tired += 1
			if _last == "dash":
				_begin_dash()
			else:
				start(_last, {"cut": 1.0, "stream": 3.4}[_last])
			return
	if dist > radius + 40.0:      # never straight at you
		walk_toward((_dir + _dir.orthogonal() * _side * 0.55).normalized(), 1.0)
		if randf() < delta * 1.4:
			_side = -_side
	else:
		circle(dist, 66.0, delta, 0.9)


func _finish() -> void:
	super()
	_cool["breath"] = 0.12 if enraged else 0.26


func _begin_dash() -> void:
	_dashes = 2 if enraged else 1
	start("dash", 1.7)


## Stands with the sword behind him, the line glows, and he is on the other side.
func _move_dash(player: Player, _delta: float) -> bool:
	var ready_time := 0.34 if enraged else 0.46
	if act_time < ready_time:
		if act_time < ready_time * 0.62:
			track(player)
			_dash_from = position
			_dash_to = _far_end(player)
		elif at_frame("ready", 0, 1.0):
			Audio.play("charge", 0.05)
		play_move("ready", 9.0)
		return false
	if at_frame("go", 0, 1.0):
		_touched = false
		_face((_dash_to - position).normalized())
		_dir = (_dash_to - position).normalized()
		Audio.play("swing", 0.05)
		Burst.spawn(get_parent(), position, Color("a8707c"), 12, 90.0)
	loop_move("dash", 14.0)
	var way := _dash_to - position
	velocity = _dir * 780.0
	_leave_ghost()
	if player and not _touched and player.global_position.distance_to(global_position) < radius + 20.0:
		_touched = player.take_hit(15.0, _dir.orthogonal() * 150.0 * (1.0 if randf() < 0.5 else -1.0))
	if way.dot(_dir) > 14.0 and act_time < ready_time + 0.75 and not is_on_wall():
		return false
	velocity = Vector2.ZERO
	_dashes -= 1
	if _dashes > 0:
		start("dash", 1.7)
	return _dashes <= 0


## Through you, and a good piece on. Not into a wall, not out of the hall.
func _far_end(player: Player) -> Vector2:
	if player == null:
		return position
	var to := player.global_position - position
	var far := minf(to.length() + 120.0, 460.0)
	return (position + to.normalized() * far).clamp(arena.position, arena.end)


func _leave_ghost() -> void:
	if _ghosts.is_empty() or (_ghosts[-1][0] as Vector2).distance_to(position) > 34.0:
		_ghosts.append([position, visual.sprite_frames.get_frame_texture(visual.animation, visual.frame), visual.flip_h, 0.32])


## Three cuts, each with a step. The last one goes wide.
func _move_cut(player: Player, _delta: float) -> bool:
	const FPS := 15.0
	var f := act_time * FPS * (1.12 if enraged else 1.0)
	_anim_speed = 1.12 if enraged else 1.0
	if f < 1.6 or (f > 3.4 and f < 4.4) or (f > 6.2 and f < 7.4):
		track(player)
	for hit: Array in [["a", 2, 118.0, 10.0, 1.0], ["b", 5, 118.0, 10.0, -1.0], ["c", 8, 178.0, 14.0, 1.0]]:
		if f >= hit[1] - 0.6 and f < hit[1] + 0.9:
			velocity = _dir * (230.0 if hit[0] == "c" else 180.0)
		if at_frame(hit[0], hit[1], FPS):
			_sweep(hit[2], hit[4])
			if strike(player, radius + (62.0 if hit[0] == "c" else 52.0), hit[2] + 14.0, hit[3], 130.0):
				player.shake(3.0)
	return play_move("cut", FPS)


func _sweep(arc: float, turn: float) -> void:
	var fx := SlashEffect.new()
	fx.setup(_dir.angle(), deg_to_rad(arc), radius + 54.0, turn * (-1.0 if visual.flip_h else 1.0), "fire")
	fx.thick = 11.0
	fx.position = position + Vector2(0, -34) + _dir * 6.0
	fx.z_index = -1 if facing == "up" else 1
	get_parent().add_child(fx)
	WeaponSpark.spawn(get_parent(), fx.position + _dir * 40.0, "ember", _dir * 70.0, 9, 18.0)


## The sword over his head turns yellow, then the lava runs.
func _move_stream(player: Player, _delta: float) -> bool:
	var lift := 0.52 if enraged else 0.7
	if act_time < lift:
		if act_time < lift - 0.14:
			track(player)
		if at_frame("glow", 0, 1.0):
			Audio.play("gather", 0.05)
		_hold("high", mini(3, int(act_time / lift * 4.0)))
		return false
	if at_frame("go", 0, 1.0):
		Audio.play("slam", 0.1)
		if player:
			player.shake(3.0)
		var turns := [-13.0, 13.0] if enraged else [0.0]
		for a: float in turns:
			LavaStream.cast(get_parent(), position + _dir * 46.0, _dir.rotated(deg_to_rad(a)), 430.0, 16.0)
	_hold("stream", mini(3, int((act_time - lift) * 9.0)))
	return act_time > lift + 0.62


## Out of breath. This is your moment.
func _move_pant(_player: Player, _delta: float) -> bool:
	loop_move("pant", 9.0)
	return act_time > (1.35 if enraged else 1.9)


func is_tired() -> bool:
	return act == "pant"


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if act == "dash" and velocity.length() > 300.0:      # too fast to hit
		return false
	return super(roundf(amount * (TIRED if is_tired() else 1.0)), knock * 0.4)


func _incapacitate() -> void:
	super()
	_ghosts.clear()
	Burst.spawn(get_parent(), position + Vector2(0, -40), Color("ff9a3c"), 44, 110.0, true)


# --- drawing ------------------------------------------------------------------------

func _draw_lines() -> void:
	for g: Array in _ghosts:
		var tex: AtlasTexture = g[1]
		var size := tex.get_size() * 2.0
		var at: Vector2 = (g[0] as Vector2) - position - visual.foot * 2.0
		_lines.draw_set_transform(at + Vector2(size.x if g[2] else 0.0, 0), 0.0, Vector2(-1 if g[2] else 1, 1))
		_lines.draw_texture_rect(tex, Rect2(Vector2.ZERO, size), false, Color(1.0, 0.5, 0.22, 0.55 * float(g[3]) / 0.32))
	_lines.draw_set_transform(Vector2.ZERO)
	if act == "dash" and not _fired.has("go") and state != State.DOWN:
		var to := _dash_to - position
		var n := int(to.length() / 6.0)
		var on := _fired.has("ready")
		for i in n:
			var p := (to * (float(i) / maxf(1.0, n))).round()
			var c: Color = GLOW_LINE[0] if on and (i + int(_time * 30.0)) % 3 else GLOW_LINE[1]
			_lines.draw_rect(Rect2(p + Vector2(-3, -2), Vector2(6, 4 if on else 2)), Color(c, 0.9 if on else 0.5 if (i + int(_time * 20.0)) % 2 else 0.25))
	if is_tired() and int(_time * 2.4) % 2:      # drops beside his head
		for i in 3:
			var y := -94.0 + fmod(_time * 26.0 + i * 11.0, 24.0)
			_lines.draw_rect(Rect2(Vector2(-20 + i * 20, y).round(), Vector2(2, 4)), Color("ffe2b0"))
