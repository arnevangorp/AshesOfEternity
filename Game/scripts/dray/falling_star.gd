class_name FallingStar
extends Node2D
## A star falls on the mark on the floor.

const TEX := preload("res://assets/effects/fx_star.png")
const FALL := 0.42
var _wait := 0.9
var _damage := 13.0
var _radius := 34.0
var _t := 0.0
var _landed := false


static func drop(parent: Node, at: Vector2, wait: float, damage: float, radius := 34.0) -> void:
	var s := FallingStar.new()
	s.position = at.round()
	s._wait = wait
	s._damage = damage
	s._radius = radius
	s.add_to_group("projectiles")
	parent.add_child(s)


func _physics_process(delta: float) -> void:
	_t += delta
	if not _landed and _t >= _wait:
		_landed = true
		Audio.play("hit_heavy", 0.2)
		Burst.spawn(get_parent(), position, Color("e6ccff"), 16, 130.0)
		var player: Player = get_tree().get_first_node_in_group("player")
		if player:
			player.shake(2.5)
			var d := player.global_position - global_position
			if Vector2(d.x, d.y / PixelShapes.GROUND).length() < _radius + 5.0:
				player.take_hit(_damage, d.normalized() * 120.0)
	if _t > _wait + 0.4:
		queue_free()
	queue_redraw()


func _draw() -> void:
	if not _landed:
		var k := clampf(_t / _wait, 0.0, 1.0)
		PixelShapes.disc(self, Vector2.ZERO, _radius * k, Color(0.72, 0.5, 1.0, 0.18))
		PixelShapes.ring(self, Vector2.ZERO, _radius, Color(0.86, 0.72, 1.0, 0.45 + 0.45 * k))
		var left := _wait - _t
		if left < FALL:
			var h := left / FALL * 420.0
			draw_texture_rect_region(TEX, Rect2(Vector2(-24, -132.0 - h).round(), Vector2(48, 144)), Rect2(int(_t * 16.0) % 4 * 24, 0, 24, 72))
		return
	var f := (_t - _wait) / 0.4
	PixelShapes.ring(self, Vector2.ZERO, _radius * (0.6 + 0.7 * f), Color(0.95, 0.88, 1.0, 1.0 - f), 3.0)
	PixelShapes.ring(self, Vector2.ZERO, _radius * (0.4 + 0.5 * f), Color(0.7, 0.5, 1.0, 1.0 - f), 2.0)
	var w := roundf(_radius * 0.5 * (1.0 - f))
	draw_rect(Rect2(-w, -170, w * 2.0, 170), Color(0.7, 0.5, 1.0, 0.4 * (1.0 - f)))
