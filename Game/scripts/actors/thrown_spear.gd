class_name ThrownSpear
extends Node2D
## A spear that flies straight and stays stuck in the ground for a while.

const TEX := preload("res://assets/weapons/spear.png")
const HEIGHT := 26.0
const LENGTH := 42.0       # of the picture; the rest of the shaft is cut off
var velocity := Vector2.ZERO
var damage := 10.0
var _life := 0.0
var _fly := 0.9
var _stuck := false


static func throw(parent: Node, at: Vector2, dir: Vector2, speed: float, p_damage: float, fly := 0.9) -> ThrownSpear:
	var s := ThrownSpear.new()
	s.position = at
	s.velocity = dir.normalized() * speed
	s.damage = p_damage
	s._fly = fly
	s.add_to_group("projectiles")
	parent.add_child(s)
	return s


func _physics_process(delta: float) -> void:
	_life += delta
	queue_redraw()
	if _stuck:
		if _life > 4.0:
			modulate.a -= delta * 2.0
			if modulate.a <= 0.0:
				queue_free()
		return
	position += velocity * delta
	var q := PhysicsPointQueryParameters2D.new()
	q.position = global_position
	q.collision_mask = 1
	if _life > _fly or not get_world_2d().direct_space_state.intersect_point(q, 1).is_empty():
		_stick()
		return
	var player: Player = get_tree().get_first_node_in_group("player")
	if player and player.state != Player.State.DOWN and player.global_position.distance_to(global_position) < 13.0 and player.take_hit(damage, velocity.normalized() * 130.0):
		queue_free()


func _stick() -> void:
	_stuck = true
	_life = 0.0
	Audio.play("hit", 0.2)
	Burst.spawn(get_parent(), position, Color("9a90a4"), 7, 50.0)


func _draw() -> void:
	var lift := 8.0 if _stuck else HEIGHT * (1.0 - 0.6 * clampf(_life / _fly, 0.0, 1.0))
	PixelShapes.shadow(self, Vector2.ZERO, 8.0, 0.22)
	# the point is up in the picture; stuck it leans with the shaft in the air
	draw_set_transform(Vector2(0, -lift), velocity.angle() + PI / 2.0 + (0.5 * signf(velocity.x) if _stuck else 0.0), Vector2(2, 2))
	draw_texture_rect_region(TEX, Rect2(-TEX.get_width() / 2.0, -LENGTH / 2.0, TEX.get_width(), LENGTH), Rect2(0, 0, TEX.get_width(), LENGTH))
	draw_set_transform(Vector2.ZERO)
