class_name HangingWife
extends Node2D
## The old man's wife in the dead tree: asleep, held by chains, a little above the ground.

const CHAIN := preload("res://assets/environment/missions/chain.png")
const UP := 34.0             # how high her feet are
const ROPE := 236.0          # up to the branch
var errands: Errands
var reach := 74.0
var _body := AnimatedSprite2D.new()
var _t := 0.0
var _up := UP
var _slack := 0.0


func _ready() -> void:
	add_to_group("interactable")
	var meta: Dictionary = Game.read_json("res://assets/characters/npcs/npc_marla/npc_marla.json")
	_body.sprite_frames = load("res://assets/characters/npcs/npc_marla/npc_marla_frames.tres")
	_body.animation = "idle_side"
	_body.centered = false
	_body.offset = -Vector2(meta.foot[0], meta.foot[1])
	_body.modulate = Color(0.78, 0.8, 0.98)
	add_child(_body)


func prompt() -> String:
	return "Take her down" if errands and errands.is_free() else ""


func interact(_room: Node) -> void:
	remove_from_group("interactable")
	errands.free_her(self)


func let_down() -> void:
	for i in 3:
		Audio.play("chain")
		Burst.spawn(get_parent(), position + Vector2(randf_range(-10, 10), -UP - 58.0), Color("d6d2e6"), 12, 100.0)
		await get_tree().create_timer(0.28, false).timeout
	Audio.play("chain", 0.0)
	var t := create_tween()
	t.tween_property(self, "_slack", 1.0, 0.35)
	t.parallel().tween_property(self, "_up", 0.0, 1.1).set_ease(Tween.EASE_IN).set_trans(Tween.TRANS_QUAD)
	t.parallel().tween_property(_body, "modulate", Color.WHITE, 1.4)
	await t.finished
	Burst.spawn(get_parent(), position, Color("cfc8dc"), 12, 50.0)


func _process(delta: float) -> void:
	_t += delta
	var sway := sin(_t * 0.9) * 2.0 * (_up / UP)
	_body.position = Vector2(roundf(sway), -roundf(_up))
	_body.rotation = sin(_t * 0.9) * 0.03 * (_up / UP)
	queue_redraw()


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -1), 10.0)
	var top := -ROPE
	for side: float in [-1.0, 1.0]:
		var from := Vector2(side * 8.0 + _body.position.x, _body.position.y - 34.0)
		var to := Vector2(side * 15.0, top)
		var n := int((from.y - to.y) / 12.0)
		for i in n:
			if _slack > 0.0 and float(i) / n < _slack * 0.8:
				continue
			var at := from.lerp(to, float(i) / n)
			draw_texture(CHAIN, (at - Vector2(3, 12)).round(), Color(0.8, 0.8, 0.95))
