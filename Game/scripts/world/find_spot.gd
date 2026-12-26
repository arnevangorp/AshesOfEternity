class_name FindSpot
extends Node2D
## Something of the missions after the King that lies somewhere: an arrow with a note, a piece of a crown, a cold flame.
## Come close and somebody tries to stop you. When they all kneel you can take it.

const GLOW := preload("res://assets/effects/fx_glow.png")
const NEAR := 128.0
var errands: Errands
var row: Dictionary
var reach := 46.0
var foes: Array[Enemy] = []
var awake := false
var _t := 0.0
var _tex: Texture2D
var _frames := 1


func _ready() -> void:
	add_to_group("interactable")
	_tex = load("res://assets/environment/missions/%s.png" % row.find)
	_frames = 4 if row.find == "cold_flame" else 1


func is_free() -> bool:
	return awake and foes.size() == row.foes.size() and foes.all(func(e: Enemy) -> bool: return e.state == Enemy.State.DOWN)


func prompt() -> String:
	return row.label if is_free() else ""


func interact(_room: Node) -> void:
	remove_from_group("interactable")
	errands.found(self)


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	var cold: bool = row.find == "cold_flame"
	var c := Color(0.5, 0.86, 1.0) if cold or row.find == "marla_arrow" else Color(1.0, 0.82, 0.45)
	var s := (3.4 if cold else 2.2) + 0.25 * sin(_t * 2.2)
	draw_texture_rect(GLOW, Rect2(-GLOW.get_size() * s / 2.0 + Vector2(0, -18), GLOW.get_size() * s), false, Color(c, 0.34))
	var w := _tex.get_width() / _frames
	var size := Vector2(w, _tex.get_height()) * 2.0
	PixelShapes.shadow(self, Vector2(0, -1), w * 0.6)
	var up := 6.0 + roundf(2.0 * sin(_t * 1.6)) if row.find != "marla_arrow" else 0.0
	draw_texture_rect_region(_tex, Rect2(Vector2(-size.x / 2.0, -size.y - up).round(), size), Rect2(int(_t * 7.0) % _frames * w, 0, w, _tex.get_height()))
	for i in 3:      # a few quiet specks, so that you notice it when you walk by
		var k := fmod(_t * 0.45 + i / 3.0, 1.0)
		draw_rect(Rect2(Vector2(sin(i * 2.1 + _t) * 12.0, -14.0 - k * 34.0).round(), Vector2(2, 2)), Color(c, 1.0 - k))
