class_name ChainThrow
extends Node2D
## The blade of the Chain Sickle: flies out on its chain, sweeps past everything in front of you and comes back to the hand.

const OUT := 0.07
const SWEEP := 0.13
const BACK := 0.12
const LINK := [Color("d8cfe0"), Color("7d7190")]
const BLADE := preload("res://assets/weapons/chain_blade.png")

var player: Player
var reach := 90.0
var arc := 1.4
var turn := 1.0
var angle := 0.0
var _t := 0.0


static func spawn(p_player: Player, p_reach: float, p_arc: float, p_turn: float) -> void:
	var c := ChainThrow.new()
	c.player = p_player
	c.reach = p_reach
	c.arc = p_arc
	c.turn = p_turn
	c.angle = p_player.facing_vector().angle()
	c.z_index = -1 if p_player.facing == "up" else 1
	p_player.get_parent().add_child(c)
	p_player.weapon.self_modulate.a = 0.0


func _process(delta: float) -> void:
	_t += delta
	if _t >= OUT + SWEEP + BACK or not is_instance_valid(player) or player.state != Player.State.ATTACK:
		queue_free()
		return
	position = player.position + Vector2(0, -26) + Vector2.from_angle(angle) * 8.0
	queue_redraw()


func _exit_tree() -> void:
	if is_instance_valid(player):
		player.weapon.self_modulate.a = 1.0


## Where the blade is, measured from the hand.
func _tip() -> Vector2:
	var far := reach
	var a := angle - arc * 0.5 * turn
	if _t < OUT:
		far *= _t / OUT
	elif _t < OUT + SWEEP:
		a += arc * turn * (_t - OUT) / SWEEP
	else:
		a += arc * turn
		far *= 1.0 - (_t - OUT - SWEEP) / BACK
	return Vector2(cos(a), sin(a) * 0.8) * maxf(far, 6.0)


func _draw() -> void:
	var tip := _tip()
	var n := maxi(2, int(tip.length() / 5.0))
	var side := tip.orthogonal().normalized() * turn
	for i in n:
		var k := float(i) / n
		var at := (tip * k + side * sin(k * PI) * -9.0).round()
		draw_rect(Rect2(at - Vector2(2, 2), Vector2(4, 4)), LINK[1])
		if i % 2 == 0:
			draw_rect(Rect2(at - Vector2(1, 1), Vector2(2, 2)), LINK[0])
	draw_set_transform(tip.round(), tip.angle() + PI / 2.0, Vector2(turn, 1))
	draw_texture(BLADE, Vector2(-8, -30), Color.WHITE)
	draw_set_transform(Vector2.ZERO)
