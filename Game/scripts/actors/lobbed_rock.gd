class_name LobbedRock
extends Node2D
## A rock that flies in an arc (or falls from above) and hurts where it lands. The ring shows the landing spot.

var from := Vector2.ZERO
var start_height := 40.0
var flight := 0.8
var peak := 50.0
var radius := 16.0
var damage := 8.0
var big := false
var _t := 0.0
var _tex: Texture2D


static func throw(parent: Node, p_from: Vector2, p_to: Vector2, height: float, p_flight: float, p_radius: float, p_damage: float, p_big := false, p_peak := 50.0) -> LobbedRock:
	var r := LobbedRock.new()
	r.from = p_from
	r.position = p_to
	r.start_height = height
	r.flight = p_flight
	r.radius = p_radius
	r.damage = p_damage
	r.big = p_big
	r.peak = p_peak
	r._tex = load("res://assets/effects/fx_rock_%s.png" % ("big" if p_big else "small"))
	r.add_to_group("projectiles")
	r.z_index = 3
	parent.add_child(r)
	return r


func _physics_process(delta: float) -> void:
	_t += delta
	if _t >= flight:
		Burst.spawn(get_parent(), position, Color("b8b0c4"), 16 if big else 8, radius * 3.0)
		Audio.play("slam" if big else "hit")
		var player: Player = get_tree().get_first_node_in_group("player")
		if player:
			var d := player.global_position - global_position
			if big:
				player.shake(2.0)
			if Vector2(d.x, d.y / PixelShapes.GROUND).length() < radius + 6.0:
				player.take_hit(damage, d.normalized() * 120.0)
		queue_free()
	queue_redraw()


func _draw() -> void:
	var k := clampf(_t / flight, 0.0, 1.0)
	PixelShapes.ring(self, Vector2.ZERO, radius, Color("e0d2e6", 0.35 + 0.45 * k))
	PixelShapes.disc(self, Vector2.ZERO, radius * k * 0.8, Color(0.05, 0.04, 0.1, 0.35))
	var at := (from - position) * (1.0 - k)
	at.y -= start_height * (1.0 - k) + 4.0 * peak * k * (1.0 - k)
	draw_texture(_tex, (at - _tex.get_size() / 2.0).round())
