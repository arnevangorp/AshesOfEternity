class_name WeaponDrop
extends Node2D
## A weapon that stands in the ground after a boss fight. Take it once.

signal taken

const GLOW := preload("res://assets/effects/fx_glow.png")
## Weapons that stand on their shaft, the head up.
const UPRIGHT := ["scythe", "halberd", "staff_shadows", "post_stamp", "last_lantern"]

var weapon_id := ""
var reach := 46.0
var _t := 0.0
var _tex: Texture2D


static func spawn(parent: Node, at: Vector2, id: String) -> WeaponDrop:
	var d := WeaponDrop.new()
	d.weapon_id = id
	d.position = at
	d._tex = load("res://assets/weapons/%s.png" % id)
	parent.add_child(d)
	d.add_to_group("interactable")
	return d


func prompt() -> String:
	return "Take the %s" % Game.weapon_name(weapon_id)


func interact(room: Node) -> void:
	Burst.spawn(get_parent(), position + Vector2(0, -30), Color("b4d468"), 26, 90.0, true)
	room.found_weapon(weapon_id)
	taken.emit()
	queue_free()


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


## Blade down, a third of it in the stone. It falls from above in the first moment.
func _draw() -> void:
	if weapon_id in UPRIGHT:
		_draw_upright()
		return
	var size := _tex.get_size() * 2.0
	var show := roundf(size.y * 0.72)
	var fall := roundf(maxf(0.0, 1.0 - _t * 3.0) * 160.0)
	var s := 3.0 + 0.2 * sin(_t * 2.4)
	draw_texture_rect(GLOW, Rect2(-GLOW.get_size() * s / 2.0 + Vector2(0, -34), GLOW.get_size() * s), false, Color(0.62, 0.85, 0.42, 0.34))
	PixelShapes.shadow(self, Vector2(0, -1), 16.0)
	draw_set_transform(Vector2(0, -fall), 0.0, Vector2(1, -1))
	draw_texture_rect_region(_tex, Rect2(-size.x / 2.0, 0.0, size.x, show), Rect2(0, _tex.get_height() * 0.28, _tex.get_width(), _tex.get_height() * 0.72))
	draw_set_transform(Vector2.ZERO)


func _draw_upright() -> void:
	var size := _tex.get_size() * 2.0
	var s := 3.4 + 0.2 * sin(_t * 2.4)
	var fall := roundf(maxf(0.0, 1.0 - _t * 3.0) * 160.0)
	draw_texture_rect(GLOW, Rect2(-GLOW.get_size() * s / 2.0 + Vector2(0, -56), GLOW.get_size() * s), false, Color(0.72, 0.64, 1.0, 0.4))
	PixelShapes.shadow(self, Vector2(0, -1), 14.0)
	draw_texture_rect_region(_tex, Rect2(-size.x / 2.0, -size.y * 0.92 - fall, size.x, size.y * 0.92), Rect2(0, 0, _tex.get_width(), _tex.get_height() * 0.92))
