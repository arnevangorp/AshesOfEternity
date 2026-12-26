class_name GroundBlast
extends Node2D
## Telegraphed circle on the floor that goes off after a delay. Used for slams and pillars.

const COLORS := {"stone": Color("d9c7de"), "fire": Color("f08a44"), "soul": Color("8fd6de"), "light": Color("f8dc94"), "shade": Color("b088e0")}

var radius := 40.0
var damage := 10.0
var delay := 0.8
var color := Color.WHITE
var pillar := false
var _t := 0.0
var _done := false


static func spawn(parent: Node, at: Vector2, p_radius: float, p_damage: float, p_delay: float, p_color: String, p_pillar := false) -> GroundBlast:
	var b := GroundBlast.new()
	b.position = at
	b.radius = p_radius
	b.damage = p_damage
	b.delay = p_delay
	b.color = COLORS.get(p_color, COLORS.stone)
	b.pillar = p_pillar
	b.add_to_group("projectiles")
	parent.add_child(b)
	return b


func _physics_process(delta: float) -> void:
	_t += delta
	if not _done and _t >= delay:
		_done = true
		_explode()
	if _t > delay + 0.35:
		queue_free()
	queue_redraw()


func _explode() -> void:
	if damage > 0.0:
		Audio.play("slam")
	Burst.spawn(get_parent(), position, color, 18, radius * 2.6)
	var player: Player = get_tree().get_first_node_in_group("player")
	if player == null:
		return
	if damage > 0.0:
		player.shake(5.0 if not pillar else 2.5)
	var d := player.global_position - global_position
	if damage > 0.0 and Vector2(d.x, d.y / PixelShapes.GROUND).length() < radius + 6.0:      # 0 = only a warning
		player.take_hit(damage, d.normalized() * 170.0)


func _draw() -> void:
	if not _done:
		var k := clampf(_t / delay, 0.0, 1.0)
		PixelShapes.disc(self, Vector2.ZERO, radius * k, Color(color, 0.16))
		PixelShapes.ring(self, Vector2.ZERO, radius, Color(color, 0.45 + 0.4 * k))
		return
	var f := (_t - delay) / 0.35
	PixelShapes.ring(self, Vector2.ZERO, radius * (0.7 + 0.4 * f), Color(color.lightened(0.3), 1.0 - f), 2.0)
	if pillar:
		var w := roundf(radius * 0.7 * (1.0 - f))
		draw_rect(Rect2(-w, -150, w * 2.0, 150), Color(color, 0.45 * (1.0 - f)))
		draw_rect(Rect2(-roundf(w * 0.5), -150, roundf(w * 0.5) * 2.0, 150), Color(color.lightened(0.5), 0.8 * (1.0 - f)))
