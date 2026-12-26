class_name CrownSword
extends Node2D
## One of the swords in the crown over Dray's head. It hangs, aims, and shoots down.

const TEX := preload("res://assets/effects/fx_crownsword.png")
var _owner: Node2D
var _place := 0.0
var _go := 1.0
var _t := 0.0
var _vel := Vector2.ZERO
var _high := 120.0
var _angle := -PI / 2.0
var _stuck := 0.0


static func hang(parent: Node, who: Node2D, place: float, go: float) -> void:
	var s := CrownSword.new()
	s._owner = who
	s._place = place
	s._go = go
	s.position = who.position
	s.z_index = 2
	s.add_to_group("projectiles")
	parent.add_child(s)


func _physics_process(delta: float) -> void:
	_t += delta
	var player: Player = get_tree().get_first_node_in_group("player")
	if _stuck > 0.0:
		_stuck -= delta
		if _stuck <= 0.0:
			Burst.spawn(get_parent(), position, Color("b583ff"), 8, 70.0)
			queue_free()
	elif _t < _go:
		if not is_instance_valid(_owner) or player == null:
			queue_free()
			return
		var a := lerpf(-PI * 0.95, -PI * 0.05, _place)
		position = _owner.position + Vector2(cos(a) * 92.0, 2.0)
		_high = 70.0 - sin(a) * 96.0 + sin(_t * 4.0 + _place * 9.0) * 3.0
		var aim := player.global_position + Vector2(0, -14) - (global_position + Vector2(0, -_high))
		_angle = lerp_angle(_angle, aim.angle(), 1.0 - exp(-7.0 * delta))
	elif _vel == Vector2.ZERO:
		if player == null:
			queue_free()
			return
		var to := player.global_position - global_position
		var time := maxf(0.2, Vector2(to.x, to.y + _high).length() / 470.0)
		_vel = to / time
		_go = _t + time
		_high = maxf(_high, 1.0)
		set_meta("sink", _high / time)
		_angle = (to + Vector2(0, _high)).angle()
		Audio.play("dray_wave", 0.12)
		_t = _go - time
		set_meta("end", _go)
		_go = -1.0
	else:
		position += _vel * delta
		_high = maxf(0.0, _high - float(get_meta("sink")) * delta)
		if player and _high < 46.0 and player.global_position.distance_to(global_position) < 15.0:
			player.take_hit(6.0, _vel.normalized() * 90.0)
		if _high <= 0.0:
			_stuck = 0.5
			Audio.play("hit", 0.2)
			Burst.spawn(get_parent(), position, Color("8f82c8"), 6, 60.0)
	queue_redraw()


func _draw() -> void:
	PixelShapes.shadow(self, Vector2.ZERO, 10.0, 0.22)
	draw_set_transform(Vector2(0, -_high).round(), snappedf(_angle, PI / 32.0), Vector2(2, 2) * minf(1.0, _t * 5.0 + 0.2) if _stuck <= 0.0 else Vector2(2, 2))
	draw_texture_rect_region(TEX, Rect2(-66, -20, 81, 40), Rect2(int(_t * 10.0) % 4 * 81, 0, 81, 40))
