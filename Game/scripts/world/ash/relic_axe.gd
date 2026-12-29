extends Node2D
## The axe that stands in the ice, at the end of the cold cave. Take it once.

const GLOW := preload("res://assets/effects/fx_glow.png")

@export var weapon_id := "water_axe"
var reach := 74.0
var _t := 0.0
@onready var sprite: Sprite2D = $Sprite


func _ready() -> void:
	add_to_group("interactable")
	sprite.visible = weapon_id not in Game.progress.weapons


func prompt() -> String:
	return "Take the %s" % Game.weapon_name(weapon_id).trim_prefix("The ") if sprite.visible else ""


func interact(level: Node) -> void:
	if not sprite.visible:
		return
	sprite.hide()
	Audio.play("gather")
	for i in 3:
		Burst.spawn(get_parent(), position + Vector2(0, -60 - i * 20), [Color("ecfaf8"), Color("80b0c8"), Color("bfe6f4")][i], 26, 120.0, true)
	level.found_weapon(weapon_id)


func _process(delta: float) -> void:
	_t += delta
	queue_redraw()


func _draw() -> void:
	if sprite.visible:
		var s := 3.4 + 0.25 * sin(_t * 2.0)
		draw_texture_rect(GLOW, Rect2(-GLOW.get_size() * s / 2.0 + Vector2(0, -86), GLOW.get_size() * s), false, Color(0.55, 0.85, 1.0, 0.34))
