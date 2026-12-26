class_name GoldenStone
extends Node2D
## The golden stone in the gold cave. It can be taken when the one who guards it kneels.

const TEX := preload("res://assets/environment/missions/golden_stone.png")
const GLOW := preload("res://assets/effects/fx_glow.png")
var errands: Errands
var reach := 52.0
var _t := 0.0


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "Take the golden stone" if errands and errands.stone_is_free() else ""


func interact(_room: Node) -> void:
	remove_from_group("interactable")
	errands.take_stone(self)


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	var s := 4.6 + 0.4 * sin(_t * 2.0)
	draw_texture_rect(GLOW, Rect2(-GLOW.get_size() * s / 2.0 + Vector2(0, -30), GLOW.get_size() * s), false, Color(1.0, 0.82, 0.4, 0.42))
	PixelShapes.shadow(self, Vector2(0, -2), 30.0)
	draw_texture_rect_region(TEX, Rect2(-34, -60, 68, 60), Rect2(int(_t * 3.0) % 4 * 34, 0, 34, 30))
