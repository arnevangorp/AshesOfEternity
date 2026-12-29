class_name FlamePuff
extends Node2D
## One lick of flame out of the furnace. Only to look at: the furnace itself decides whom it burns.

const COLORS := [Color("fff0b4"), Color("ffc250"), Color("fb7a22"), Color("c93820"), Color("6a3444")]
var velocity := Vector2.ZERO
var _t := 0.0
var _turn := randf() * TAU


static func blow(parent: Node, at: Vector2, p_velocity: Vector2) -> void:
	var p := FlamePuff.new()
	p.position = at
	p.velocity = p_velocity
	p.z_index = 4
	parent.add_child(p)


func _process(delta: float) -> void:
	_t += delta
	velocity *= 1.0 - 1.1 * delta
	position += velocity * delta
	if _t > 0.62:
		queue_free()
	queue_redraw()


func _draw() -> void:
	var k := _t / 0.62
	var r := 4.0 + 11.0 * k if k < 0.7 else 40.0 * (1.0 - k)
	var level := mini(4, int(k * 5.0))
	for i in 4:      # a lick of flame is a few big pixels blocks that lie over each other
		var at := (Vector2.from_angle(_turn + i * 1.7) * r * 0.55 + velocity.normalized() * (i - 1.5) * r * 0.5).round()
		PixelShapes.disc(self, at, roundf(r * (0.75 - 0.1 * i)), Color(COLORS[maxi(0, level - i % 2)], 0.75 - 0.45 * k), 0.8)
	if k < 0.6:
		PixelShapes.disc(self, Vector2.ZERO, roundf(r * 0.5), Color(COLORS[maxi(0, level - 1)], 0.9), 0.8)
