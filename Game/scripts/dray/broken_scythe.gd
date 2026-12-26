class_name BrokenScythe
extends Node2D
## Death was never the man, it was this. Lies on the floor after the last fight and beats like a heart until you pick it up.

const GLOW := preload("res://assets/effects/fx_glow.png")

var reach := 92.0
var taken := false
var _t := 0.0
var _light := Sprite2D.new()


func _ready() -> void:
	add_to_group("interactable")
	_light.texture = GLOW
	_light.material = CanvasItemMaterial.new()
	_light.material.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_light.scale = Vector2(2.6, 1.9)
	add_child(_light)


func prompt() -> String:
	return "" if taken else "Pick up the scythe"


func interact(room: Node) -> void:
	if taken:
		return
	taken = true
	room.take_scythe()


func _process(delta: float) -> void:
	_t += delta
	var p := fposmod(_t * 0.8, 1.0)
	var beat := maxf(exp(-p * 7.0), exp(-absf(p - 0.24) * 12.0) * 0.8)
	_light.modulate = Color(0.72, 0.5, 1.0, 0.35 + 0.65 * beat)
	if Engine.get_process_frames() % 9 == 0:
		Burst.spawn(get_parent(), global_position + Vector2(randf_range(-60, 60), randf_range(-20, 24)), Color("cfa8ff"), 1, 14.0, true)
