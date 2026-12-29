class_name CrackLine
extends Node2D
## A crack that runs over the floor from the sword of the Magma Knight. First it only glows, then it bursts, one piece after the other.

const COLORS := [Color("7a2430"), Color("ff7a26"), Color("ffe08a")]

var dir := Vector2.DOWN
var reach := 260.0
var damage := 13.0
var _points: PackedVector2Array = []
var _t := 0.0
var _burst := 0


static func run(parent: Node, at: Vector2, p_dir: Vector2, p_reach := 260.0, p_damage := 13.0) -> void:
	var c := CrackLine.new()
	c.position = at
	c.dir = p_dir.normalized()
	c.reach = p_reach
	c.damage = p_damage
	c.z_index = -1
	c.add_to_group("projectiles")
	parent.add_child(c)


func _ready() -> void:
	var n := int(reach / 13.0)
	for i in n + 1:
		var p := dir * reach * i / float(n)
		p.y *= 0.86
		_points.append((p + Vector2(randf_range(-5, 5), randf_range(-3, 3)) * minf(1.0, i * 0.5)).round())


func _physics_process(delta: float) -> void:
	_t += delta
	while _burst < _points.size() / 3 and _t > 0.34 + _burst * 0.075:
		_burst += 1
		var at := position + _points[mini(_points.size() - 1, _burst * 3)]
		GroundFire.light(get_parent(), at, 0.75, damage, 17.0)
		if _burst % 2:
			Burst.spawn(get_parent(), at, Color("ff9a3c"), 7, 80.0, true)
		if _burst == 1:
			Audio.play("fire", 0.1)
	if _t > 1.6:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var n := clampi(int(_t / 0.22 * _points.size()), 2, _points.size())
	var a := clampf((1.6 - _t) * 2.0, 0.0, 1.0)
	for i in 3:
		draw_polyline(_points.slice(0, n), Color(COLORS[i], a), [8.0, 4.0, 2.0][i])
