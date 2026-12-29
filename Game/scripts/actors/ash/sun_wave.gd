class_name SunWave
extends Node2D
## The small sun of the King of the Volcano. As long as it hangs in the air, three dark roads lie on the floor of the arena. Then it falls, and two rings of fire run outward:
## they burn everywhere except on those roads. So you do not have to jump, you have to stand in the right place.

const TEX := preload("res://assets/effects/fx_ringflame.png")
const FRAMES := 6
const ROADS := 3
const WIDE := 0.50             # half of a road, in radians
const SPEED := 230.0
const FAR := 900.0
const COLORS := [Color("7a2430"), Color("f07a2a"), Color("ffd968")]

var way := 0.0
var wait := 2.6
var damage := 16.0
var _t := 0.0


static func shine(parent: Node, at: Vector2, p_way: float, p_wait: float) -> SunWave:
	var s := SunWave.new()
	s.position = at
	s.way = p_way
	s.wait = p_wait
	s.z_index = -1
	s.add_to_group("projectiles")
	parent.add_child(s)
	return s


## Is this spot (measured from the middle) on one of the roads?
func is_safe(d: Vector2, wide := WIDE) -> bool:
	var a := Vector2(d.x, d.y / PixelShapes.GROUND).angle()
	for i in ROADS:
		if absf(angle_difference(a, way + TAU * i / ROADS)) < wide:
			return true
	return false


func _rings() -> Array[float]:
	var r: Array[float] = []
	for i in 2:
		var u := _t - wait - i * 0.62
		if u > 0.0 and u * SPEED < FAR:
			r.append(90.0 + u * SPEED)
	return r


func _physics_process(delta: float) -> void:
	_t += delta
	if _t > wait + FAR / SPEED + 0.8:
		queue_free()
		return
	var player: Player = get_tree().get_first_node_in_group("player")
	if player:
		var d := player.global_position - global_position
		var far := Vector2(d.x, d.y / PixelShapes.GROUND).length()
		for r in _rings():
			if absf(far - r) < 10.0 and not is_safe(d, WIDE + 0.05):
				player.take_hit(damage, d.normalized() * 60.0)
	queue_redraw()


func _draw() -> void:
	var k := clampf(_t * 2.0, 0.0, 1.0) * clampf((wait + 2.6 - _t) * 2.0, 0.0, 1.0)
	for i in ROADS:                                                    # the roads
		var a := way + TAU * i / ROADS
		var p := PackedVector2Array()
		for s: float in [-1.0, 1.0]:
			for j in 9:
				var r := lerpf(40.0, 620.0, j / 8.0) if s < 0.0 else lerpf(620.0, 40.0, j / 8.0)
				p.append(Vector2(cos(a + s * WIDE), sin(a + s * WIDE) * PixelShapes.GROUND) * r)
		draw_colored_polygon(p, Color(0.30, 0.52, 0.72, 0.20 * k))
		for s: float in [-1.0, 1.0]:
			for j in 38:
				if (j + int(_t * 9.0)) % 2:
					draw_rect(Rect2((Vector2(cos(a + s * WIDE), sin(a + s * WIDE) * PixelShapes.GROUND) * (48.0 + j * 15.0)).round() - Vector2(2, 1), Vector2(5, 3)), Color(0.62, 0.84, 0.96, 0.75 * k))
	var w := TEX.get_width() / FRAMES
	var tall := TEX.get_height()
	for r in _rings():
		var n := int(TAU * r / 17.0)
		var a := clampf((FAR - r) / 200.0, 0.0, 1.0)
		for i in n:
			var d := Vector2(cos(TAU * i / n), sin(TAU * i / n) * PixelShapes.GROUND) * r
			if is_safe(d):
				continue
			for c in 3:
				draw_rect(Rect2(d.round() - Vector2([10, 8, 5][c], [4, 3, 1][c]), Vector2([20, 16, 10][c], [8, 5, 2][c])), Color(COLORS[c], a))
			draw_texture_rect_region(TEX, Rect2(roundf(d.x) - w, roundf(d.y) - tall * 2.0 + 4.0, w * 2, tall * 2), Rect2((int(_t * 12.0) + i * 5) % FRAMES * w, 0, w, tall), Color(1, 1, 1, a))
