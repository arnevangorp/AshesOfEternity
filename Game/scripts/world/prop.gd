@tool
class_name Prop
extends StaticBody2D
## A solid thing in an outdoor level or a house. One scene per prop in scenes/props.
## The foot of the thing is at the origin, so it sorts correctly in front of and behind characters.

const SHADE := Color(0.17, 0.13, 0.36, 0.34)

@export var flip := false:
	set(value):
		flip = value
		if is_node_ready():
			_mirror()
## Turns see-through while the player stands behind it.
@export var fades := false
## Shadow on the ground: "" none, "round" an oval, "house" a band along the wall and to the right, "soft" a thin line.
@export var shadow := ""

var _mirrored := false
var _player: Player


func _ready() -> void:
	_mirror()
	set_process(fades and not Engine.is_editor_hint())


func picture_size() -> Vector2:
	var s: Sprite2D = $Sprite
	return s.texture.get_size() * s.scale


func _mirror() -> void:
	if flip == _mirrored:
		return
	_mirrored = flip
	for n: Node in get_children():
		if n is Sprite2D:
			n.flip_h = flip
		if n is Node2D:
			n.position.x = -n.position.x


func _process(delta: float) -> void:
	if _player == null:
		_player = get_tree().get_first_node_in_group("player")
		return
	var size := picture_size()
	var d := _player.global_position - global_position
	var hidden := d.y < -14.0 and d.y > -size.y + 30.0 and absf(d.x) < size.x * 0.5 - 14.0
	modulate.a = move_toward(modulate.a, 0.45 if hidden else 1.0, delta * 4.0)


## Shadows are drawn in the same big pixels as the art.
func _draw() -> void:
	if shadow == "":
		return
	var w := picture_size().x
	match shadow:
		"house":
			draw_rect(Rect2(-w / 2 + 22, -16, w - 40, 14), SHADE)
			for i in 14:
				draw_rect(Rect2(w / 2 - 20, -42 + i * 2, 10 + i, 2), SHADE)
		"soft":
			draw_rect(Rect2(-w / 2 + 2, -2, w, 6), SHADE)
		_:
			var rx := minf(w * 0.48, 92.0)
			var ry := maxf(4.0, rx * 0.22)
			var y := -ry
			while y <= ry:
				var half := roundf(rx * sqrt(maxf(0.0, 1.0 - (y / ry) * (y / ry))) / 2.0) * 2.0
				if half > 0.0:
					draw_rect(Rect2(6.0 - half, roundf((y - 4.0) / 2.0) * 2.0, half * 2.0, 2), SHADE)
				y += 2.0
