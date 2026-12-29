class_name QuestBoss
extends AshFoe
## Shared by the bosses of the two long quests (The Reader, The Last Shadow): pictures by time instead of by number, a break at half health (signal broke, the fight node goes on from there),
## and a moment in which he is tired and every blow counts more. THE PLAYER CANNOT JUMP OR ROLL, ONLY RUN (205 a second): everything has to have a way out.
## Pictures and moments: Tools/pixel_kit/build_reader.py and build_oldshadow.py.

signal broke

const TIRED := 1.45

var second := false          # second half
var broken := false
var pose: Array = []
var _since := 0.0
var _count := 0
var _going := Vector2.ZERO
var _side_now := -1.0
var _aim := Vector2.LEFT
var _to := Vector2.ZERO
var _recent: Array[String] = []
var _step := 0
var _left := 0


func _ready() -> void:
	super()
	_asked = true
	aware = true
	_dir = Vector2.LEFT
	collision_mask = 0      # his arena is a rectangle, he does not get stuck behind a well


func _can_see(player: Player) -> bool:      # there is no corner where he loses you
	return player != null and player.state != Player.State.DOWN


func look_at_point(at: Vector2) -> void:
	_dir = (at - global_position).normalized()
	if absf(_dir.x) > 0.05:
		_side_now = signf(_dir.x)
	_face(Vector2(_side_now, 0))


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


# --- being hit ------------------------------------------------------------------------

func is_tired() -> bool:
	return act == "pant" and act_time > 0.3


func cannot_be_hit() -> bool:
	return broken or not pose.is_empty()


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if cannot_be_hit():
		return false
	if is_tired():
		amount = roundf(amount * TIRED)
	if not second:
		amount = minf(amount, health - max_health * 0.5)
	var ok := super(maxf(amount, 0.0), knock * 0.03)
	if ok and state != State.DOWN and not second and health <= max_health * 0.5:
		_break()
	return ok


func hold_fast(_seconds: float) -> void:
	pass


func clear() -> void:
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	_cancel_blasts()


func _break() -> void:
	broken = true
	passive = true
	clear()
	_knock = Vector2.ZERO
	velocity = Vector2.ZERO
	act = ""
	state = State.IDLE
	modulate.a = 1.0
	Audio.play("incapacitated")
	show_pose("pant", true)
	broke.emit()


func rise() -> void:
	broken = false
	second = true
	pose = []
	_count = 0
	_cool.clear()
	_cool["breath"] = 0.7
	act = ""


func _incapacitate() -> void:
	clear()
	modulate.a = 1.0
	super()


# --- the fight ------------------------------------------------------------------------

func start(move: String, cooldown: float) -> void:
	super(move, cooldown)
	visual.speed_scale = 1.0
	_step = 0


func _finish() -> void:
	super()
	_left = 0
	_cool["breath"] = 0.35 if second else 0.6


## Chooses out of `options` what he has not done the last two times. True when he started something.
func choose(options: Array[String], cool: Dictionary, every: int) -> bool:
	if _count >= every:
		_count = 0
		start("pant", 0.0)
		return true
	if not ready_for("breath"):
		return false
	options = options.filter(func(o: String) -> bool: return ready_for(o) and o not in _recent)
	if options.is_empty():
		return false
	var pick: String = options.pick_random()
	_recent.append(pick)
	if _recent.size() > 2:
		_recent.pop_front()
	_count += 1
	_going = Vector2.ZERO
	start(pick, float(cool[pick]) * (0.75 if second else 1.0))
	return true


func go_to(way: Vector2, near: float, delta: float, fast := 1.0) -> void:
	var want := way.limit_length(1.0) if way.length() > near else Vector2.ZERO
	_going = _going.lerp(want * float(data.speed) * fast * (1.25 if second else 1.0), minf(1.0, delta * 3.0))
	velocity = _going
	if _going.length() > 12.0:
		_play("walk")
		visual.speed_scale = clampf(_going.length() / float(data.speed), 0.6, 1.5)
	else:
		visual.speed_scale = 1.0
		_play("idle")


func _turn(player: Player) -> void:
	if player == null:
		return
	var to := player.global_position - global_position
	if absf(to.x) > 14.0:
		_side_now = signf(to.x)
	_aim = Vector2(_side_now, 0)
	_dir = _aim
	_face(_aim)


func _face(dir: Vector2) -> void:      # he does not turn round because you walk past his feet
	super(dir if act != "" or not pose.is_empty() or absf(dir.x) > 0.3 else Vector2(_side_now, 0))
	if absf(dir.x) > 0.3:
		_side_now = signf(dir.x)


func _pace() -> float:
	return 1.15 if second else 1.0


## Out of breath: hit him now.
func _move_pant(_player: Player, _delta: float) -> bool:
	var into := _long("pant_in")
	var stay := 2.3 if second else 2.9
	if act_time < into:
		_show("pant_in", act_time)
		if _now("drop", into * 0.5):
			_tired_now()
		return false
	if act_time < into + stay:
		_loop("pant", act_time - into)
		return false
	_show("pant_out", act_time - into - stay)
	return act_time > into + stay + _long("pant_out")


func _tired_now() -> void:
	Audio.play("hit_heavy", 0.0)


static func in_flat(a: Vector2, b: Vector2) -> float:
	return DeadFx.flat(a - b).length()
