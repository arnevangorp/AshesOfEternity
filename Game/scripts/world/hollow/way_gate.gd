extends "res://scripts/world/village_gate.gd"
## The big gate above the shore, the way up to the long road. A curtain of violet light hangs in it until all lanterns burn.

const GLOW := preload("res://assets/effects/fx_glow.png")
var _shine := Sprite2D.new()
var _t := 0.0


func _ready() -> void:
	super()
	_shine.texture = GLOW
	var m := CanvasItemMaterial.new()
	m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_shine.material = m
	_shine.position = Vector2(0, -80)
	_shine.scale = Vector2(4.6, 4.6)
	_shine.modulate = Color(0.75, 0.4, 1.0, 0.5)
	add_child(_shine)


func _process(delta: float) -> void:
	super(delta)
	_t += delta
	_shine.modulate.a = 0.46 + 0.10 * sin(_t * 2.1)


func open() -> void:
	if is_open:
		return
	super()
	_shine.modulate = Color(0.35, 0.95, 0.85, 0.5)
	for i in 3:
		Burst.spawn(get_parent(), position + Vector2(randf_range(-40, 40), -70), [Color("b070ee"), Color("e8c4ff"), Color("8ff8dc")][i], 40, 190.0, true)
	Audio.play("shrine", 0.0)
