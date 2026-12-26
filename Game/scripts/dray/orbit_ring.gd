class_name OrbitRing
extends Node2D
## A ring of light that rolls outward, with one gap in it. Stand in the gap.

const GAP := 0.62        # half of the opening, in radians
var _r := 24.0
var _speed := 150.0
var _gap := 0.0
var _turn := 0.0
var _damage := 11.0
var _hit := false
const REACH := 620.0


static func send(parent: Node, at: Vector2, speed: float, gap: float, turn: float, damage: float) -> void:
	var o := OrbitRing.new()
	o.position = at.round()
	o._speed = speed
	o._gap = gap
	o._turn = turn
	o._damage = damage
	o.z_index = -1
	o.add_to_group("projectiles")
	parent.add_child(o)
	Audio.play("dray_ring", 0.05)


func _physics_process(delta: float) -> void:
	_r += _speed * delta
	_gap += _turn * delta
	var player: Player = get_tree().get_first_node_in_group("player")
	if player and not _hit:
		var d := player.global_position - global_position
		var flat := Vector2(d.x, d.y / PixelShapes.GROUND)
		if absf(flat.length() - _r) < 7.0 and absf(angle_difference(flat.angle(), _gap)) > GAP:
			_hit = player.take_hit(_damage, d.normalized() * 130.0)
	if _r > REACH:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var a := clampf((REACH - _r) / 160.0, 0.0, 1.0)
	var n := int(_r * 1.5)
	for i in n:
		var w := TAU * i / n
		var away := absf(angle_difference(w, _gap))
		if away < GAP:
			continue
		var p := Vector2(cos(w) * _r, sin(w) * _r * PixelShapes.GROUND).round()
		draw_rect(Rect2(p - Vector2(3, 3), Vector2(6, 6)), Color(0.48, 0.26, 0.86, 0.55 * a))
		draw_rect(Rect2(p - Vector2(1, 2), Vector2(4, 4)), Color(0.86, 0.72, 1.0, a) if i % 9 else Color(1, 1, 1, a))
	for s: float in [-GAP, GAP]:      # two bright stars mark the opening
		var p := Vector2(cos(_gap + s) * _r, sin(_gap + s) * _r * PixelShapes.GROUND).round()
		draw_rect(Rect2(p - Vector2(2, 9), Vector2(4, 18)), Color(1, 0.94, 0.8, a))
		draw_rect(Rect2(p - Vector2(9, 2), Vector2(18, 4)), Color(1, 0.94, 0.8, a))
