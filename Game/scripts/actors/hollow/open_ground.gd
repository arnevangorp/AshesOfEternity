class_name OpenGround
extends Node2D
## The special of the Staff of Shadows. The staff goes into the ground, black opens around you, and the people in it stand up: they hold every enemy who is in it, and hit them. It walks with nobody, it stays where you opened it.

const TICK := 0.55
var data: Dictionary = {}
var t := 0.0
var _tick := 0.0
var _floor := DeadFx.Floor.new()
var _staff: Texture2D
var _ring := 0.0
var _folk: Array = []       # [enemy or null, spot, kind, side, seconds]


static func open(parent: Node, at: Vector2, p_data: Dictionary) -> void:
	var g := OpenGround.new()
	g.data = p_data
	g.position = at.round()
	parent.add_child(g)


func _ready() -> void:
	add_child(_floor)
	_floor.edge = DeadFx.BRIGHT
	_staff = load("res://assets/weapons/staff_shadows.png")
	Audio.play("slam")
	Audio.play("hole", 0.0)
	Burst.spawn(get_parent(), position, DeadFx.BRIGHT, 30, 160.0, true)
	for i in 5:
		var a := TAU * i / 5.0 + 0.6
		_folk.append([null, Vector2(cos(a), sin(a) * PixelShapes.GROUND) * float(data.ground_reach) * randf_range(0.45, 0.72), i, 1.0 if cos(a) < 0.0 else -1.0, -i * 0.09])


func _wide() -> float:
	var k := clampf(t / 0.4, 0.0, 1.0) * clampf((float(data.ground_time) - t) / 0.35, 0.0, 1.0)
	return float(data.ground_reach) * k * k * (3.0 - 2.0 * k)


func _physics_process(delta: float) -> void:
	t += delta
	_tick -= delta
	_floor.r = _wide()
	if t > float(data.ground_time):
		queue_free()
		return
	var hurts := _tick <= 0.0 and t > 0.45
	if hurts:
		_tick = TICK
	for n: Node2D in get_tree().get_nodes_in_group("hittable"):
		if DeadFx.flat(n.global_position - global_position).length() > _wide() + float(n.radius) * 0.4:
			continue
		if n is Enemy:
			if not n.is_boss():
				n.in_dark = n.held <= 0.0 or n.in_dark
				n.held = maxf(n.held, 0.2)
			if not _folk.any(func(f: Array) -> bool: return f[0] == n) and _folk.size() < 26:
				for side: float in [-1.0, 1.0]:
					_folk.append([n, Vector2.ZERO, randi() % 6, side, -0.06 * _folk.size() / 4.0])
		if hurts:
			n.take_hit(data.ground_damage)
	for f: Array in _folk:
		f[4] += delta
	_folk = _folk.filter(func(f: Array) -> bool: return not (f[0] != null and (not is_instance_valid(f[0]) or f[0].state == Enemy.State.DOWN)))
	queue_redraw()


func _draw() -> void:
	var over := clampf((float(data.ground_time) - t) / 0.3, 0.0, 1.0)
	var list: Array = []
	for f: Array in _folk:
		var at: Vector2 = f[1]
		if f[0] != null:
			at = f[0].global_position - global_position + Vector2(f[3] * (float(f[0].radius) + 13.0 + 2.0 * sin(t * 6.0 + f[2])), 2.0 * f[3])
		list.append([at, f])
	list.sort_custom(func(a: Array, b: Array) -> bool: return a[0].y < b[0].y)
	var s := DeadFx.FOLK_SIZE
	var drawn := false
	for q: Array in list:
		if q[0].y > 0.0 and not drawn:
			drawn = true
			_draw_staff()
		var f: Array = q[1]
		if f[4] <= 0.0:
			continue
		var up := minf(f[4] / 0.3, over)
		var pic := int(up * 3.99) if up < 1.0 else 10 + int(t * 8.0 + f[2]) % 4
		draw_set_transform(q[0].round(), 0.0, Vector2(-f[3], 1.0))
		draw_texture_rect_region(DeadFx.FOLK, Rect2(-24, -58, s.x, s.y), Rect2(pic * s.x, int(f[2]) * s.y, s.x, s.y))
	draw_set_transform(Vector2.ZERO)
	if not drawn:
		_draw_staff()
	for i in 14:      # the black breathes out
		var k := fmod(t * 0.7 + i * 0.071, 1.0)
		var a := i * 2.4
		var p := Vector2(cos(a), sin(a) * PixelShapes.GROUND) * _wide() * fmod(i * 0.37, 1.0) + Vector2(0, -k * 46.0)
		draw_rect(Rect2(p.round(), Vector2(2, 2)), Color(DeadFx.BRIGHT, 1.0 - k))


## It stands in the ground where you put it, the player has its shadow in his hand.
func _draw_staff() -> void:
	var deep := roundf(12.0 * clampf(t / 0.08, 0.0, 1.0))
	draw_texture_rect_region(_staff, Rect2(12, -46.0 - 12.0 + deep, 8, 46), Rect2(0, 0, 8, 46), Color(1.25, 1.15, 1.5))
