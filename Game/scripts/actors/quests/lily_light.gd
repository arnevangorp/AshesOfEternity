class_name LilyLight
extends Node2D
## The special of the Last Lantern: a circle of warm light. In it normal enemies fall asleep, bosses are only hurt, and you slowly get your health back.

const GLOW := preload("res://assets/effects/fx_glow.png")
const LAMP := preload("res://assets/environment/quests/thing_lantern.png")
var data: Dictionary = {}
var t := 0.0
var _tick := 0.0


static func shine(parent: Node, at: Vector2, p_data: Dictionary) -> void:
	var l := LilyLight.new()
	l.data = p_data
	l.position = at.round()
	parent.add_child(l)


func _ready() -> void:
	Audio.play("shrine", 0.0)
	Audio.play("heal", 0.0)
	Burst.spawn(get_parent(), position + Vector2(0, -30), Color("ffe6ac"), 34, 150.0, true)


func _wide() -> float:
	var k := clampf(t / 0.45, 0.0, 1.0) * clampf((float(data.light_time) - t) / 0.4, 0.0, 1.0)
	return float(data.light_reach) * k * k * (3.0 - 2.0 * k)


func _physics_process(delta: float) -> void:
	t += delta
	_tick -= delta
	if t > float(data.light_time):
		queue_free()
		return
	var now := _tick <= 0.0 and t > 0.4
	if now:
		_tick = 0.6
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):
		if e.state == Enemy.State.DOWN or DeadFx.flat(e.global_position - global_position).length() > _wide():
			continue
		if e.is_boss():
			if now:
				e.take_hit(data.light_damage)
		else:
			if not e.asleep:
				Burst.spawn(get_parent(), e.position + Vector2(0, -30), Color("ffe6ac"), 8, 40.0, true)
			e.asleep = true
			e.held = maxf(e.held, 0.3)
	for n: Node2D in get_tree().get_nodes_in_group("hittable"):
		if not n is Enemy and now and DeadFx.flat(n.global_position - global_position).length() < _wide():
			n.take_hit(data.light_damage)
	var p: Player = get_tree().get_first_node_in_group("player")
	if p and now and p.state != Player.State.DOWN and DeadFx.flat(p.global_position - global_position).length() < _wide() and p.health < Player.MAX_HEALTH:
		p.health = minf(Player.MAX_HEALTH, p.health + float(data.light_heal))
		p.stats_changed.emit()
		Burst.spawn(get_parent(), p.position + Vector2(0, -20), Color("b8f0a0"), 4, 40.0, true)
	queue_redraw()


func _draw() -> void:
	var r := _wide()
	if r < 4.0:
		return
	for i in 4:
		var q := r * (1.15 - i * 0.26)
		draw_texture_rect(GLOW, Rect2(Vector2(-q, -q * PixelShapes.GROUND) * 1.3, Vector2(q, q * PixelShapes.GROUND) * 2.6), false, Color(1.0, 0.88, 0.6, 0.34))
	PixelShapes.ring(self, Vector2.ZERO, r, Color("ffe6ac"), 2.0)
	for i in 16:
		var k := fmod(t * 0.4 + i * 0.0625, 1.0)
		var at := Vector2(cos(i * 2.4), sin(i * 2.4) * PixelShapes.GROUND) * r * fmod(i * 0.37 + 0.2, 1.0) + Vector2(sin(t * 2.0 + i) * 5.0, -k * 50.0)
		draw_rect(Rect2(at.round(), Vector2(2, 2)), Color(1.0, 0.97, 0.85, 1.0 - k))
	draw_texture_rect(LAMP, Rect2(14, -40.0 + roundf(sin(t * 3.0) * 2.0), 17, 26), false, Color(1.2, 1.15, 1.0))
	for e: Enemy in get_tree().get_nodes_in_group("enemies"):      # they sleep
		if e.asleep and e.state != Enemy.State.DOWN:
			for i in 3:
				var k := fmod(t * 0.6 + i * 0.33, 1.0)
				draw_string(UiKit.BODY, e.global_position - global_position + Vector2(6.0 + k * 12.0, -minf(e.visual.body_size().y, 90.0) - k * 18.0), "z", HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color(1, 1, 1, 1.0 - k))
