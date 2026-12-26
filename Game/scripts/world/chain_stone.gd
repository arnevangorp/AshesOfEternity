class_name ChainStone
extends StaticBody2D
## One of the three stones at the Lily Grave that hold Marla's chains. Hit it until it breaks.

signal broke(stone: ChainStone)

const TEX := preload("res://assets/environment/missions/chain_stone.png")
const CHAIN := preload("res://assets/environment/missions/chain.png")
const FULL := 90.0
var radius := 15.0
var health := FULL
## Where the chain goes to (in the world).
var to := Vector2.ZERO
var locked := true
var _shake := 0.0
var _t := 0.0


func _ready() -> void:
	add_to_group("hittable")
	var c := CollisionShape2D.new()
	var s := CircleShape2D.new()
	s.radius = 14.0
	c.shape = s
	c.position.y = -6
	add_child(c)


func is_broken() -> bool:
	return health <= 0.0


func take_hit(amount: float, _knock := Vector2.ZERO) -> bool:
	if is_broken():
		return false
	_shake = 0.2
	if locked:      # the ghosts of the first wave still hold it
		Popup2D.spawn(get_parent(), position + Vector2(0, -76), "The grey ones hold it", Color("a7e6f0"), 1.2)
		Audio.play("deny")
		return true
	health -= amount
	Popup2D.spawn(get_parent(), position + Vector2(0, -70), str(roundi(amount)), Color("fff2d8"))
	Burst.spawn(get_parent(), position + Vector2(0, -34), Color("b69ad0"), 9, 80.0)
	if is_broken():
		fall()
		Audio.play("chain", 0.0)
		Audio.play("slam")
		Burst.spawn(get_parent(), position + Vector2(0, -24), Color("a7e6f0"), 36, 150.0)
		broke.emit(self)
	return true


func fall() -> void:
	health = 0.0
	remove_from_group("hittable")


func _process(delta: float) -> void:
	_t += delta
	_shake = maxf(0.0, _shake - delta)
	queue_redraw()


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -2), 24.0)
	var f := 2 if is_broken() else 1 if health < FULL * 0.6 else 0
	var x := roundf(sin(_t * 70.0) * 2.0) if _shake > 0.0 else 0.0
	draw_texture_rect_region(TEX, Rect2(-30.0 + x, -64, 60, 68), Rect2(f * 30, 0, 30, 34))
	if is_broken():
		return
	var from := Vector2(0, -56)
	var end := to - position
	var n := int(from.distance_to(end) / 11.0)
	var turn := from.angle_to_point(end) + PI / 2.0
	for i in n:      # hangs a little in the middle
		var k := float(i) / n
		var at := from.lerp(end, k) + Vector2(0, sin(k * PI) * (18.0 + sin(_t * 1.3) * 1.5))
		draw_set_transform(at.round(), turn)
		draw_texture(CHAIN, Vector2(-3, -6), Color(0.72, 0.74, 0.94, 0.95 if locked else 0.8))
	draw_set_transform(Vector2.ZERO)
