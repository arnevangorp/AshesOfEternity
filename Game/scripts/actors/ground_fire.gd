class_name GroundFire
extends Node2D
## A small fire on the ground. Burns for a while and hurts whoever stands in it, not more than twice a second.

const TEX := preload("res://assets/effects/fx_groundfire.png")

var life := 3.0
var damage := 4.0
var radius := 13.0
var _t := 0.0
var _wait := 0.35


static func light(parent: Node, at: Vector2, p_life := 3.0, p_damage := 4.0, p_radius := 13.0) -> void:
	var f := GroundFire.new()
	f.position = at
	f.life = p_life
	f.damage = p_damage
	f.radius = p_radius
	f._t = randf() * 0.4
	f.life += f._t
	f.add_to_group("projectiles")
	parent.add_child(f)


func _physics_process(delta: float) -> void:
	_t += delta
	_wait -= delta
	if _t >= life:
		queue_free()
		return
	var player: Player = get_tree().get_first_node_in_group("player")
	if player and _wait <= 0.0 and _t < life - 0.4:
		var d := player.global_position - global_position
		if Vector2(d.x, d.y / PixelShapes.GROUND).length() < radius:
			_wait = 0.5
			player.take_hit(damage, d.normalized() * 40.0)
	queue_redraw()


func _draw() -> void:
	var w := TEX.get_width() / 6
	var left := life - _t
	var f := 4 + int(_t * 10.0) % 2 if left < 0.6 or _t < 0.12 else int(_t * 10.0) % 4
	PixelShapes.disc(self, Vector2.ZERO, radius + 2.0, Color(0.95, 0.42, 0.16, 0.16 * minf(1.0, left)))
	draw_texture_rect_region(TEX, Rect2(-w, -TEX.get_height() * 2 + 6, w * 2, TEX.get_height() * 2), Rect2(f * w, 0, w, TEX.get_height()))
