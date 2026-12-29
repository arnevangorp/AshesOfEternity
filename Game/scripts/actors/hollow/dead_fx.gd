class_name DeadFx
## Everything that The Unclaimed does to you besides his own hands: arms out of the black, thrown boats, the place where he comes up, the light of his lantern and who stands up in it.
## All of it shows itself before it hurts, and all of it can be left by running.

const BLACK := Color("08050f")
const DEEP := Color("1e1240")
const EDGE := Color("6a34c4")
const BRIGHT := Color("c890ff")
const ARM := preload("res://assets/effects/fx_pool_arm.png")
const HAND := preload("res://assets/effects/fx_small_hand.png")
const FOLK := preload("res://assets/effects/fx_shadow_folk.png")
const BOATS := preload("res://assets/effects/fx_dead_boats.png")
const SLEEP := preload("res://assets/effects/fx_sleepers.png")
const FOLK_SIZE := Vector2(49, 60)


static func you(n: Node) -> Player:
	return n.get_tree().get_first_node_in_group("player")


static func flat(v: Vector2) -> Vector2:
	return Vector2(v.x, v.y / PixelShapes.GROUND)


static func add(parent: Node, n: Node2D, at: Vector2) -> Node2D:
	n.position = at.round()
	n.add_to_group("projectiles")
	parent.add_child(n)
	if n is DeadBoat or n is Walker:
		Settings.glide(n)
	return n


## Black that lies on the ground with a restless edge, from pixels of two.
static func black(ci: CanvasItem, at: Vector2, r: float, t: float, edge := EDGE, alpha := 1.0, seed_ := 0.0) -> void:
	if r < 3.0:
		return
	var ry := r * PixelShapes.GROUND
	var y := -roundf(ry / 2.0) * 2.0
	while y <= ry:
		for side: float in [-1.0, 1.0]:
			var a := asin(clampf(y / ry, -1.0, 1.0))
			var b := a if side > 0.0 else PI - a
			var wave := 1.0 + 0.05 * sin(b * 7.0 + t * 3.0 + seed_) + 0.035 * sin(b * 13.0 - t * 4.0 + seed_ * 2.0)
			var k := y / (ry + 1.0)
			var w := roundf(r * wave * sqrt(1.0 - k * k) / 2.0) * 2.0
			var x := at.x if side > 0.0 else at.x - w
			ci.draw_rect(Rect2(x, at.y + y, w, 2), Color(BLACK, alpha))
			var e := 2.0 + (4.0 if absf(k) > 0.86 else 0.0)
			ci.draw_rect(Rect2(at.x + (w - e if side > 0.0 else -w), at.y + y, e, 2), Color(edge, alpha))
		y += 2.0


static func hand(ci: CanvasItem, at: Vector2, kind: int, t: float, up := 1.0) -> void:
	var h := roundf(28.0 * clampf(up, 0.0, 1.0))
	if h > 1.0:
		ci.draw_texture_rect_region(HAND, Rect2(at.x - 26.0, at.y - h * 2.0, 52, h * 2.0), Rect2(int(t * 8.0 + kind) % 6 * 26, kind % 4 * 28, 26, h))


## Lies under everybody. The thing that owns it draws what stands up in it.
class Floor extends Node2D:
	var r := 0.0
	var t := 0.0
	var edge := DeadFx.EDGE
	var ring := 0.0      # radius of a warning ring, 0 = none
	var alpha := 1.0

	func _init() -> void:
		z_index = -1

	func _process(delta: float) -> void:
		t += delta
		queue_redraw()

	func _draw() -> void:
		DeadFx.black(self, Vector2.ZERO, r, t, edge, alpha, position.x)
		if ring > 0.0:
			PixelShapes.ring(self, Vector2.ZERO, ring, Color(DeadFx.BRIGHT, 0.55 + 0.45 * sin(t * 18.0)), 2.0)


# --- one arm out of the black ---------------------------------------------------------------

class PoolArm extends Node2D:
	const R := 33.0
	const UP := 0.70
	var wait := 0.85
	var damage := 15.0
	var kind := 0
	var t := 0.0
	var hit := false
	var ground := Floor.new()

	static func grow(parent: Node, at: Vector2, p_wait := 0.85, p_damage := 15.0) -> void:
		var a := PoolArm.new()
		a.wait = p_wait
		a.damage = p_damage
		a.kind = randi() % 3
		a.add_child(a.ground)
		DeadFx.add(parent, a, at)

	func _physics_process(delta: float) -> void:
		t += delta
		ground.r = R * clampf(t / (wait * 0.6), 0.0, 1.0) * clampf((wait + UP + 0.25 - t) / 0.25, 0.0, 1.0)
		ground.edge = DeadFx.BRIGHT if t < wait and int(t * 14.0) % 2 else DeadFx.EDGE
		ground.ring = R + 4.0 if t > wait * 0.3 and t < wait else 0.0
		if t >= wait and t - delta < wait:
			Audio.play("dig", 0.15)
			Burst.spawn(get_parent(), position, Color("8a5ad0"), 8, 90.0, true)
		if not hit and t > wait + 0.05 and t < wait + 0.45:
			var p := DeadFx.you(self)
			if p:
				var d := p.global_position - global_position
				if DeadFx.flat(d).length() < R + 4.0:
					hit = p.take_hit(damage, d.normalized() * 130.0)
		if t > wait + UP + 0.25:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		if t < wait or t > wait + UP:
			return
		var f := mini(14, int((t - wait) / UP * 15.0))
		draw_texture_rect_region(DeadFx.ARM, Rect2(-64, -156, 128, 160), Rect2(f * 64, kind * 80, 64, 80))


# --- a boat, thrown along a road ---------------------------------------------------------------

class DeadBoat extends Node2D:
	const HALF := 31.0
	var dir := Vector2.RIGHT
	var speed := 400.0
	var high := 150.0
	var gone := 0.0
	var far := 640.0
	var damage := 20.0
	var hit := false
	var t := 0.0

	static func throw(parent: Node, at: Vector2, p_dir: Vector2, p_high: float, p_far := 640.0, p_speed := 400.0) -> void:
		var b := DeadBoat.new()
		b.dir = p_dir
		b.high = p_high
		b.far = p_far
		b.speed = p_speed
		DeadFx.add(parent, b, at)

	func _physics_process(delta: float) -> void:
		t += delta
		var before := high
		high = maxf(0.0, high - delta * (260.0 + t * 900.0))
		if high == 0.0 and before > 0.0:
			Audio.play("slam", 0.1)
			_splash(16)
		position += dir * speed * delta
		gone += speed * delta
		if high < 30.0 and int(t * 60.0) % 4 == 0:
			Burst.spawn(get_parent(), position - dir * 40.0, Color("5a3aa0"), 3, 60.0, true)
		var p := DeadFx.you(self)
		if p and not hit and high < 46.0:
			var d := p.global_position - global_position
			if absf(d.cross(dir)) < HALF and absf(d.dot(dir)) < 50.0:
				hit = p.take_hit(damage, dir * 260.0)
		if gone > far:
			Audio.play("hit_heavy", 0.1)
			_splash(30)
			queue_free()
		queue_redraw()

	func _splash(n: int) -> void:
		for c: Color in [Color("78605f"), Color("5b464c"), Color("a39bb1")]:
			Burst.spawn(get_parent(), position + Vector2(0, -16), c, n / 3, 150.0, true)

	func _draw() -> void:
		PixelShapes.shadow(self, Vector2.ZERO, 46.0, 0.4)
		var y := -high + roundf(sin(t * 16.0) * 2.0) * (1.0 if high < 1.0 else 0.0)
		draw_set_transform(Vector2(0, y - 40.0), snappedf(sin(t * 11.0) * 0.12 + (high / 150.0) * -0.5 * signf(dir.x), 0.06), Vector2(1.0 if dir.x > 0.0 else -1.0, 1.0))
		draw_texture_rect_region(DeadFx.BOATS, Rect2(-65, -62, 130, 110), Rect2(0, 0, 65, 55))


# --- the place where he comes up again -----------------------------------------------------------

class Mouth extends Node2D:
	const R := 94.0
	var t := 0.0
	var sure := false
	var closing := -1.0
	var ground := Floor.new()

	static func open(parent: Node, at: Vector2) -> Mouth:
		var m := Mouth.new()
		m.add_child(m.ground)
		DeadFx.add(parent, m, at)
		return m

	func _physics_process(delta: float) -> void:
		t += delta
		if closing >= 0.0:
			closing += delta
			if closing > 0.5:
				queue_free()
		ground.r = R * clampf(t / 0.45, 0.0, 1.0) * (1.0 - clampf(closing / 0.5, 0.0, 1.0))
		ground.edge = DeadFx.BRIGHT if sure else DeadFx.EDGE
		ground.ring = R + 5.0 if closing < 0.0 and t > 0.3 else 0.0
		queue_redraw()

	func _draw() -> void:
		if closing >= 0.0:
			return
		for i in 7:
			var a := TAU * i / 7.0 + 0.3
			DeadFx.hand(self, Vector2(cos(a) * R * 0.62, sin(a) * R * 0.62 * PixelShapes.GROUND + 6.0).round(), i, t, clampf((t - 0.25 - i * 0.05) / 0.25, 0.0, 1.0))


# --- the light of his lantern ----------------------------------------------------------------------

class Beam extends Node2D:
	const LONG := 470.0
	const HALF := 0.27
	var way := 0.0
	var power := 0.0
	var from := Vector2.ZERO      # where the lantern hangs, seen from the floor below it

	func _init() -> void:
		z_index = -1
		add_to_group("projectiles")

	func has(at: Vector2) -> bool:
		var d := DeadFx.flat(at - global_position)
		return d.length() < LONG and absf(angle_difference(d.angle(), way)) < HALF

	func _process(_delta: float) -> void:
		queue_redraw()

	func _draw() -> void:
		if power <= 0.0:
			return
		var a := Vector2(cos(way - HALF), sin(way - HALF) * PixelShapes.GROUND) * LONG
		var b := Vector2(cos(way + HALF), sin(way + HALF) * PixelShapes.GROUND) * LONG
		for k: float in [1.0, 0.72, 0.44]:
			var pts := Geometry2D.convex_hull(PackedVector2Array([from, from + Vector2(4, 0), a * k, (a + b) * 0.5 * k * 1.07, b * k]))
			pts.remove_at(pts.size() - 1)
			draw_colored_polygon(pts, Color(0.62, 0.36, 1.0, 0.13 * power))


## Somebody who stands up in the light, or in the black of the staff. Out of the light he walks to you; one blow and he lies down again.
class Walker extends Node2D:
	var kind := 0
	var speed := 84.0
	var life := 5.4
	var damage := 11.0
	var radius := 12.0
	var t := 0.0
	var off := -1.0
	var left := false
	var ground := Floor.new()

	static func rise(parent: Node, at: Vector2, p_speed := 84.0) -> void:
		var w := Walker.new()
		w.kind = randi() % 6
		w.speed = p_speed * randf_range(0.88, 1.1)
		w.add_child(w.ground)
		DeadFx.add(parent, w, at)
		w.add_to_group("hittable")

	func take_hit(_amount: float, knock := Vector2.ZERO) -> bool:
		if off >= 0.0 or t < 0.3:
			return false
		_go()
		position += knock.normalized() * 6.0
		return true

	func _go() -> void:
		off = 0.0
		remove_from_group("hittable")
		Audio.play("souls", 0.2)
		Burst.spawn(get_parent(), position + Vector2(0, -26), Color("9a6cf0"), 16, 90.0, true)

	func _physics_process(delta: float) -> void:
		t += delta
		ground.r = 17.0 * clampf(t / 0.3, 0.0, 1.0) * clampf((1.3 - t) / 0.4, 0.0, 1.0)
		if off >= 0.0:
			off += delta
			modulate.a = 1.0 - off / 0.3
			if off > 0.3:
				queue_free()
		elif t > life:
			_go()
		elif t > 0.85:
			var p := DeadFx.you(self)
			if p:
				var to := p.global_position - global_position
				left = to.x < 0.0
				if to.length() > 8.0:
					position += to.normalized() * speed * delta
				if DeadFx.flat(to).length() < 17.0 and t > 1.0 and p.state != Player.State.DOWN:
					p.take_hit(damage, to.normalized() * 90.0)
					_go()
		queue_redraw()

	func _draw() -> void:
		var f := int(t / 0.85 * 4.0) if t < 0.85 else 4 + int(t * 9.0) % 6
		var s := DeadFx.FOLK_SIZE
		if t > 1.0:
			PixelShapes.shadow(self, Vector2(0, -1), 11.0)
		draw_set_transform(Vector2.ZERO, 0.0, Vector2(-1.0 if left else 1.0, 1.0))
		draw_texture_rect_region(DeadFx.FOLK, Rect2(-24, -58, s.x, s.y), Rect2(f * s.x, kind * s.y, s.x, s.y))
