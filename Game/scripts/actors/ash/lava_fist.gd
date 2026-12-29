class_name LavaFist
extends Node2D
## An arm of lava. It comes up out of the floor (a ring shows where), or it falls from the sky (its shadow grows). Both only hurt who still stands on the spot.

const TEX := preload("res://assets/effects/fx_lava_fist.png")
const COLORS := [Color("c8401e"), Color("f07a2a"), Color("ffb545")]
const RADIUS := 24.0

var wait := 0.8
var falls := false
var damage := 13.0
var _t := 0.0
var _done := false


static func rise(parent: Node, at: Vector2, p_wait: float, p_damage := 13.0) -> void:
	_make(parent, at, p_wait, p_damage, false)


static func fall(parent: Node, at: Vector2, p_wait: float, p_damage := 12.0) -> void:
	_make(parent, at, p_wait, p_damage, true)


static func _make(parent: Node, at: Vector2, p_wait: float, p_damage: float, p_falls: bool) -> void:
	var f := LavaFist.new()
	f.position = at.round()
	f.wait = p_wait
	f.damage = p_damage
	f.falls = p_falls
	f.add_to_group("projectiles")
	parent.add_child(f)


func _physics_process(delta: float) -> void:
	_t += delta
	if not _done and _t >= wait:
		_done = true
		Audio.play("fire_hit" if not falls else "slam", 0.25)
		Burst.spawn(get_parent(), position, Color("ffb04a"), 14, 120.0, true)
		var player: Player = get_tree().get_first_node_in_group("player")
		if player:
			var d := player.global_position - global_position
			if d.length() < 260.0:
				player.shake(2.0)
			if Vector2(d.x, d.y / PixelShapes.GROUND).length() < RADIUS + 4.0:
				player.take_hit(damage, d.normalized() * 150.0)
	if _t > wait + 0.62:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var s := Vector2(TEX.get_size())
	if not _done:
		var k := clampf(_t / wait, 0.0, 1.0)
		if falls:
			PixelShapes.disc(self, Vector2.ZERO, RADIUS * (0.4 + 0.6 * k), Color(0.10, 0.04, 0.12, 0.25 + 0.35 * k))
			PixelShapes.ring(self, Vector2.ZERO, RADIUS, Color(COLORS[1], 0.4 + 0.5 * k), 2.0)
			var left := wait - _t
			if left < 0.42:
				var y := -left / 0.42 * 460.0
				draw_texture_rect(TEX, Rect2(-s.x, y + 4.0, s.x * 2.0, -s.y * 2.0), false)      # upside down: the fist comes first
		else:
			PixelShapes.disc(self, Vector2.ZERO, RADIUS * k, Color(COLORS[0], 0.45))
			PixelShapes.ring(self, Vector2.ZERO, RADIUS, Color(COLORS[2] if int(_t * 14.0) % 2 else COLORS[1], 0.95), 2.0)
		return
	var u := _t - wait
	PixelShapes.disc(self, Vector2.ZERO, RADIUS * clampf((0.62 - u) * 4.0, 0.0, 1.0), Color(COLORS[1], 0.85))
	if falls:
		var gone := clampf((u - 0.18) / 0.3, 0.0, 1.0)      # it melts into the floor
		var h := roundf(s.y * (1.0 - gone))
		if h > 0.0:
			draw_texture_rect_region(TEX, Rect2(-s.x, 4.0 - h * 2.0, s.x * 2.0, h * 2.0), Rect2(0, s.y - h, s.x, h))
		return
	var up := smoothstep(0.0, 0.09, u) * (1.0 - smoothstep(0.34, 0.56, u))
	var tall := roundf(s.y * up)
	if tall > 0.0:
		draw_texture_rect_region(TEX, Rect2(-s.x, 4.0 - tall * 2.0, s.x * 2.0, tall * 2.0), Rect2(0, 0, s.x, tall))
