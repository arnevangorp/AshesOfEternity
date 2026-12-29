class_name ShadeFx
## What The Last Shadow does besides his scythe: beds that turn black, souls that follow you, and the night in which only the white lilies still glow.

const MOON := Color("c4baff")
const DARK := Color("6b5bb4")
const LILIES := preload("res://assets/effects/fx_lilies.png")
const GLOW := preload("res://assets/effects/fx_glow.png")


## A bed of flowers that closes: black, and hands in it.
class Bed extends Node2D:
	const R := 66.0
	const UP := 1.1
	var wait := 0.95
	var t := 0.0
	var _hurt := 0.0
	var ground := DeadFx.Floor.new()

	static func close(parent: Node, at: Vector2, p_wait := 0.95) -> void:
		var b := Bed.new()
		b.wait = p_wait
		b.add_child(b.ground)
		DeadFx.add(parent, b, at)

	func _physics_process(delta: float) -> void:
		t += delta
		_hurt -= delta
		ground.r = R * clampf(t / (wait * 0.8), 0.0, 1.0) * clampf((wait + UP + 0.3 - t) / 0.3, 0.0, 1.0)
		ground.edge = ShadeFx.MOON if t < wait and int(t * 14.0) % 2 else ShadeFx.DARK
		ground.ring = R + 5.0 if t > 0.15 and t < wait else 0.0
		if t >= wait and t - delta < wait:
			Audio.play("dig", 0.15)
			Burst.spawn(get_parent(), position, ShadeFx.MOON, 12, 100.0, true)
		if t > wait + 0.05 and t < wait + UP - 0.2 and _hurt <= 0.0:
			var p := DeadFx.you(self)
			if p:
				var d := p.global_position - global_position
				if DeadFx.flat(d).length() < R:
					_hurt = 0.7
					p.take_hit(15.0, d.normalized() * 130.0)
		if t > wait + UP + 0.3:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		if t < wait or t > wait + UP:
			return
		var up := clampf((t - wait) / 0.14, 0.0, 1.0) * clampf((wait + UP - t) / 0.2, 0.0, 1.0)
		for i in 9:
			var a := TAU * i / 9.0 + 0.4
			var k := 0.72 if i % 3 else 0.3
			DeadFx.hand(self, Vector2(cos(a) * R * k, sin(a) * R * k * PixelShapes.GROUND + 8.0).round(), i, t, up)


## Where he is going to come down.
class Mark extends Node2D:
	var r := 80.0
	var long := 0.8
	var t := 0.0

	static func put(parent: Node, at: Vector2, p_r: float, p_long: float) -> void:
		var m := Mark.new()
		m.r = p_r
		m.long = p_long
		m.z_index = -1
		DeadFx.add(parent, m, at)

	func _process(delta: float) -> void:
		t += delta
		if t > long:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		PixelShapes.disc(self, Vector2.ZERO, r * clampf(t / long, 0.1, 1.0), Color(ShadeFx.DARK, 0.45))
		PixelShapes.ring(self, Vector2.ZERO, r, Color(ShadeFx.MOON, 0.95), 4.0)


## Somebody he carried once. It flies after you, but it cannot turn fast, and it gets tired. One blow sends it off.
class Follower extends Node2D:
	const LIFE := 5.0
	var radius := 12.0
	var speed := 172.0
	var turn := 2.1
	var way := 0.0
	var t := 0.0
	var wait := 0.6
	var _trail: Array[Vector2] = []

	static func send(parent: Node, at: Vector2, p_way: float, p_wait: float, p_speed := 172.0) -> void:
		var f := Follower.new()
		f.way = p_way
		f.wait = p_wait
		f.speed = p_speed
		DeadFx.add(parent, f, at)
		f.add_to_group("hittable")
		Settings.glide(f)

	func take_hit(_amount: float, _knock := Vector2.ZERO) -> bool:
		_gone()
		return true

	func _gone() -> void:
		Audio.play("souls", 0.25)
		Burst.spawn(get_parent(), position + Vector2(0, -28), Color("9cc4cc"), 14, 90.0, true)
		queue_free()

	func _physics_process(delta: float) -> void:
		t += delta
		var p := DeadFx.you(self)
		var fast := speed * clampf((t - wait) / 0.5, 0.12, 1.0) * clampf((LIFE - t) / 0.8, 0.35, 1.0)
		if p and t > wait:
			way = rotate_toward(way, (p.global_position - global_position).angle(), turn * delta)
		position += Vector2.from_angle(way) * fast * delta
		_trail.push_front(position)
		if _trail.size() > 9:
			_trail.pop_back()
		if p and t > wait and p.global_position.distance_to(global_position) < 15.0 and p.state != Player.State.DOWN:
			p.take_hit(12.0, Vector2.from_angle(way) * 110.0)
			_gone()
		elif t > LIFE:
			_gone()
		queue_redraw()

	func _draw() -> void:
		PixelShapes.shadow(self, Vector2.ZERO, 8.0, 0.25)
		var up := Vector2(0, -32.0 + roundf(sin(t * 5.0) * 3.0))
		for i in range(2, _trail.size(), 2):
			draw_rect(Rect2((_trail[i] - position + up - Vector2(3, 3)).round(), Vector2(6, 6)), Color(0.6, 0.55, 0.95, 0.4 - i * 0.035))
		draw_set_transform(up, 0.0, Vector2(-2 if cos(way) < 0.0 else 2, 2))
		draw_texture_rect_region(LostSoul.TEX, Rect2(-11.5, -17.5, 23, 35), Rect2(int(t * 9.0) % 4 * 23, 0, 23, 35), Color(1, 1, 1, minf(1.0, t * 3.0)))


## The night in the middle of the fight: four places where the lilies still glow. Outside of them the dark takes hold of you.
class NoMoon extends Node2D:
	const R := 92.0
	const LONG := 7.6
	const LEAD := 1.9      # so long you have to get to the light
	var t := 0.0
	var spots: Array[Vector2] = []
	var _next := LEAD
	var _night: CanvasModulate
	var _was := Color.WHITE

	static func fall(parent: Node, night: CanvasModulate, room: Rect2, you: Vector2) -> void:
		var n := NoMoon.new()
		n._night = night
		n._was = night.color if night else Color.WHITE
		n.z_index = 3
		# one of them is never far away
		var near := you + Vector2.from_angle(randf() * TAU) * Vector2(150, 90)
		n.spots.append(near.clamp(room.position, room.end).round())
		for q: Vector2 in [Vector2(0.14, 0.2), Vector2(0.86, 0.24), Vector2(0.2, 0.9), Vector2(0.8, 0.86), Vector2(0.5, 0.5)]:
			var at := room.position + room.size * q
			if n.spots.size() < 4 and n.spots.all(func(s: Vector2) -> bool: return s.distance_to(at) > 170.0):
				n.spots.append(at.round())
		DeadFx.add(parent, n, Vector2.ZERO)

	func _exit_tree() -> void:
		if is_instance_valid(_night):
			_night.color = _was

	func lit(at: Vector2) -> bool:
		return spots.any(func(s: Vector2) -> bool: return DeadFx.flat(at - s).length() < R)

	func _physics_process(delta: float) -> void:
		t += delta
		var k := clampf(t / 0.9, 0.0, 1.0) * clampf((LONG - t) / 0.7, 0.0, 1.0)
		if is_instance_valid(_night):
			_night.color = _was.lerp(Color(0.19, 0.18, 0.36), k)
		var p := DeadFx.you(self)
		_next -= delta
		if p and _next <= 0.0 and t < LONG - 1.4:
			_next = 0.62
			if not lit(p.position):
				DeadFx.PoolArm.grow(get_parent(), p.position + p.velocity * 0.25, 0.72, 13.0)
		if t > LONG:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		var k := clampf(t / 0.6, 0.0, 1.0) * clampf((LONG - t) / 0.6, 0.0, 1.0)
		for s in spots:
			for i in 3:
				var r := R * (1.25 - i * 0.3)
				draw_texture_rect(ShadeFx.GLOW, Rect2(s - Vector2(r, r * PixelShapes.GROUND) * 1.5, Vector2(r, r * PixelShapes.GROUND) * 3.0), false, Color(3.6, 3.4, 3.0, k * (0.30 + 0.03 * sin(t * 3.0 + s.x))))
			PixelShapes.ring(self, s, R, Color(4.6, 4.4, 3.6, 0.9 * k), 2.0)
			var size := LILIES.get_size() * 2.0
			draw_texture_rect(LILIES, Rect2((s - size * Vector2(0.5, 0.6)).round(), size), false, Color(5.0, 5.0, 3.4, k))
		if t > 1.0:
			for i in 7:      # his eyes, everywhere
				var at := spots[0] + Vector2(cos(i * 2.3) * (190.0 + 34.0 * i), sin(i * 1.7) * 150.0)
				if not lit(at) and fmod(t + i * 0.7, 1.9) > 0.35:
					for x: float in [-7.0, 3.0]:
						draw_rect(Rect2((at + Vector2(x, 0)).round(), Vector2(6, 2)), Color(5.0, 4.6, 3.0, k))
