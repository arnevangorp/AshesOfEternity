class_name StarGift
extends CanvasLayer
## After Vorath: the Sleeping Star rises out of your hands, takes his light, and is the Star Eater again. Then the night comes down on your shoulders: the Cosmic Cloak.

const OLD := preload("res://assets/weapons/star_asleep.png")
const NEW := preload("res://assets/weapons/star_eater.png")
const VIOLET := [Color("3a2868"), Color("5a3a94"), Color("8a5cc8"), Color("bf98ec"), Color("f0e0ff")]

var _level: Level
var _from: Node2D
var _over := Control.new()
var _t := 0.0
var _up := 0.0              # how far the sword has risen, 0..1
var _awake := 0.0           # 0 = asleep, 1 = awake
var _white := 0.0
var _shade := 0.0
var _suck := false
var _bits: Array = []       # [from, to, age, life]
var _spin := 0.0


func _init() -> void:
	layer = 3


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _to(what: String, value: float, seconds: float) -> void:
	create_tween().set_trans(Tween.TRANS_SINE).tween_property(self, what, value, seconds)


func _on_screen(n: Node2D) -> Vector2:
	return n.get_global_transform_with_canvas().origin


func play(level: Level, giver: Node2D) -> void:
	_level = level
	_from = giver
	_over.size = Vector2(640, 360)
	_over.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_over.texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	_over.draw.connect(_paint)
	add_child(_over)
	var p := level.player
	p.velocity = Vector2.ZERO
	p.aim = Vector2.DOWN
	p._face(Vector2.DOWN)
	# the sword leaves your hands
	Audio.play("shrine", 0.0)
	p.weapon.modulate.a = 0.0
	_to("_shade", 0.62, 1.2)
	_to("_up", 1.0, 1.8)
	await _wait(2.0)
	# he gives it back what was in it
	_suck = true
	Audio.play("souls", 0.0)
	for i in 26:
		p.shake(0.4 + i * 0.12)
		if i % 6 == 0:
			Audio.play("gather", 0.06)
		await _wait(0.12)
	_suck = false
	_to("_awake", 1.0, 0.25)
	_white = 1.0
	Audio.play("slam")
	Audio.play("charge")
	p.shake(12.0)
	await _wait(0.4)
	Audio.play("hole", 0.0)
	await _wait(2.6)
	# and the night comes down on your shoulders
	_to("_up", 0.0, 0.9)
	_to("_shade", 0.0, 1.4)
	await _wait(0.9)
	p.weapon.modulate.a = 1.0
	p.give_weapon("star_eater")
	Burst.spawn(p.get_parent(), p.position + Vector2(0, -30), Color("d48cff"), 40, 150.0, true)
	await _wait(0.5)
	Audio.play("shrine")
	for i in 150:
		var c := _on_screen(p)
		_bits.append([c + Vector2.from_angle(randf() * TAU) * randf_range(170.0, 360.0), c + Vector2(randf_range(-24, 24), randf_range(-84, 0)), -randf() * 1.3, 1.1])
	await _wait(1.2)
	var worn := p.outfit
	for i in 7:
		p.set_outfit("cosmic" if i % 2 == 0 else worn)
		await _wait([0.07, 0.3, 0.09, 0.22, 0.14, 0.1, 0.2][i])
	p.set_outfit("cosmic")
	_white = 0.9
	p.shake(7.0)
	Audio.play("slam")
	Audio.play("fanfare", 0.0)
	Burst.spawn(p.get_parent(), p.position + Vector2(0, -26), Color("bf98ec"), 60, 190.0, true)
	await _wait(3.0)
	queue_free()


func _process(delta: float) -> void:
	_t += delta
	_white = move_toward(_white, 0.0, delta * 1.3)
	_spin += delta * (1.5 + 3.0 * _awake)
	if _suck and is_instance_valid(_from):
		var a := _on_screen(_from) + Vector2(0, -70)
		for i in 5:
			_bits.append([a + Vector2(randf_range(-60, 60), randf_range(-70, 60)), _at() + Vector2(randf_range(-8, 8), randf_range(-70, 60)), 0.0, 0.7])
	for b: Array in _bits:
		b[2] += delta
	_bits = _bits.filter(func(b: Array) -> bool: return b[2] < b[3])
	_over.queue_redraw()


func _at() -> Vector2:
	return (_on_screen(_level.player) + Vector2(0, -40)).lerp(Vector2(320, 158), _up)


func _paint() -> void:
	if _shade > 0.0:
		_over.draw_rect(Rect2(0, 0, 640, 360), Color(0.02, 0.01, 0.07, _shade))
	if _up > 0.01:
		var at := _at()
		var s := lerpf(2.0, 4.0, _up)
		if _awake > 0.0:      # a black hole turns behind the blade
			for ring in 6:
				var r := (44.0 + ring * 15.0) * _awake * _up
				var n := 40 + ring * 12
				for i in n:
					if fmod(i * 0.37 + ring * 0.21 + _t * 0.4, 1.0) > 0.55:
						continue
					var a := TAU * i / n + _spin * (1.4 - ring * 0.16)
					var q := at + Vector2(cos(a) * r, sin(a) * r * 0.42 + 8.0)
					_over.draw_rect(Rect2((q / 2.0).round() * 2.0, Vector2(4, 4) if ring < 3 else Vector2(2, 2)), Color(VIOLET[maxi(1, 4 - ring)], 0.9))
		var size := Vector2(16, 64) * s
		var shake := Vector2(randf_range(-2, 2), randf_range(-2, 2)).round() if _suck else Vector2.ZERO
		var place := Rect2(((at - size / 2.0 + shake) / 2.0).round() * 2.0, size)
		_over.draw_texture_rect(OLD, place, false, Color(1, 1, 1, 1.0 - _awake))
		if _awake > 0.0:
			_over.draw_texture_rect(NEW, place, false, Color(1, 1, 1, _awake))
	for b: Array in _bits:
		if b[2] < 0.0:
			continue
		var k: float = b[2] / b[3]
		var q: Vector2 = b[0].lerp(b[1], k * k) + Vector2(sin(k * 5.0 + b[0].x) * 10.0 * (1.0 - k), 0)
		var s := 4.0 if fmod(absf(b[0].x), 3.0) < 1.0 else 2.0
		_over.draw_rect(Rect2((q / 2.0).round() * 2.0, Vector2(s, s)), VIOLET[4] if s > 2.0 else VIOLET[3])
	if _white > 0.0:
		_over.draw_rect(Rect2(0, 0, 640, 360), Color(0.93, 0.86, 1.0, roundf(_white * 8.0) / 8.0 * 0.9))
