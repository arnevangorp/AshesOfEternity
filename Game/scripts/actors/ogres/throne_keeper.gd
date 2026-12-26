class_name ThroneKeeper
extends Warden
## Morr, who keeps the King's chair warm: the mini boss of the horned fortress. He fights with the halberd of the stair guard.
## Wide cut, a jump that sends a ring over the floor, and below half health he calls the guards. Nobody comes, and his crown falls off.
## That is your moment. After it he whirls the halberd around himself until he is dizzy.

## How high he sits above the floor in front of the chair.
const SEAT := 62.0
const CROWN := preload("res://assets/effects/fx_crown.png")

## Set by the level: he starts on the chair and stands up when the fight begins.
@export var on_throne := false
var seated := false
var crown := Sprite2D.new()
var _crown_on := true
var _from := Vector2.ZERO
var _to := Vector2.ZERO


func _ready() -> void:
	talk_row = "throne_keeper"
	super()
	crown.texture = CROWN
	crown.scale = Vector2(2, 2)
	add_child(crown)
	_asked = true      # nobody sneaks up on somebody who waits for you
	aware = true
	if on_throne and passive and state != State.DOWN:
		seated = true
		air = SEAT


func lay_down() -> void:
	super()
	seated = false
	air = 0.0
	_drop_crown(true)


func _play(action: String) -> void:
	super("sit" if seated and action == "idle" else action)


## He stays on the chair while he talks to you, and only then gets up.
func look_at_point(at: Vector2) -> void:
	if not seated:
		super(at)


func show_roar() -> void:
	if not seated:
		super()
		return
	seated = false
	var t := create_tween()
	t.tween_property(self, "air", 0.0, 0.45).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	t.tween_callback(func() -> void:
		Audio.play("slam")
		dust(12, 80.0)
		start("greet", 0.0))


func _drop_crown(at_once := false) -> void:
	if not _crown_on:
		return
	_crown_on = false
	var side := 40.0 if visual == null or not visual.flip_h else -40.0
	if at_once:
		crown.position = Vector2(side, -8)
		return
	var t := create_tween()
	t.tween_property(crown, "position", crown.position + Vector2(side * 0.5, -16), 0.18).set_ease(Tween.EASE_OUT)
	t.tween_property(crown, "position", Vector2(side, -8), 0.32).set_ease(Tween.EASE_IN)
	t.tween_callback(func() -> void:
		Audio.play("pickup", 0.0)
		crown.reparent(get_parent()))      # it stays where it fell


func _incapacitate() -> void:
	super()
	_drop_crown()


# --- the fight ----------------------------------------------------------------

func _think(_player: Player, dist: float, _delta: float) -> void:
	if not enraged and health < max_health * 0.5:
		enraged = true
		start("guards", 0.0)
		return
	var options: Array[String] = []
	if dist < radius + 70.0 and ready_for("reap"):
		options.append("reap")
	if dist > 90.0 and dist < 300.0 and ready_for("jump"):
		options.append("jump")
	if enraged and dist < 190.0 and ready_for("whirl"):
		options.append("whirl")
	if options.size() > 1:
		options.erase(_last)
	if not options.is_empty() and ready_for("breath"):
		_last = options.pick_random()
		start(_last, {"reap": 1.7, "jump": 5.0, "whirl": 8.0}[_last])
	elif dist > radius + 30.0:
		walk_toward(_dir, 1.15 if enraged else 1.0)
	else:
		walk_toward(_dir, 0.0)


func _finish() -> void:
	super()
	_cool["breath"] = 0.8


## The wide cut of the big halberd.
func _move_reap(player: Player, delta: float) -> bool:
	return _move_cut(player, delta)


## He calls for help. Nobody comes.
func _move_guards(player: Player, _delta: float) -> bool:
	const FPS := 9.0
	if at_frame("roar", 5, FPS):
		Audio.play("roar")
		Popup2D.spawn(get_parent(), position + Vector2(0, -112), "GUARDS!", Color("ffd577"))
		if player:
			player.shake(3.0)
	if at_frame("crown", 13, FPS):
		_drop_crown()
	if act_time > 1.9 and at_frame("nobody", 0, 1.0):
		Popup2D.spawn(get_parent(), position + Vector2(0, -104), "...", Color("cbbbe0"))
	if act_time > 2.7 and at_frame("alone", 0, 1.0):
		Popup2D.spawn(get_parent(), position + Vector2(0, -104), "nobody", Color("cbbbe0"))
	if act_time * FPS < 15.0:
		play_move("roar", FPS)
	else:
		_hold("hurt", 2)      # his arms hang down: hit him now
	return act_time > 3.6


func _move_jump(player: Player, _delta: float) -> bool:
	const CROUCH := 0.5
	const FLY := 0.75
	if act_time < CROUCH:
		track(player)
		_hold("leap", mini(4, int(act_time * 9.0)))
		_from = position
		_to = (player.global_position if player else position).clamp(arena.position, arena.end)
		return false
	var k := (act_time - CROUCH) / FLY
	if k < 1.0:
		if at_frame("off", 0, 1.0):
			dust(12, 90.0)
			Audio.play("charge")
			_track(GroundBlast.spawn(get_parent(), _to, 48.0, 18.0, FLY, "stone"))
		position = _from.lerp(_to, k)
		air = sin(k * PI) * 110.0
		collision_layer = 0 if air > 30.0 else 2
		_hold("leap", 5 + mini(2, int(k * 3.0)))
		return false
	air = 0.0
	collision_layer = 2
	if at_frame("wave", 0, 1.0):
		dust(16, 110.0)
		Shockwave.spawn(get_parent(), position, 130.0, 8.0, 150.0)
	var f := int((act_time - CROUCH - FLY) * 9.0)
	_hold("land", mini(7, f))
	return f > 8


func _move_whirl(player: Player, _delta: float) -> bool:
	const READY := 0.55
	const TURN := 1.7
	if act_time < READY:
		track(player)
		_hold("cut", mini(4, int(act_time * 9.0)))
		return false
	if act_time < READY + TURN:
		loop_move("spin", 14.0)
		if player:
			var to := player.global_position - global_position
			_dir = to.normalized()
			velocity = _dir * 105.0
			for i in 5:
				if act_time > READY + 0.12 + i * 0.32 and at_frame("round%d" % i, 0, 1.0):
					Audio.play("swing", 0.1)
					if to.length() < radius + 62.0:
						player.take_hit(9.0, _dir * 190.0)
		return false
	_hold("hurt", 1 + int(act_time * 4.0) % 2)      # dizzy
	if at_frame("dizzy", 0, 1.0):
		Popup2D.spawn(get_parent(), position + Vector2(0, -100), "dizzy", Color("cbbbe0"))
	return act_time > READY + TURN + 1.5


func _update_visual() -> void:
	super()
	weapon.position.y -= air
	if act == "whirl" and act_time > 0.55 and act_time < 2.25:
		weapon.position = Vector2(0, -34)
		weapon.rotation = act_time * 17.0
	if _crown_on:
		var h := visual.hand("H")
		if not h.is_empty():
			crown.position = (h.pos + Vector2((4.0 if facing == "right" else 0.0) * (-1.0 if visual.flip_h else 1.0), -20.0 - air)).round()
