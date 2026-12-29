class_name DropLight
extends Node2D
## A small blue light on somebody who kneels: he left something behind. Walk up and take it. See Drops.

const PALE := Color("d8f4ff")
const BLUE := Color("6fb8ff")
const DEEP := Color("3a6ae0")

var kind := "weapon"       # weapon or outfit
var id := ""
var owner_name := ""
var reach := 40.0
var _t := 0.0
var _motes: Array = []
var _taken := false


func _ready() -> void:
	add_to_group("interactable")
	add_to_group("drops")
	z_index = 3
	for i in 5:
		_motes.append([randf(), randf_range(-7.0, 7.0)])


func prompt() -> String:
	return "" if _taken else "Take what he left"


func interact(room: Node) -> void:
	if _taken:
		return
	_taken = true
	remove_from_group("drops")
	Burst.spawn(get_parent(), position + Vector2(0, -18), PALE, 22, 80.0, true)
	Drops.forget(self)
	if room is Level:
		if kind == "outfit":
			room.found_outfit(id)
		else:
			room.found_weapon(id)
	else:
		room.player.give_weapon(id)
	queue_free()


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	var come := minf(1.0, _t * 1.6)
	var beat := 0.75 + 0.25 * sin(_t * 2.6)
	var at := Vector2(0, -16)
	for i in 4:
		PixelShapes.disc(self, at, (28.0 - i * 6.5) * come, Color(DEEP if i < 2 else BLUE, (0.11 + 0.10 * i) * beat), 0.9)
	# a thin ray that stands on it, brightest at the foot
	for i in 15:
		var y := at.y - 4.0 - i * 4.0
		draw_rect(Rect2(-1, y - 4.0, 2, 4), Color(BLUE.lerp(PALE, 0.4), (0.85 - i * 0.056) * beat * come))
	draw_rect(Rect2(-3, at.y - 1, 6, 2), PALE)
	PixelShapes.disc(self, at, 4.0 * come, Color(PALE, 0.9), 1.0)
	draw_rect(Rect2(-1, at.y - 3, 2, 6), PALE)
	if fmod(_t, 1.7) < 0.24:      # a glint now and then, so you see it from afar
		draw_rect(Rect2(-9, at.y, 18, 1), Color(PALE, 0.8))
		draw_rect(Rect2(0, at.y - 9, 1, 18), Color(PALE, 0.8))
	for m: Array in _motes:
		m[0] += get_process_delta_time() * 0.42
		if m[0] > 1.0:
			m[0] = 0.0
			m[1] = randf_range(-8.0, 8.0)
		draw_rect(Rect2((Vector2(m[1] + sin(_t * 2.0 + m[1]) * 2.0, at.y + 6.0 - m[0] * 38.0)).round(), Vector2(2, 2)), Color(PALE, sin(m[0] * PI) * 0.8 * come))
