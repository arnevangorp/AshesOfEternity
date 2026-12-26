class_name ForgeScene
extends Node2D
## Hesta and Nyx make the sword: hammer on the golden stone, moths around it, the stone falls into itself, and out of the hole rises the Star Eater.

const STONE := preload("res://assets/environment/missions/golden_stone.png")
const SWORD := preload("res://assets/weapons/star_eater.png")
const HOLE := preload("res://assets/effects/fx_black_hole.png")
const GLOW := preload("res://assets/effects/fx_glow.png")
const TOP := Vector2(0, -44)          # top of the anvil
var _t := 0.0
var _moths := 0.0
var _stone := 1.0
var _hole := 0.0
var _sword := 0.0
var _white := 0.0
var _heat := 0.0
var _off := Vector2.ZERO
var _level: Level


func _init() -> void:
	z_index = 40


func _wait(s: float) -> void:
	await get_tree().create_timer(s, false).timeout


func play(level: Level) -> void:
	_level = level
	var dark := Color(0.34, 0.30, 0.52)
	var t := create_tween().set_parallel()
	t.tween_property(level.world, "modulate", dark, 1.2)
	t.tween_property(level.get_node("Ground"), "modulate", dark, 1.2)
	t.tween_property(level.get_node("Decals"), "modulate", dark, 1.2)
	t.tween_property(self, "_moths", 1.0, 1.6)
	Audio.play("souls")
	await _wait(1.7)
	for i in 4:
		_heat = minf(1.0, _heat + 0.3)
		_white = 0.5
		Audio.play("hit_heavy", 0.12)
		level.player.shake(3.0 + i)
		Burst.spawn(self, TOP + Vector2(0, -10), Color("ffd577"), 26 + i * 6, 170.0)
		await _wait(0.62 - i * 0.07)
	await _wait(0.35)
	Audio.play("hole", 0.0)
	level.player.shake(6.0)
	var h := create_tween()
	h.tween_property(self, "_hole", 1.0, 0.9).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	h.parallel().tween_property(self, "_stone", 0.0, 0.8).set_ease(Tween.EASE_IN)
	await h.finished
	await _wait(1.3)
	_white = 1.0
	Audio.play("slam")
	level.player.shake(9.0)
	Burst.spawn(self, TOP + Vector2(0, -20), Color("d9bcff"), 60, 260.0)
	var s := create_tween()
	s.tween_property(self, "_sword", 1.0, 1.5).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_CUBIC)
	s.parallel().tween_property(self, "_hole", 0.0, 1.1)
	await s.finished


func fly_to(at: Vector2) -> void:
	var t := create_tween().set_parallel()
	t.tween_property(self, "_off", at - position - TOP + Vector2(0, 60), 0.7).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	t.tween_property(self, "_moths", 0.0, 0.7)
	for n: CanvasItem in [_level.world, _level.get_node("Ground"), _level.get_node("Decals")]:
		t.tween_property(n, "modulate", Color.WHITE, 0.9)
	await t.finished


func _process(delta: float) -> void:
	_t += delta
	_white = move_toward(_white, 0.0, delta * 1.8)
	queue_redraw()


func _glow(at: Vector2, size: float, c: Color) -> void:
	draw_texture_rect(GLOW, Rect2(at - GLOW.get_size() * size / 2.0, GLOW.get_size() * size), false, c)


func _draw() -> void:
	_glow(TOP, 9.0 + 0.5 * sin(_t * 5.0), Color(1.0, 0.62, 0.3, 0.30 * (1.0 - _sword) + 0.08))
	if _stone > 0.01:
		var c := Color(1, 1, 1).lerp(Color(1.6, 1.3, 1.1), _heat)
		var s := Vector2(40, 34) * _stone
		draw_texture_rect_region(STONE, Rect2(TOP + Vector2(-s.x / 2.0, -s.y + 4.0), s), Rect2(int(_t * 5.0) % 4 * 34, 0, 34, 23), c)
	if _hole > 0.01:
		_glow(TOP + Vector2(0, -26), 11.0 * _hole, Color(0.55, 0.3, 1.0, 0.5))
		var h := Vector2(152, 152) * _hole
		draw_texture_rect_region(HOLE, Rect2(TOP + Vector2(0, -26) - h / 2.0, h), Rect2(int(_t * 12.0) % 8 * 76, 0, 76, 76))
	if _sword > 0.01:
		var at := TOP + Vector2(0, -34.0 * _sword + 2.0 * sin(_t * 2.0)) + _off
		_glow(at + Vector2(0, -30), 10.0, Color(0.6, 0.38, 1.0, 0.55 * _sword))
		var show := roundf(64.0 * clampf(_sword * 1.25, 0.0, 1.0))
		draw_texture_rect_region(SWORD, Rect2((at + Vector2(-16, -96)).round(), Vector2(32, show * 2.0)), Rect2(0, 0, 16, show))
		for i in 26:
			var a := TAU * i / 26.0 + _t * 1.4
			var p := Vector2(cos(a) * 34.0, sin(a) * 9.0 - cos(a) * 12.0) + at + Vector2(0, -52)
			if sin(a) > 0.0 or absf(cos(a)) > 0.5:
				draw_rect(Rect2(p.round(), Vector2(2, 2)), Color(0.8, 0.62, 1.0, _sword * (0.4 + 0.6 * float(i) / 26.0)))
	for i in 11:
		var a := _t * (0.9 + 0.13 * i) + i * 1.7
		var p := (TOP + Vector2(cos(a) * (54.0 + 4.0 * i), sin(a) * 20.0 - 22.0 - 5.0 * (i % 4))).round()
		var w := 3.0 if int(_t * 12.0 + i) % 2 == 0 else 1.0
		var c := Color(1.0, 0.94, 0.74, _moths)
		draw_rect(Rect2(p + Vector2(-w - 1.0, -1), Vector2(w, 2)), c)
		draw_rect(Rect2(p + Vector2(1, -1), Vector2(w, 2)), c)
		draw_rect(Rect2(p, Vector2(1, 3)), Color(0.5, 0.4, 0.4, _moths))
	if _white > 0.0:
		draw_rect(Rect2(-700, -500, 1400, 1000), Color(1, 0.97, 1.0, _white * 0.7))
