class_name FireRing
extends Node2D
## One of the stone rings in the floor of the arena catches fire. It glows first: that is the warning. Then it burns, and nobody walks through it for nothing.

const TEX := preload("res://assets/effects/fx_ringflame.png")
const FRAMES := 6
const LINE := [Color("7a2430"), Color("ff7a26"), Color("ffd968")]

var size := Vector2(290, 154)
var warn := 1.15
var burn := 1.7
var damage := 14.0
## Burns until somebody puts it out.
var stays := false
var _t := 0.0
var _count := 0


static func light(parent: Node, at: Vector2, p_size: Vector2, p_warn := 1.15, p_burn := 1.7, p_damage := 14.0, p_stays := false) -> FireRing:
	var r := FireRing.new()
	r.position = at
	r.size = p_size
	r.warn = p_warn
	r.burn = p_burn
	r.damage = p_damage
	r.stays = p_stays
	r.z_index = -1
	if not p_stays:
		r.add_to_group("projectiles")
	parent.add_child(r)
	return r


func _ready() -> void:
	_count = int((size.x + size.y) * PI / 15.0)


func put_out() -> void:
	if stays:
		stays = false
		_t = warn + burn - 0.5


## 0 = cold, 1 = burns.
func heat() -> float:
	if _t < warn:
		return 0.0
	return minf((_t - warn) * 5.0, 1.0) if stays else minf(minf((_t - warn) * 5.0, (warn + burn - _t) * 2.5), 1.0)


func _physics_process(delta: float) -> void:
	var before := _t
	_t += delta
	if before < warn and _t >= warn:
		Audio.play("fire")
	if not stays and _t > warn + burn:
		queue_free()
		return
	var player: Player = get_tree().get_first_node_in_group("player")
	if player and heat() > 0.6:
		var d := player.global_position - global_position
		var q := (d / size).length()
		if q > 0.01 and absf(q - 1.0) * d.length() / q < 17.0:
			player.take_hit(damage, -d.normalized() * 170.0 * (1.0 if stays or q < 1.0 else -1.0))
	queue_redraw()


func _draw() -> void:
	var points := PackedVector2Array()
	for i in 73:
		points.append(Vector2.from_angle(TAU * i / 72.0) * size)
	var h := heat()
	if h <= 0.0:                                      # only glows, quicker and quicker
		var on := fmod(_t * (3.0 + 5.0 * _t / warn), 1.0) < 0.6
		draw_polyline(points, Color(LINE[1] if on else LINE[0], 0.9), 6.0)
		if on:
			draw_polyline(points, Color(LINE[2], 0.8), 2.0)
		return
	for i in 3:
		draw_polyline(points, Color(LINE[i], h), [13.0, 8.0, 3.0][i])
	var w := TEX.get_width() / FRAMES
	var tall := TEX.get_height()
	for i in _count:
		var p := (Vector2.from_angle(TAU * i / _count) * size).round()
		var f := (int(_t * 11.0) + i * 5) % FRAMES
		var s := h * (0.72 + 0.28 * sin(_t * 7.0 + i * 2.3))
		draw_texture_rect_region(TEX, Rect2(p.x - w, p.y - roundf(tall * 2.0 * s) + 4.0, w * 2, roundf(tall * 2.0 * s)), Rect2(f * w, 0, w, tall))
