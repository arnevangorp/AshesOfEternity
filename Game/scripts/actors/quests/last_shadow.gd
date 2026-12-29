class_name LastShadow
extends QuestBoss
## The Last Shadow: what the old Death left behind in his garden. Boss of The House of the Old Death. From the owner's own picture of the Cloak of Death.
## First half: the harvest (half a circle in front of him), beds of flowers that turn black, souls that follow you, one step (he is gone, and comes down in the ring of light).
## Second half: two harvests, three steps, and the night without a moon: stay with the white lilies. After four or five attacks he goes down on one knee.

const COOL := {"reap": 2.6, "plant": 6.5, "call": 8.0, "step": 6.0, "dark": 17.0}
const REACH := 232.0
const HALF := 96.0           # degrees to both sides
const RING := 86.0

var gone := false
var night: CanvasModulate


func _think(player: Player, dist: float, delta: float) -> void:
	var options: Array[String] = ["plant", "call", "step"]
	if dist < 230.0:
		options.append_array(["reap", "reap", "reap"])
	else:
		options.append("step")
	if second:
		options.append_array(["dark", "step"])
	if choose(options, COOL, 5 if second else 4):
		return
	var side := signf(position.x - player.position.x)
	go_to(player.position + Vector2((side if side != 0.0 else 1.0) * 124.0, -2) - position, 30.0, delta)


func cannot_be_hit() -> bool:
	return super() or gone


func clear() -> void:
	super()
	gone = false
	modulate.a = 1.0


## The scythe goes through half a circle. Behind him is free. In the second half it comes back.
func _move_reap(player: Player, delta: float) -> bool:
	act_time += delta * (_pace() - 1.0)
	var anim := "reap" if _step == 0 else "reap2"
	var hit := _mark(anim, "hit")
	_show(anim, act_time)
	if act_time < _mark(anim, "lock"):
		_turn(player)
	if _now("ready", 0.12):
		Audio.play("charge", 0.05)
	if _now("hit", hit):
		Audio.play("swing", 0.0)
		Audio.play("hit_heavy", 0.1)
		if player:
			player.shake(4.0)
			var to := DeadFx.flat(player.global_position - global_position)
			if to.length() < REACH and (absf(rad_to_deg(_aim.angle_to(to))) < HALF or to.length() < 24.0):
				player.take_hit(22.0, to.normalized() * 240.0)
	if second and _step == 0 and act_time > hit + 0.18:
		_step = 1
		act_time = 0.0
		_fired.clear()
		return false
	return act_time > _long(anim)


## The scythe goes into the ground, and the flowers around you close.
func _move_plant(player: Player, delta: float) -> bool:
	act_time += delta * (_pace() - 1.0)
	_show("plant", minf(act_time, _long("plant") - 0.01))
	var hit := _mark("plant", "hit")
	if act_time < 0.5:
		_turn(player)
	if _now("ready", 0.15):
		Audio.play("gather", 0.0)
	if _now("in", hit):
		Audio.play("slam")
		Burst.spawn(get_parent(), position + Vector2(_side_now * 72.0, 0), ShadeFx.MOON, 24, 130.0, true)
		if player:
			player.shake(5.0)
	var n := 4 if second else 3
	for i in n:
		if _now("b%d" % i, hit + 0.05 + i * (0.62 if second else 0.75)) and player:
			ShadeFx.Bed.close(get_parent(), player.position + player.velocity * 0.35, 0.95)
			for k in (3 if second else 2):      # and some around it, never so close that you are shut in
				var a := randf() * TAU
				ShadeFx.Bed.close(get_parent(), (player.position + Vector2(cos(a), sin(a) * PixelShapes.GROUND) * randf_range(170.0, 280.0)).clamp(arena.position, arena.end), 1.05)
	return act_time > maxf(_long("plant"), hit + n * 0.75 + 0.5)


## Out of his cloak come the ones he carried.
func _move_call(player: Player, _delta: float) -> bool:
	var into := _long("call_in")
	var n := 6 if second else 4
	var stay := n * 0.34 + 0.6
	if act_time < into:
		_turn(player)
		_show("call_in", act_time)
		return false
	if act_time < into + stay:
		_loop("call", act_time - into)
		for i in n:
			if _now("s%d" % i, into + 0.1 + i * 0.34) and player:
				Audio.play("souls", 0.2)
				var out := (player.position - position).angle() + PI + (i - n / 2.0) * 0.5
				ShadeFx.Follower.send(get_parent(), position + Vector2(-_side_now * 50.0, -4), out, 0.5, 178.0 if second else 162.0)
		return false
	_show("call_out", act_time - into - stay)
	return act_time > into + stay + _long("call_out")


## He is not there any more. Where the ring of light is, he comes down.
func _move_step(player: Player, _delta: float) -> bool:
	var fade := 0.32
	var wait := 0.66 if second else 0.80
	if _step == 0:
		_loop("idle", act_time)
		modulate.a = 1.0 - clampf(act_time / fade, 0.0, 1.0)
		if _now("away", 0.02):
			Audio.play("dray_vanish", 0.0)
		if act_time > fade:
			gone = true
			_step = 1
			act_time = 0.0
			_fired.clear()
			if player:
				_to = (player.position + player.velocity * 0.30).clamp(arena.position, arena.end)
			ShadeFx.Mark.put(get_parent(), _to, RING, wait - 0.12 + _mark("fall", "hit"))
			Audio.play("alert", 0.1)
		return false
	if _step == 1:
		if act_time > wait - 0.12:      # he is there again just before the blow
			var side := -1.0 if _to.x > arena.get_center().x else 1.0
			position = _to - Vector2(side * 66.0, 2)
			_side_now = side
			_dir = Vector2(side, 0)
			_face(_dir)
			modulate.a = 1.0
			gone = false
			_step = 2
			act_time = 0.0
		return false
	_show("fall", act_time)
	if _now("hit", _mark("fall", "hit")):
		Audio.play("swing", 0.0)
		Audio.play("slam", 0.1)
		Burst.spawn(get_parent(), _to, ShadeFx.MOON, 26, 160.0, true)
		if player:
			player.shake(6.0)
			if in_flat(player.global_position, get_parent().to_global(_to)) < RING:
				player.take_hit(22.0, (player.position - _to).normalized() * 230.0)
	if _left < (2 if second else 1) and act_time > 0.46:
		_left += 1
		_step = 0
		act_time = 0.0
		_fired.clear()
		return false
	return act_time > _long("fall")


## Second half: no moon. Get to the lilies.
func _move_dark(player: Player, _delta: float) -> bool:
	var into := _long("call_in")
	if act_time < into:
		_turn(player)
		_show("call_in", act_time)
		if _now("ready", 0.05):
			Audio.play("dray_hole", 0.0)
		return false
	if _now("on", into) and player:
		ShadeFx.NoMoon.fall(get_parent(), night, arena, player.position)
	var t := act_time - into
	if t < 0.5:
		_loop("call", t)
		modulate.a = 1.0 - t / 0.5
		return false
	gone = true
	modulate.a = 0.0
	if t < ShadeFx.NoMoon.LONG - 0.4:
		return false
	modulate.a = clampf((t - ShadeFx.NoMoon.LONG + 0.4) / 0.4, 0.0, 1.0)
	_loop("idle", t)
	if t > ShadeFx.NoMoon.LONG:
		gone = false
		modulate.a = 1.0
		return true
	return false


func _finish() -> void:
	gone = false
	modulate.a = 1.0
	super()


func _draw() -> void:
	if act == "step" and _step == 1:
		return
	PixelShapes.shadow(self, Vector2(-_side_now * 6.0, -4), 44.0, 0.5)
	if state == State.DOWN or broken or not pose.is_empty():
		return
	if act == "reap" and _step < 2:
		var anim := "reap" if _step == 0 else "reap2"
		if act_time < 0.08 or act_time > _mark(anim, "hit"):
			return
		var sure := act_time > _mark(anim, "lock")
		for i in 97:
			if not sure and i % 6 > 3:
				continue
			var a := deg_to_rad(-HALF + i * 2.0)
			var p := Vector2(cos(a) * REACH * _side_now, sin(a) * REACH * PixelShapes.GROUND)
			draw_rect(Rect2((p / 2.0).round() * 2.0 - Vector2(3, 2), Vector2(8, 6)), Color(ShadeFx.MOON if sure else ShadeFx.DARK, 0.95 if sure else 0.8))

