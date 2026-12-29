class_name SkyDrop
extends Node2D
## Something that comes down from above: a burning feather out of the wings of the Magma Knight, or a piece of the roof when the mountain falls apart.
## First its shadow grows, then it is there.

const FEATHER := preload("res://assets/effects/fx_fire_feather.png")
const ROCK := preload("res://assets/effects/fx_roof_rock.png")

var rock := false
var fall := 0.95
var damage := 11.0
var radius := 20.0
var _t := 0.0
var _turn := 0.0
var _down := false


static func drop(parent: Node, at: Vector2, is_rock := false, p_damage := 11.0, p_fall := 0.95) -> void:
	var s := SkyDrop.new()
	s.position = at
	s.rock = is_rock
	s.damage = p_damage
	s.fall = p_fall
	s.radius = 26.0 if is_rock else 19.0
	s._turn = randf() * TAU
	s.add_to_group("projectiles")
	parent.add_child(s)


func _physics_process(delta: float) -> void:
	_t += delta
	if not _down and _t >= fall:
		_down = true
		var player: Player = get_tree().get_first_node_in_group("player")
		if player:
			var d := player.global_position - global_position
			if Vector2(d.x, d.y / PixelShapes.GROUND).length() < radius + 6.0:
				player.take_hit(damage, d.normalized() * 120.0)
			if rock and d.length() < 300.0:
				player.shake(2.5)
		if rock:
			Audio.play("slam", 0.2)
			Burst.spawn(get_parent(), position, Color("8a7a92"), 16, 110.0)
		else:
			Audio.play("fire_hit", 0.2)
			GroundFire.light(get_parent(), position, 1.3, 7.0, 15.0)
			Burst.spawn(get_parent(), position, Color("ffb04a"), 9, 80.0, true)
	if _t > fall + (0.9 if rock else 0.05):
		queue_free()
	queue_redraw()


func _draw() -> void:
	if not _down:
		var near := _t / fall
		PixelShapes.disc(self, Vector2.ZERO, radius * (0.35 + 0.65 * near), Color(0.10, 0.04, 0.12, 0.25 + 0.30 * near))
		if not rock:
			PixelShapes.ring(self, Vector2.ZERO, radius * (0.35 + 0.65 * near), Color("ff8a3c", 0.5))
		if near < 0.42:
			return
		var y := -(1.0 - near) * 560.0
		if rock:
			draw_texture_rect(ROCK, Rect2(Vector2(-ROCK.get_width(), y - ROCK.get_height() * 2.0 + 8.0), ROCK.get_size() * 2.0), false)
		else:
			var f := int(_t * 12.0) % 4
			var w := FEATHER.get_width() / 4
			draw_texture_rect_region(FEATHER, Rect2(Vector2(-w + sin(_t * 9.0 + _turn) * 5.0, y - FEATHER.get_height() * 2.0).round(), Vector2(w, FEATHER.get_height()) * 2.0), Rect2(f * w, 0, w, FEATHER.get_height()))
	elif rock:                                           # it lies there for a moment and breaks
		var a := clampf((fall + 0.9 - _t) * 3.0, 0.0, 1.0)
		draw_texture_rect(ROCK, Rect2(Vector2(-ROCK.get_width(), -ROCK.get_height() * 2.0 + 8.0), ROCK.get_size() * 2.0), false, Color(1, 1, 1, a))
