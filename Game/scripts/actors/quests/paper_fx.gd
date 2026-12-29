class_name PaperFx
## What The Reader does to you besides his own hands: wax that burns on the floor, rows of letters with a gap, lines that he reads out loud, a storm of paper around him.

const LETTERS := preload("res://assets/effects/fx_letters.png")
const SEAL := preload("res://assets/effects/fx_wax_seal.png")
const WAX := Color("c83c48")
const HOT := Color("ffd0a0")
const INK := Color("8c2440")


static func letter(ci: CanvasItem, at: Vector2, kind: int, big := 2.0, tint := Color.WHITE) -> void:
	ci.draw_texture_rect_region(LETTERS, Rect2((at - Vector2(10, 12) * big).round(), Vector2(20, 20) * big), Rect2(kind % 4 * 20, 0, 20, 20), tint)


# --- wax on the floor ------------------------------------------------------------------------

## First the mark, then the blow, then it lies there and burns for a while.
class Wax extends Node2D:
	const R := 62.0
	var wait := 0.6
	var stay := 5.0
	var t := 0.0
	var _tick := 0.0

	static func press(parent: Node, at: Vector2, p_wait: float, p_stay := 5.0) -> Wax:
		var w := Wax.new()
		w.wait = p_wait
		w.stay = p_stay
		w.z_index = -1
		DeadFx.add(parent, w, at)
		return w

	func _physics_process(delta: float) -> void:
		t += delta
		_tick -= delta
		var p := DeadFx.you(self)
		if t >= wait and p:
			var d := DeadFx.flat(p.global_position - global_position)
			if t - delta < wait:
				if d.length() < R + 14.0:
					p.take_hit(22.0, d.normalized() * 240.0)
			elif d.length() < R - 4.0 and t < wait + stay - 0.4 and t > wait + 0.6 and _tick <= 0.0:
				_tick = 0.8
				p.take_hit(8.0, Vector2.ZERO)
		if t > wait + stay:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		if t < wait:
			PixelShapes.ring(self, Vector2.ZERO, R + 14.0, Color(PaperFx.HOT if t > wait - 0.4 else PaperFx.WAX, 0.95), 4.0)
			PixelShapes.ring(self, Vector2.ZERO, (R + 14.0) * clampf(t / wait, 0.05, 1.0), Color(PaperFx.WAX, 0.6), 2.0)
			return
		var a := clampf((wait + stay - t) / 0.4, 0.0, 1.0)
		var hot := clampf(1.0 - (t - wait) / 0.5, 0.0, 1.0)
		draw_texture_rect(PaperFx.SEAL, Rect2(-63, -29, 126, 58), false, Color(1.0 + hot * 0.7, 1.0 + hot * 0.6, 1.0 + hot * 0.4, a))
		for i in 6:      # it still smokes
			var k := fmod(t * 0.8 + i * 0.17, 1.0)
			draw_rect(Rect2((Vector2(cos(i * 2.1) * 40.0, sin(i * 2.1) * 16.0 - k * 26.0)).round(), Vector2(2, 2)), Color(PaperFx.HOT, (1.0 - k) * a))


# --- rows of letters ----------------------------------------------------------------------------

## A row that crosses the room. Somewhere it has a gap: go through there.
class LetterRow extends Node2D:
	const APART := 36.0
	var dir := Vector2.DOWN
	var speed := 120.0
	var half := 420.0
	var gap := 0.0
	var wide := 62.0
	var far := 560.0
	var gone := 0.0
	var t := 0.0
	var hit := false
	var _off: Array[float] = []

	## gap = where the opening is, measured along the row from its middle
	static func send(parent: Node, at: Vector2, p_dir: Vector2, p_gap: float, p_half: float, p_far: float, p_speed := 120.0, p_wide := 62.0) -> void:
		var r := LetterRow.new()
		r.dir = p_dir
		r.gap = p_gap
		r.half = p_half
		r.far = p_far
		r.speed = p_speed
		r.wide = p_wide
		for i in int(p_half * 2.0 / APART) + 1:
			r._off.append(randf_range(-7.0, 7.0))
		DeadFx.add(parent, r, at)
		Settings.glide(r)

	func _physics_process(delta: float) -> void:
		t += delta
		if t > 0.5:      # first they hang in the air, so that you can see where the gap is
			position += dir * speed * delta
			gone += speed * delta
		var p := DeadFx.you(self)
		if p and not hit and t > 0.5:
			var d := p.global_position - global_position
			var along := d.dot(dir.orthogonal())
			if absf(d.dot(dir)) < 11.0 and absf(along) < half and absf(along - gap) > wide - 12.0:
				hit = p.take_hit(14.0, dir * 150.0)
		if gone > far:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		var side := dir.orthogonal()
		var a := clampf(t / 0.3, 0.0, 1.0) * clampf((far - gone) / 40.0, 0.0, 1.0)
		var i := 0
		var x := -half
		while x <= half:
			if absf(x - gap) > wide:
				var at := side * x + dir * _off[i % _off.size()]
				draw_rect(Rect2((at + Vector2(-9, -2)).round(), Vector2(18, 4)), Color(0.05, 0.03, 0.1, 0.35 * a))
				PaperFx.letter(self, at + Vector2(0, -14.0 + sin(t * 7.0 + i) * 3.0), i + int(t * 9.0), 2.0, Color(1, 1, 1, a))
			x += APART
			i += 1


# --- he reads out loud ---------------------------------------------------------------------------

## A line out of a letter comes over the floor from one side. Stand between two lines.
class Line extends Node2D:
	const HIGH := 15.0
	var text := ""
	var speed := 190.0
	var far := 1200.0
	var gone := 0.0
	var t := 0.0
	var hit := false
	var wait := 0.8
	var _wide := 0.0

	static func say(parent: Node, from: Vector2, p_text: String, to_right: bool, p_speed := 190.0, p_far := 1200.0, p_wait := 0.8) -> void:
		var l := Line.new()
		l.text = p_text
		l.speed = p_speed * (1.0 if to_right else -1.0)
		l.far = p_far
		l.wait = p_wait
		l._wide = UiKit.HEADING.get_string_size(p_text, HORIZONTAL_ALIGNMENT_LEFT, -1, 24).x
		DeadFx.add(parent, l, from + Vector2(-l._wide if to_right else 0.0, 0))
		Settings.glide(l)

	func _physics_process(delta: float) -> void:
		t += delta
		if t > wait:
			position.x += speed * delta
			gone += absf(speed) * delta
			var p := DeadFx.you(self)
			if p and not hit:
				var d := p.global_position - global_position
				if d.x > -6.0 and d.x < _wide + 6.0 and absf(d.y) < HIGH - 2.0:
					hit = p.take_hit(15.0, Vector2(signf(speed) * 170.0, 0))
		if gone > far + _wide:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		var x0 := (_wide if speed > 0.0 else 0.0)
		if t < wait:      # where it is going to go
			var on := int(t * 12.0) % 2 == 0
			for y: float in [-HIGH, HIGH]:
				for i in 34:
					draw_rect(Rect2(x0 + signf(speed) * i * 34.0, roundf(y) - 2.0, 18.0, 4.0), Color(PaperFx.WAX if on else PaperFx.INK, 0.75))
		draw_rect(Rect2(-6, -HIGH, _wide + 12.0, HIGH * 2.0), Color(PaperFx.INK, 0.45))
		for o in [Vector2(2, 2), Vector2(-2, 0), Vector2(2, 0), Vector2(0, -2)]:
			draw_string(UiKit.HEADING, Vector2(0, 8) + o, text, HORIZONTAL_ALIGNMENT_LEFT, -1, 24, Color("2a0c1c"))
		draw_string(UiKit.HEADING, Vector2(0, 8), text, HORIZONTAL_ALIGNMENT_LEFT, -1, 24, PaperFx.HOT)


## Letters that whirl away from him when he swings the sack. Only to look at.
class Whirl extends Node2D:
	var r := 60.0
	var reach := 150.0
	var t := 0.0
	var side := 1.0

	static func spin(parent: Node, at: Vector2, p_reach: float, p_side: float) -> void:
		var w := Whirl.new()
		w.reach = p_reach
		w.side = p_side
		DeadFx.add(parent, w, at)

	func _process(delta: float) -> void:
		t += delta
		r = lerpf(50.0, reach + 60.0, clampf(t / 0.6, 0.0, 1.0))
		if t > 0.6:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		var a := 1.0 - clampf((t - 0.3) / 0.3, 0.0, 1.0)
		for i in 16:
			var w := TAU * i / 16.0 + t * 7.0 * side
			PaperFx.letter(self, Vector2(cos(w), sin(w) * PixelShapes.GROUND) * r * (0.8 + 0.2 * (i % 3)) + Vector2(0, -16), i + int(t * 14.0), 2.0, Color(1, 1, 1, a))
