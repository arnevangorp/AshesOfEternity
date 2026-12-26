class_name MenuPicture
extends Node2D
## The picture behind the start screen: layers that drift apart a little, the traveler in the wind.
## Drawn by Tools/pixel_kit/build_title.py. Places are in picture pixels (1 = 2 pixels of the game).

const DIR := "res://assets/ui/menu/"
## picture, place, how much it moves, frames
const LAYERS := [["sky", Vector2(-20, -6), 1.0, 1], ["lands", Vector2(-30, 29), 2.4, 1], ["mist", Vector2(-50, 112), 4.0, 1], ["traveler", Vector2(62, 54), 5.0, 6], ["front", Vector2(-20, 76), 5.0, 1], ["arch", Vector2(-5, -10), 6.5, 1]]

var _sprites: Array[Sprite2D] = []
var _t := 0.0


func _ready() -> void:
	for l: Array in LAYERS:
		var s := Sprite2D.new()
		s.texture = load(DIR + l[0] + ".png")
		s.centered = false
		s.scale = Vector2(2, 2)
		s.hframes = l[3]
		if l[0] == "mist":
			s.modulate.a = 0.4
		add_child(s)
		_sprites.append(s)
	_process(0.0)


func _process(delta: float) -> void:
	_t += delta
	var sway := Vector2(sin(_t * 0.16), sin(_t * 0.11) * 0.3)
	for i in LAYERS.size():
		var l: Array = LAYERS[i]
		_sprites[i].position = ((l[1] as Vector2) * 2.0 + sway * float(l[2]) * 1.4).round()
		_sprites[i].frame = int(_t * 8.0) % int(l[3])
		if l[0] == "mist":
			_sprites[i].position.x += roundf(sin(_t * 0.07) * 40.0)
