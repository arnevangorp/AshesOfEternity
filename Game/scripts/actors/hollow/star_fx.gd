class_name StarFx
## Everything that Vorath throws, draws and lets fall. All of it shows itself before it hurts, and all of it can be left by running.
## One small class for each: Cut (a line that stays in the air), Chart (a constellation), Halo (a ring with a gap), Sickle (thrown light), Seekers, Fall, Drift, Planets, Sun, Double, Shell.

const PALE := Color("f8e6ff")
const VIOLET := Color("b070ee")
const DEEP := Color("5a26a8")
const STAR := preload("res://assets/effects/fx_star.png")


static func you(n: Node) -> Player:
	return n.get_tree().get_first_node_in_group("player")


static func flat(v: Vector2) -> Vector2:
	return Vector2(v.x, v.y / PixelShapes.GROUND)


static func add(parent: Node, n: Node2D, at: Vector2) -> Node2D:
	n.position = at.round()
	n.add_to_group("projectiles")
	parent.add_child(n)
	return n


## A line of pixels.
static func line(ci: CanvasItem, a: Vector2, b: Vector2, w: float, c: Color, gap := 0) -> void:
	var n := maxi(1, int(a.distance_to(b) / 4.0))
	for i in n + 1:
		if gap > 0 and (i / gap) % 2:
			continue
		var p := a.lerp(b, float(i) / n).round()
		ci.draw_rect(Rect2(p - Vector2(w, w) / 2.0, Vector2(maxf(2.0, w), maxf(2.0, w))), c)


static func spark(ci: CanvasItem, p: Vector2, l: float, c: Color) -> void:
	p = p.round()
	ci.draw_rect(Rect2(p - Vector2(l, 1), Vector2(l * 2.0, 2)), c)
	ci.draw_rect(Rect2(p - Vector2(1, l), Vector2(2, l * 2.0)), c)
	ci.draw_rect(Rect2(p - Vector2(2, 2), Vector2(4, 4)), Color.WHITE * Color(1, 1, 1, c.a))


# --- a cut that stays in the air -------------------------------------------------------

class Cut extends Node2D:
	var to := Vector2(200, 0)
	var wait := 0.95
	var damage := 18.0
	var half := 17.0
	var t := 0.0
	var hit := false

	static func leave(parent: Node, a: Vector2, b: Vector2, p_wait := 0.95, p_damage := 18.0) -> void:
		var c := Cut.new()
		c.to = b - a
		c.wait = p_wait
		c.damage = p_damage
		StarFx.add(parent, c, a)

	func _physics_process(delta: float) -> void:
		t += delta
		if t >= wait and t < wait + 0.14 and not hit:
			if t - delta < wait:
				Audio.play("hit_heavy", 0.1)
				for i in 6:
					Burst.spawn(get_parent(), position + to * (i + 0.5) / 6.0, StarFx.VIOLET, 5, 90.0, true)
			var p := StarFx.you(self)
			if p:
				var near := Geometry2D.get_closest_point_to_segment(p.global_position, global_position, global_position + to)
				if StarFx.flat(p.global_position - near).length() < half + 5.0:
					hit = p.take_hit(damage, (p.global_position - near).normalized() * 170.0)
		if t > wait + 0.3:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		if t < wait:
			var k := t / wait
			StarFx.line(self, Vector2.ZERO, to, 2.0, Color(StarFx.PALE, 0.7 + 0.3 * k))
			if int(t * 20.0) % 2 or k > 0.7:
				var n := to.normalized().orthogonal() * half
				StarFx.line(self, n, to + n, 2.0, Color(StarFx.VIOLET, 0.5 + 0.5 * k), 2)
				StarFx.line(self, -n, to - n, 2.0, Color(StarFx.VIOLET, 0.5 + 0.5 * k), 2)
			return
		var f := (t - wait) / 0.3
		StarFx.line(self, Vector2.ZERO, to, half * 2.0 * (1.0 - f), Color(StarFx.DEEP, 0.75))
		StarFx.line(self, Vector2.ZERO, to, half * 1.2 * (1.0 - f), Color(StarFx.VIOLET, 0.9))
		StarFx.line(self, Vector2.ZERO, to, half * 0.5 * (1.0 - f), StarFx.PALE)


# --- a constellation: stars on the floor, lines between them, then all of it burns -------

class Chart extends Node2D:
	var stars: Array[Vector2] = []
	var links: Array = []
	var wait := 1.35
	var t := 0.0
	var hit := false

	static func draw_one(parent: Node, area: Rect2, near: Vector2, count: int, p_wait := 1.35) -> void:
		var c := Chart.new()
		c.wait = p_wait
		var tries := 0
		while c.stars.size() < count and tries < 260:
			tries += 1
			var p := area.position + Vector2(randf(), randf()) * area.size
			if c.stars.size() < 3:      # some of them always around you
				p = near + Vector2.from_angle(randf() * TAU) * randf_range(46.0, 120.0) * Vector2(1.0, 0.7)
			if area.has_point(p) and c.stars.all(func(q: Vector2) -> bool: return StarFx.flat(q - p).length() > 104.0):
				c.stars.append(p.round())
		for i in c.stars.size():
			var best := -1
			for j in i:
				if best < 0 or c.stars[j].distance_to(c.stars[i]) < c.stars[best].distance_to(c.stars[i]):
					best = j
			if best >= 0:
				c.links.append([best, i])
		StarFx.add(parent, c, Vector2.ZERO)

	func _physics_process(delta: float) -> void:
		t += delta
		if t >= wait and t - delta < wait:
			Audio.play("beam", 0.05)
			Audio.play("slam", 0.1)
			for s in stars:
				Burst.spawn(get_parent(), s, StarFx.PALE, 6, 90.0, true)
		if t >= wait and t < wait + 0.24 and not hit:
			var p := StarFx.you(self)
			if p:
				var at: Vector2 = p.global_position - global_position
				var burns := stars.any(func(s: Vector2) -> bool: return StarFx.flat(at - s).length() < 31.0)
				for l: Array in links:
					burns = burns or StarFx.flat(at - Geometry2D.get_closest_point_to_segment(at, stars[l[0]], stars[l[1]])).length() < 15.0
				if burns:
					hit = p.take_hit(20.0, Vector2.from_angle(randf() * TAU) * 60.0)
		if t > wait + 0.42:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		var k := clampf(t / wait, 0.0, 1.0)
		if t < wait:
			for i in links.size():
				if k * links.size() * 1.6 > i:
					StarFx.line(self, stars[links[i][0]], stars[links[i][1]], 2.0, Color(StarFx.VIOLET.lightened(0.2), 0.6 + 0.4 * k), 3 if k < 0.6 else 0)
			for s in stars:
				PixelShapes.ring(self, s, 26.0, Color(StarFx.VIOLET, 0.35 + 0.5 * k), 2.0)
				StarFx.spark(self, s, 7.0 + 3.0 * sin(t * 9.0 + s.x), StarFx.PALE)
			return
		var f := (t - wait) / 0.42
		for l: Array in links:
			StarFx.line(self, stars[l[0]], stars[l[1]], 20.0 * (1.0 - f), Color(StarFx.DEEP, 0.7))
			StarFx.line(self, stars[l[0]], stars[l[1]], 8.0 * (1.0 - f), StarFx.PALE)
		for s in stars:
			for b: Array in [[24.0, StarFx.DEEP, 0.55], [15.0, StarFx.VIOLET, 0.8], [7.0, StarFx.PALE, 1.0]]:
				var w := roundf(b[0] * (1.0 - f))
				draw_rect(Rect2(s.x - w, s.y - 230.0, w * 2.0, 230.0), Color(b[1], b[2]))


# --- a ring that rolls outward, with a gap marked by two bright stars --------------------

class Halo extends Node2D:
	var gap := 0.0
	var turn := 0.0
	var speed := 165.0
	var open := 0.62
	var r := 26.0
	var hit := false
	var reach := 640.0

	static func send(parent: Node, at: Vector2, p_gap: float, p_speed := 165.0, p_turn := 0.0) -> void:
		var h := Halo.new()
		h.gap = p_gap
		h.speed = p_speed
		h.turn = p_turn
		h.z_index = -1
		StarFx.add(parent, h, at)
		Audio.play("shrine", 0.1)

	func _physics_process(delta: float) -> void:
		r += speed * delta
		gap += turn * delta
		var p := StarFx.you(self)
		if p and not hit and r < reach - 60.0:
			var d := StarFx.flat(p.global_position - global_position)
			if absf(d.length() - r) < 7.0 and absf(angle_difference(d.angle(), gap)) > open:
				hit = p.take_hit(17.0, d.normalized() * 130.0)
		if r > reach:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		var a := clampf((reach - r) / 160.0, 0.0, 1.0)
		var n := int(r * 1.5)
		for i in n:
			var w := TAU * i / n
			if absf(angle_difference(w, gap)) < open:
				continue
			var q := Vector2(cos(w) * r, sin(w) * r * PixelShapes.GROUND).round()
			draw_rect(Rect2(q - Vector2(4, 5), Vector2(8, 10)), Color(StarFx.DEEP, 0.7 * a))
			draw_rect(Rect2(q - Vector2(2, 3), Vector2(4, 6)), Color(StarFx.VIOLET.lightened(0.3), a) if i % 9 else Color(1, 1, 1, a))
		for s: float in [-open, open]:
			StarFx.spark(self, Vector2(cos(gap + s) * r, sin(gap + s) * r * PixelShapes.GROUND), 10.0, Color(1.0, 0.94, 0.8, a))


# --- light that flies off his sword ----------------------------------------------------

class Sickle extends Node2D:
	var dir := Vector2.RIGHT
	var speed := 285.0
	var half := 52.0
	var t := 0.0
	var hit := false

	static func throw(parent: Node, at: Vector2, p_dir: Vector2, p_half := 52.0, p_speed := 285.0) -> void:
		var s := Sickle.new()
		s.dir = p_dir.normalized()
		s.half = p_half
		s.speed = p_speed
		StarFx.add(parent, s, at)
		Audio.play("swing", 0.15)

	func _physics_process(delta: float) -> void:
		t += delta
		position += dir * speed * delta
		var p := StarFx.you(self)
		if p and not hit:
			var d := p.global_position - global_position
			var side := d.cross(dir)
			var bow := -18.0 * pow(side / half, 2.0)
			if absf(side) < half + 4.0 and absf(d.dot(dir) - bow) < 13.0:
				hit = p.take_hit(18.0, dir * 170.0)
		if t > 2.6:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		var a := clampf((2.6 - t) * 3.0, 0.0, 1.0)
		var side := dir.orthogonal()
		for i in range(-13, 14):
			var u := i / 13.0
			var at := side * u * half - dir * 18.0 * u * u + Vector2(0, -16)
			var w := 13.0 * (1.0 - u * u) + 2.0
			StarFx.line(self, at - dir * w * 1.3, at, 6.0, Color(StarFx.DEEP, 0.6 * a))
			StarFx.line(self, at - dir * w * 0.7, at, 4.0, Color(StarFx.VIOLET, 0.9 * a))
			draw_rect(Rect2((at - Vector2(2, 2)).round(), Vector2(4, 4)), Color(StarFx.PALE, a))
			draw_rect(Rect2((side * u * half - dir * 18.0 * u * u - Vector2(2, 1)).round(), Vector2(5, 3)), Color(0.02, 0.0, 0.08, 0.4 * a))


# --- stars that circle him and come at you one after the other --------------------------

class Seekers extends Node2D:
	var who: Enemy
	var left: Array = []       # [angle, state 0 waits 1 aims 2 flies, time, position, direction]
	var beat := 0.42
	var t := 0.0
	var damage := 13.0

	static func call_up(parent: Node, p_who: Enemy, count: int, p_beat := 0.42) -> void:
		var s := Seekers.new()
		s.who = p_who
		s.beat = p_beat
		for i in count:
			s.left.append([TAU * i / count, 0, 0.0, Vector2.ZERO, Vector2.RIGHT])
		StarFx.add(parent, s, Vector2.ZERO)
		Audio.play("gather", 0.05)

	func _physics_process(delta: float) -> void:
		t += delta
		var p := StarFx.you(self)
		if not is_instance_valid(who) or p == null or (who.state == Enemy.State.DOWN):
			queue_free()
			return
		for i in left.size():
			var s: Array = left[i]
			s[2] += delta
			match s[1]:
				0:
					s[0] += delta * 2.2
					s[3] = who.position + Vector2(cos(s[0]) * 92.0, sin(s[0]) * 40.0 - 90.0) * minf(1.0, t * 2.0)
					if t > 0.9 + i * beat:
						s[1] = 1
						s[2] = 0.0
						Audio.play("ui_move", 0.2)
				1:
					if s[2] < 0.36:
						s[4] = (p.position + p.velocity * 0.12 + Vector2(0, -14) - s[3]).normalized()
					if s[2] > 0.58:
						s[1] = 2
						Audio.play("shoot", 0.2)
				2:
					s[3] += s[4] * 520.0 * delta
					if (p.position + Vector2(0, -14)).distance_to(s[3]) < 15.0 and p.take_hit(damage, s[4] * 110.0):
						s[2] = 99.0
		left = left.filter(func(s: Array) -> bool: return s[1] < 2 or s[2] < 2.2)
		if left.is_empty():
			queue_free()
		queue_redraw()

	func _draw() -> void:
		for s: Array in left:
			if s[1] == 1:
				StarFx.line(self, s[3], s[3] + s[4] * 460.0, 2.0, Color(StarFx.VIOLET, 0.35 if s[2] < 0.36 else 0.9), 3 if s[2] < 0.36 else 0)
			if s[1] == 2:
				StarFx.line(self, s[3] - s[4] * 46.0, s[3], 4.0, Color(StarFx.VIOLET, 0.7))
			StarFx.spark(self, s[3], 10.0 if s[1] else 7.0, StarFx.PALE)


# --- stars that fall on a mark ------------------------------------------------------------

class Fall extends Node2D:
	const DROP := 0.42
	var wait := 0.95
	var damage := 18.0
	var radius := 36.0
	var t := 0.0
	var down := false

	static func drop(parent: Node, at: Vector2, p_wait := 0.95, p_radius := 36.0, p_damage := 18.0) -> void:
		var f := Fall.new()
		f.wait = p_wait
		f.radius = p_radius
		f.damage = p_damage
		StarFx.add(parent, f, at)

	func _physics_process(delta: float) -> void:
		t += delta
		if not down and t >= wait:
			down = true
			Audio.play("hit_heavy", 0.2)
			Burst.spawn(get_parent(), position, Color("e6ccff"), 16, 130.0)
			var p := StarFx.you(self)
			if p:
				p.shake(2.5)
				if StarFx.flat(p.global_position - global_position).length() < radius + 5.0:
					p.take_hit(damage, (p.global_position - global_position).normalized() * 120.0)
		if t > wait + 0.4:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		if not down:
			var k := clampf(t / wait, 0.0, 1.0)
			PixelShapes.disc(self, Vector2.ZERO, radius * k, Color(0.72, 0.5, 1.0, 0.2))
			PixelShapes.ring(self, Vector2.ZERO, radius, Color(0.86, 0.72, 1.0, 0.45 + 0.45 * k), 2.0)
			var left := wait - t
			if left < DROP:
				draw_texture_rect_region(StarFx.STAR, Rect2(Vector2(-24, -132.0 - left / DROP * 420.0).round(), Vector2(48, 144)), Rect2(int(t * 16.0) % 4 * 24, 0, 24, 72))
			return
		var f := (t - wait) / 0.4
		PixelShapes.ring(self, Vector2.ZERO, radius * (0.6 + 0.7 * f), Color(0.95, 0.88, 1.0, 1.0 - f), 3.0)
		PixelShapes.ring(self, Vector2.ZERO, radius * (0.4 + 0.5 * f), Color(0.7, 0.5, 1.0, 1.0 - f), 2.0)
		var w := roundf(radius * 0.5 * (1.0 - f))
		draw_rect(Rect2(-w, -170, w * 2.0, 170), Color(0.7, 0.5, 1.0, 0.4 * (1.0 - f)))


# --- everything slides to one side --------------------------------------------------------

class Drift extends Node2D:
	const ROWS := 9
	var area := Rect2()
	var way := Vector2.RIGHT
	var life := 4.4
	var t := 0.0
	var lanes: Array = []       # [row, start time, hit]
	var bits: Array = []

	static func blow(parent: Node, p_area: Rect2, p_way: Vector2, count := 9) -> void:
		var d := Drift.new()
		d.area = p_area
		d.way = p_way
		var rows := range(ROWS)
		var last := -1
		for i in count:
			var r: int = rows.pick_random()
			while r == last:
				r = rows.pick_random()
			last = r
			d.lanes.append([r, 0.6 + i * 0.36, false])
			if i % 2:
				d.lanes.append([(r + 3 + randi() % 3) % ROWS, 0.6 + i * 0.36, false])
		for i in 60:
			d.bits.append(p_area.position + Vector2(randf(), randf()) * p_area.size)
		StarFx.add(parent, d, Vector2.ZERO)
		Audio.play("hole", 0.0)

	func _y(row: int) -> float:
		return area.position.y + (row + 0.5) * area.size.y / ROWS

	func _physics_process(delta: float) -> void:
		t += delta
		var full := clampf(t / 0.6, 0.0, 1.0) * clampf((life - t) / 0.4, 0.0, 1.0)
		var p := StarFx.you(self)
		if p and p.state != Player.State.DOWN:
			p.move_and_collide(way * 96.0 * full * delta)
			for l: Array in lanes:
				var x := _x(l)
				if not l[2] and t > l[1] + 0.62 and absf(p.position.x - x) < 26.0 and absf(p.position.y - _y(l[0])) < 15.0:
					l[2] = p.take_hit(16.0, way * 150.0)
		for i in bits.size():
			bits[i] += way * 230.0 * full * delta
			if not area.has_point(bits[i]):
				bits[i] = Vector2(area.position.x if way.x > 0.0 else area.end.x, area.position.y + randf() * area.size.y)
		if t > life + 1.4:
			queue_free()
		queue_redraw()

	func _x(l: Array) -> float:
		var k: float = (t - l[1] - 0.62) * 470.0
		return area.position.x + k if way.x > 0.0 else area.end.x - k

	func _draw() -> void:
		var full := clampf(t / 0.6, 0.0, 1.0) * clampf((life - t) / 0.4, 0.0, 1.0)
		for b: Vector2 in bits:
			draw_rect(Rect2(b.round(), Vector2(18, 2)), Color(StarFx.VIOLET, 0.4 * full))
		for l: Array in lanes:
			var k: float = t - l[1]
			if k > 0.0 and k < 0.62:
				StarFx.line(self, Vector2(area.position.x, _y(l[0])), Vector2(area.end.x, _y(l[0])), 2.0, Color(StarFx.VIOLET, 0.8 if k > 0.35 else 0.45), 3)
			elif k >= 0.62 and k < 2.9:
				var at := Vector2(_x(l), _y(l[0]))
				if area.grow(30.0).has_point(at):
					StarFx.line(self, at - way * 60.0 + Vector2(0, -8), at + Vector2(0, -8), 6.0, Color(StarFx.DEEP, 0.8))
					StarFx.line(self, at - way * 36.0 + Vector2(0, -8), at + Vector2(0, -8), 4.0, Color(StarFx.VIOLET, 0.9))
					StarFx.spark(self, at + Vector2(0, -8), 13.0, StarFx.PALE)


# --- stones as big as houses, on a string around him ---------------------------------------

class Planets extends Node2D:
	const COLORS := [Color("9a78dc"), Color("5ec0c8"), Color("d87aaa"), Color("7a78d8"), Color("b058e8"), Color("6eb0dc"), Color("e0b07c")]
	const LIFE := 9.0
	var who: Enemy
	var t := 0.0
	var spin := 1.0
	var tilt := randf() * TAU

	static func turn(parent: Node, p_who: Enemy) -> void:
		var o := Planets.new()
		o.who = p_who
		o.spin = 1.0 if randf() < 0.5 else -1.0
		StarFx.add(parent, o, p_who.position)
		Audio.play("gather")

	## Two rings: seven on the inside one with a gap, six far out that turn the other way.
	func spots() -> Array:
		var L := []
		var grow := clampf((t - 1.1) / 1.4, 0.0, 1.0) * clampf((LIFE - t) / 0.7, 0.0, 1.0)
		var r1 := (120.0 + 46.0 * sin(t * 0.9)) * (0.35 + 0.65 * grow)
		var r2 := (300.0 + 70.0 * sin(t * 0.7 + 1.4)) * (0.35 + 0.65 * grow)
		for i in 5:
			L.append([Vector2.from_angle(tilt + spin * t * 1.15 + i * TAU / 6.0) * r1, 15.0 + (i % 3) * 3.0, i])
		for i in 7:
			L.append([Vector2.from_angle(-tilt - spin * t * 0.62 + i * TAU / 8.0) * r2, 18.0 + (i % 4) * 3.0, i + 3])
		return L

	func _physics_process(delta: float) -> void:
		t += delta
		if is_instance_valid(who):
			position = who.position
		var p := StarFx.you(self)
		if p and t > 1.5 and t < LIFE - 0.4:
			for s: Array in spots():
				var d: Vector2 = StarFx.flat(p.global_position - global_position) - s[0]
				if d.length() < s[1] + 9.0:
					p.take_hit(19.0, d.normalized() * 220.0)
		if t > LIFE or not is_instance_valid(who) or who.state == Enemy.State.DOWN:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		var a := clampf(t / 1.1, 0.0, 1.0) * clampf((LIFE - t) / 0.6, 0.0, 1.0)
		var L := spots()
		for r: float in [(L[0][0] as Vector2).length(), (L[5][0] as Vector2).length()]:
			PixelShapes.ring(self, Vector2.ZERO, r, Color(StarFx.VIOLET, 0.35 * a), 2.0)
		L.sort_custom(func(x: Array, y: Array) -> bool: return x[0].y < y[0].y)
		for s: Array in L:
			var at := Vector2(s[0].x, s[0].y * PixelShapes.GROUND)
			var c: Color = COLORS[s[2] % COLORS.size()]
			PixelShapes.disc(self, at, s[1], Color(0.02, 0.0, 0.08, 0.5 * a), 0.4)
			at += Vector2(0, -s[1] * 0.8 - 6.0)
			for b: Array in [[1.0, 0.45, Vector2.ZERO], [0.84, 0.75, Vector2(-1, -1)], [0.58, 1.0, Vector2(-3, -3)], [0.26, 1.3, Vector2(-5, -5)]]:
				PixelShapes.disc(self, at + b[2], s[1] * b[0], Color(c.r * b[1], c.g * b[1], c.b * b[1], a), 1.0)
			PixelShapes.ring(self, at, s[1] * 1.5, Color(c.lightened(0.3), 0.7 * a), 2.0, 0.3)


# --- the black sun: hide behind a stone ---------------------------------------------------

class Sun extends Node2D:
	const WARN := 2.7
	const BURN := 1.15
	const STONE := preload("res://assets/environment/hollowstar/stone.png")
	var stones: Array[Vector2] = []
	var t := 0.0
	var hit := false
	var high := Vector2(0, -150)

	static func rise(parent: Node, at: Vector2, p_stones: Array[Vector2]) -> void:
		var s := Sun.new()
		s.stones = p_stones
		StarFx.add(parent, s, at)
		Audio.play("gather", 0.0)

	## Where the light does not come: a wedge behind every stone, seen from under the sun.
	func dark_at(p: Vector2) -> bool:
		for s in stones:
			var way := s.normalized()
			var along := p.dot(way) - s.length()
			if along > -6.0 and along < 150.0 and absf(p.cross(way)) < 27.0 + along * 0.12:
				return true
		return false

	func _physics_process(delta: float) -> void:
		t += delta
		if t >= WARN and t - delta < WARN:
			Audio.play("beam", 0.0)
			Audio.play("slam", 0.0)
			var p0 := StarFx.you(self)
			if p0:
				p0.shake(9.0)
		if t > WARN and t < WARN + BURN and not hit:
			var p := StarFx.you(self)
			if p and not dark_at(p.global_position - global_position):
				hit = p.take_hit(46.0, (p.global_position - global_position).normalized() * 200.0)
		if t > WARN + BURN + 0.8:
			queue_free()
		queue_redraw()

	func _ray(a: float, from: float, to: float, c: Color) -> void:
		var w := TAU / 180.0
		draw_colored_polygon(PackedVector2Array([Vector2.from_angle(a - w) * from, Vector2.from_angle(a + w) * from, Vector2.from_angle(a + w) * to, Vector2.from_angle(a - w) * to]), c)

	func _draw() -> void:
		var up := clampf(t / 0.7, 0.0, 1.0) * clampf((WARN + BURN + 0.8 - t) / 0.4, 0.0, 1.0)
		var burn := clampf((t - WARN) / 0.12, 0.0, 1.0) * clampf((WARN + BURN - t) / 0.25, 0.0, 1.0)
		if burn > 0.0:
			for i in 90:
				var a := TAU * (i + 0.5) / 90.0
				var way := Vector2(cos(a), sin(a))
				var c := Color(StarFx.VIOLET.lightened(0.25), (0.62 if (i + int(t * 16.0)) % 2 else 0.44) * burn)
				var shut := 0.0
				for s in stones:
					if way.dot(s) > 0.0 and absf(way.cross(s)) < 27.0:
						shut = s.length()
				if shut > 0.0:
					_ray(a, 20.0, shut, c)
					_ray(a, shut + 150.0, 900.0, c)
				else:
					_ray(a, 20.0, 900.0, c)
		for s in stones:
			var way := s.normalized()
			var side := way.orthogonal()
			for k in 25:      # the shadow you have to stand in
				var at := s + way * k * 6.0
				var w := 27.0 + k * 6.0 * 0.12
				StarFx.line(self, at - side * w, at + side * w, 6.0, Color(0.03, 0.0, 0.10, 0.62 * up))
			var on := 1.0 if t > 1.2 or int(t * 10.0) % 2 else 0.4
			var edge := Color(1.1, 2.1, 2.0, 0.9 * up * on)
			StarFx.line(self, s + side * 27.0, s + side * 45.0 + way * 150.0, 3.0, edge, 2)
			StarFx.line(self, s - side * 27.0, s - side * 45.0 + way * 150.0, 3.0, edge, 2)
			PixelShapes.ring(self, s + way * 62.0, 20.0, edge, 2.0)
			var top := s + Vector2(0, 8.0 + roundf(sin(t * 2.0 + s.x)) * 2.0)
			draw_texture_rect(STONE, Rect2((top - Vector2(STONE.get_width(), STONE.get_height() * 2.0)).round(), STONE.get_size() * 2.0), false, Color(1.5, 1.4, 1.6, up))
		var r := 34.0 * up + 2.0 * sin(t * 7.0)
		for b: Array in [[r + 16.0, Color(StarFx.DEEP, 0.4)], [r + 9.0, Color(StarFx.VIOLET, 0.7)], [r + 4.0, StarFx.PALE], [r, Color("06030f")]]:
			PixelShapes.disc(self, high, b[0], b[1], 1.0)
		if t < WARN:
			for i in 14:
				var a := TAU * i / 14.0 + t * 1.5
				var d := lerpf(150.0, r, fmod(t * 0.9 + i * 0.37, 1.0))
				draw_rect(Rect2((high + Vector2.from_angle(a) * d).round(), Vector2(4, 4)), Color(StarFx.PALE, 0.8 * up))


# --- another one of him, for one thrust ----------------------------------------------------

class Double extends Node2D:
	const LONG := 620.0
	const HALF := 27.0
	var tex: Texture2D
	var offset := Vector2.ZERO
	var dir := Vector2.RIGHT
	var wait := 1.0
	var t := 0.0
	var hit := false
	var from := Vector2.ZERO

	static func stand(parent: Node, who: Enemy, at: Vector2, p_dir: Vector2, p_wait: float) -> void:
		var d := Double.new()
		var v := who.visual
		d.tex = v.sprite_frames.get_frame_texture("lunge_side", 0)
		d.dir = p_dir.normalized()
		d.offset = Vector2(-float(v.meta.foot[0]) if d.dir.x >= 0.0 else float(v.meta.foot[0] - v.meta.frame[0]), -float(v.meta.foot[1]))
		d.wait = p_wait
		d.from = at
		StarFx.add(parent, d, at)

	func _physics_process(delta: float) -> void:
		t += delta
		if t > wait:
			if t - delta <= wait:
				Audio.play("swing", 0.1)
			position += dir * 820.0 * delta
			var p := StarFx.you(self)
			if p and not hit:
				var d := p.global_position - global_position
				if absf(d.cross(dir)) < HALF and d.dot(dir) > -40.0 and d.dot(dir) < 170.0:
					hit = p.take_hit(22.0, dir.orthogonal() * signf(d.cross(dir)) * -220.0)
			if position.distance_to(from) > LONG:
				Burst.spawn(get_parent(), position + Vector2(0, -60), StarFx.VIOLET, 20, 120.0, true)
				queue_free()
		queue_redraw()

	func _draw() -> void:
		if t < wait:
			var sure := t > wait - 0.42
			var side := dir.orthogonal() * HALF
			for q: Vector2 in [side, -side]:
				StarFx.line(self, dir * 30.0 + q, dir * LONG + q, 4.0, Color(StarFx.PALE if sure else StarFx.VIOLET, 0.9 if sure else 0.45), 0 if sure else 3)
		draw_set_transform(Vector2.ZERO, 0.0, Vector2(-2.0 if dir.x < 0.0 else 2.0, 2.0))
		var o := offset
		if dir.x < 0.0:
			o.x = -offset.x - tex.get_width()
			o.x = -(tex.get_width() + offset.x) if false else o.x
		draw_texture(tex, Vector2(-absf(o.x) if dir.x >= 0.0 else -(float(tex.get_width()) - absf(offset.x)), offset.y), Color(0.62, 0.45, 1.5, clampf(t * 2.0, 0.0, 0.62)))
		draw_set_transform(Vector2.ZERO)
