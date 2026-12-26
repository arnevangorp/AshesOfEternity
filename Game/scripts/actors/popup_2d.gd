class_name Popup2D
extends Node2D
## Floating number or word in the world.

const FONT := preload("res://assets/fonts/body_jersey15.ttf")
var _text := ""
var _color := Color.WHITE
var _t := 0.0
var _stay := 0.8


static func spawn(parent: Node, at: Vector2, text: String, color: Color, stay := 0.8) -> void:
	if not Settings.damage_numbers and stay < 1.0:
		return
	var p := Popup2D.new()
	p.position = at + Vector2(randi_range(-5, 5), 0)
	p._text = text
	p._color = color
	p.z_index = 20
	p._stay = stay
	parent.add_child(p)


func _process(delta: float) -> void:
	_t += delta
	position.y -= delta * 26.0 * maxf(0.0, 1.0 - _t)
	modulate.a = clampf((_stay - _t) * 4.0, 0.0, 1.0)
	if _t > _stay:
		queue_free()


func _draw() -> void:
	var w := FONT.get_string_size(_text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x
	var at := Vector2(-roundf(w / 2.0), 0)
	for o in [Vector2(1, 0), Vector2(-1, 0), Vector2(0, 1), Vector2(0, -1)]:
		draw_string(FONT, at + o, _text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color("1b1628"))
	draw_string(FONT, at, _text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, _color)
