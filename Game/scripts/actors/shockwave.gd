class_name Shockwave
extends Node2D
## Ring that rolls outward over the floor. Outrun it, or be hit once as it passes.

var reach := 120.0
var speed := 130.0
var damage := 8.0
var _r := 14.0
var _hit := false


static func spawn(parent: Node, at: Vector2, p_reach: float, p_damage: float, p_speed := 130.0) -> Shockwave:
	var s := Shockwave.new()
	s.position = at
	s.reach = p_reach
	s.damage = p_damage
	s.speed = p_speed
	s.add_to_group("projectiles")
	parent.add_child(s)
	return s


func _physics_process(delta: float) -> void:
	_r += speed * delta
	var player: Player = get_tree().get_first_node_in_group("player")
	if player and not _hit:
		var d := player.global_position - global_position
		if absf(Vector2(d.x, d.y / PixelShapes.GROUND).length() - _r) < 7.0:
			_hit = player.take_hit(damage, d.normalized() * 120.0)
	if _r >= reach:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var a := 1.0 - _r / reach
	PixelShapes.ring(self, Vector2.ZERO, _r, Color("e6dcec", 0.35 + 0.6 * a), 2.0)
	PixelShapes.ring(self, Vector2.ZERO, _r - 4.0, Color("8d8198", 0.7 * a), 2.0)
