class_name NightWave
extends Node2D
## A crescent that flies off Dray's blade and cuts through everything on its way.

const TEX := preload("res://assets/effects/fx_nightwave.png")
var _vel := Vector2.ZERO
var _damage := 12.0
var _t := 0.0
var _hit := false
var _size := 1.0


static func cast(parent: Node, at: Vector2, dir: Vector2, speed: float, damage: float, size := 1.0) -> void:
	var w := NightWave.new()
	w.position = at
	w._vel = dir.normalized() * speed
	w._damage = damage
	w._size = size
	w.add_to_group("projectiles")
	parent.add_child(w)


func _physics_process(delta: float) -> void:
	_t += delta
	position += _vel * delta
	var player: Player = get_tree().get_first_node_in_group("player")
	if player and not _hit and _t > 0.05:
		var d := player.global_position - global_position
		var along := d.dot(_vel.normalized())
		var side := d - _vel.normalized() * along
		if absf(along) < 16.0 and side.length() < 46.0 * _size:
			_hit = player.take_hit(_damage, _vel.normalized() * 140.0)
	if randf() < 0.5:
		Burst.spawn(get_parent(), position + _vel.normalized().orthogonal() * randf_range(-50, 50) * _size, Color("b583ff"), 1, 20.0)
	if _t > 2.2:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var a := minf(1.0, (2.2 - _t) * 4.0)
	draw_set_transform(Vector2(0, -16), snappedf(_vel.angle(), PI / 16.0), Vector2(2, 2 * _size * 0.85))
	draw_texture_rect_region(TEX, Rect2(-34, -42, 46, 84), Rect2(int(_t * 12.0) % 4 * 46, 0, 46, 84), Color(1, 1, 1, a))
