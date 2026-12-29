class_name HollowLantern
extends StaticBody2D
## A lantern on the shore. The undead blew it out. When nobody of them stands around it any more, you can light it again. Quest kind "lanterns".

signal freed(who: HollowLantern)

const GLOW := preload("res://assets/effects/fx_glow.png")

var tied := true              # true = it is out
var reach := 46.0
var _ward := Rect2()
var _light := Sprite2D.new()
var _pool := Sprite2D.new()
@onready var sprite: Sprite2D = $Sprite


func _ready() -> void:
	add_to_group("lanterns")
	add_to_group("interactable")
	_ward = get_meta("room") if has_meta("room") else Rect2(position - Vector2(160, 120), Vector2(320, 240))
	for s: Sprite2D in [_light, _pool]:
		s.texture = GLOW
		var m := CanvasItemMaterial.new()
		m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
		s.material = m
		s.modulate = Color(0.35, 0.95, 0.85, 0.0)
		s.z_index = 2
		add_child(s)
	_light.position = Vector2(16, -62)
	_light.scale = Vector2(2.6, 2.6)
	_pool.position = Vector2(12, 0)
	_pool.scale = Vector2(3.4, 1.9)


func _guards() -> Array:
	return get_tree().get_nodes_in_group("enemies").filter(func(e: Enemy) -> bool: return e.state != Enemy.State.DOWN and _ward.has_point(e.position))


func prompt() -> String:
	if not tied:
		return ""
	return "Light the lantern" if _guards().is_empty() else "Not while the undead are here"


func interact(_room: Node) -> void:
	if not tied:
		return
	if not _guards().is_empty():
		Audio.play("deny")
		return
	untie()
	Audio.play("fire")
	Audio.play("shrine", 0.05)
	Burst.spawn(get_parent(), position + Vector2(16, -62), Color("8ff8dc"), 30, 110.0, true)
	freed.emit(self)


func untie() -> void:
	tied = false
	sprite.frame = 1
	var t := create_tween()
	t.tween_property(_light, "modulate:a", 0.75, 0.5)
	t.parallel().tween_property(_pool, "modulate:a", 0.42, 0.8)
