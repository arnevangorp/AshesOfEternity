class_name BlackHole
extends Node2D
## Thrown by the Star Eater: flies a little, opens, and everything close by falls into it. At the end it spits it all out again.

const TEX := preload("res://assets/effects/fx_black_hole.png")
const FLY := 0.5
const SPEED := 310.0

var _dir := Vector2.RIGHT
var _data: Dictionary = {}
var _t := 0.0
var _open := -1.0          # seconds since it opened
var _tick := 0.0
var _bits: Array = []


static func throw(parent: Node, at: Vector2, dir: Vector2, data: Dictionary) -> void:
	var h := BlackHole.new()
	h.position = at.round()
	h._dir = dir.normalized()
	h._data = data
	h.z_index = 1
	parent.add_child(h)


func _ready() -> void:
	for i in 34:
		_bits.append([randf() * TAU, randf_range(30.0, float(_data.hole_reach)), randf_range(0.7, 1.3)])


func _physics_process(delta: float) -> void:
	_t += delta
	if _open < 0.0:
		position += _dir * SPEED * delta
		if _t > FLY or _blocked() or _touches():
			_open = 0.0
			Audio.play("hole", 0.1)
		queue_redraw()
		return
	_open += delta
	_tick -= delta
	var life: float = _data.hole_time
	var full := _full()
	var hurts := _tick <= 0.0
	if hurts:
		_tick = 0.3
	for n: Node2D in get_tree().get_nodes_in_group("hittable"):
		var to := global_position - n.global_position
		var far := to.length()
		if far > float(_data.hole_reach) + float(n.radius) * 0.5:
			continue
		if n is Enemy:
			var weight := 0.3 if n.is_boss() else 0.55 if n.radius > 20.0 else 1.0
			if far > 6.0:
				n.move_and_collide(to.normalized() * minf(far, lerpf(230.0, 90.0, far / float(_data.hole_reach)) * weight * full * delta))
		if hurts and full > 0.7 and far < 34.0 + float(n.radius):
			n.take_hit(_data.hole_damage)
	for n: Node2D in get_tree().get_nodes_in_group("projectiles"):
		if n is Projectile and not n.from_player and n.global_position.distance_to(global_position) < float(_data.hole_reach):
			n.velocity = n.velocity.lerp((global_position - n.global_position).normalized() * 260.0, 7.0 * delta)
			if n.global_position.distance_to(global_position) < 20.0:
				n.queue_free()
	for n: Node2D in get_tree().get_nodes_in_group("critters"):
		var to := global_position - n.global_position
		if to.length() < float(_data.hole_reach) and to.length() > 8.0:
			n.position += to.normalized() * 120.0 * full * delta
	for b: Array in _bits:
		b[1] -= delta * (50.0 + 2600.0 / maxf(b[1], 18.0)) * b[2] * full
		b[0] += delta * 110.0 / maxf(b[1], 18.0)
		if b[1] < 14.0:
			b[1] = float(_data.hole_reach) * randf_range(0.7, 1.0)
	if _open > life:
		_burst()
	queue_redraw()


func _full() -> float:
	return clampf(_open / 0.35, 0.0, 1.0) * clampf((float(_data.hole_time) - _open) / 0.2, 0.0, 1.0)


func _blocked() -> bool:
	var q := PhysicsPointQueryParameters2D.new()
	q.position = global_position + _dir * 10.0
	q.collision_mask = 1
	return not get_world_2d().direct_space_state.intersect_point(q, 1).is_empty()


func _touches() -> bool:
	return get_tree().get_nodes_in_group("hittable").any(func(n: Node2D) -> bool: return n.global_position.distance_to(global_position) < float(n.radius) + 12.0)


func _burst() -> void:
	Audio.play("slam")
	for n: Node2D in get_tree().get_nodes_in_group("hittable"):
		var to := n.global_position - global_position
		if to.length() < 52.0 + float(n.radius):
			n.take_hit(_data.hole_end, to.normalized() * 260.0)
	var player: Player = get_tree().get_first_node_in_group("player")
	if player:
		player.shake(4.0)
	Burst.spawn(get_parent(), position + Vector2(0, -24), Color("d9bcff"), 40, 220.0)
	queue_free()


func _draw() -> void:
	var full := 0.24 if _open < 0.0 else maxf(0.24, _full())
	var up := Vector2(0, -26)
	if _open >= 0.0:
		PixelShapes.disc(self, Vector2.ZERO, 34.0 * full, Color(0.04, 0.0, 0.1, 0.5))
		PixelShapes.ring(self, Vector2.ZERO, float(_data.hole_reach) * (1.0 - fmod(_open * 0.9, 1.0)), Color(0.7, 0.5, 1.0, 0.34 * full), 2.0)
		for b: Array in _bits:
			var p := Vector2(cos(b[0]) * b[1], sin(b[0]) * b[1] * 0.62 - 26.0 * clampf(1.0 - b[1] / float(_data.hole_reach), 0.0, 1.0)).round()
			draw_rect(Rect2(p, Vector2(2, 2)), Color(0.86, 0.74, 1.0, full * clampf(1.2 - b[1] / float(_data.hole_reach), 0.25, 1.0)))
	else:
		for i in 5:
			draw_rect(Rect2((up - _dir * (10.0 + i * 7.0) + Vector2(sin(_t * 30.0 + i) * 3.0, cos(_t * 26.0 + i * 2.0) * 3.0)).round(), Vector2(3, 3) if i < 2 else Vector2(2, 2)), Color(0.75, 0.55, 1.0, 0.9 - i * 0.15))
	var s := Vector2(152, 152) * full
	draw_texture_rect_region(TEX, Rect2((up - s / 2.0).round(), s.round()), Rect2(int(_t * 13.0) % 8 * 76, 0, 76, 76))
