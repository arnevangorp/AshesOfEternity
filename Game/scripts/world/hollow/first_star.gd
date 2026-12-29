class_name FirstStar
extends Node2D
## The star over the altar in the room behind the slab. You touch it, it goes out, and what is left of it swallows the room (VorathFight does the rest).

const TEX := preload("res://assets/environment/hollowstar/star.png")
const GLOW := preload("res://assets/effects/fx_glow.png")
const HIGH := Vector2(0, -200)      # the star, seen from the spot in front of the altar

var reach := 62.0
## 0 = it shines, 1 = black.
var black := 0.0
## How far the dark has come out of it, in pixels of the game.
var dark := 0.0
var gone := false
var busy := false
var fight: Node
var _t := 0.0
var _shine := Sprite2D.new()


func _ready() -> void:
	add_to_group("interactable")
	_shine.texture = GLOW
	var m := CanvasItemMaterial.new()
	m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_shine.material = m
	_shine.position = HIGH
	add_child(_shine)


func prompt() -> String:
	return "" if gone or busy else "Touch the star"


func interact(_room: Node) -> void:
	busy = true
	fight.touch()


func _process(delta: float) -> void:
	_t += delta
	_shine.visible = not gone
	_shine.modulate = Color(0.55, 0.34, 1.0, (0.55 + 0.1 * sin(_t * 1.9)) * (1.0 - black))
	var s := 4.6 + 0.2 * sin(_t * 1.9)
	_shine.scale = Vector2(s, s)
	queue_redraw()


func _draw() -> void:
	if gone:
		return
	var at := HIGH + Vector2(0, roundf(sin(_t * 1.3) * 3.0) * 2.0 * (1.0 - black))
	if black < 1.0:
		draw_texture_rect_region(TEX, Rect2(at - Vector2(100, 100), Vector2(200, 200)), Rect2(int(_t * 8.0) % 12 * 100, 0, 100, 100), Color(1, 1, 1, 1.0 - black * 0.6))
	if black > 0.0:
		var r := 42.0 * black + dark
		PixelShapes.disc(self, at, r + 5.0, Color("f4dcff"), 1.0)
		PixelShapes.disc(self, at, r, Color("03020a"), 1.0)
