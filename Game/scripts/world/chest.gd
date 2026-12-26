extends StaticBody2D
## A chest with a weapon, or with clothes when outfit_id is filled in. Stays open once the player owns what was in it.

@export var weapon_id := "battle_axe"
@export var outfit_id := ""
@export var reach := 42.0
var is_open := false
var _t := 0.0


func _ready() -> void:
	add_to_group("interactable")
	if (outfit_id in Game.progress.outfits) if outfit_id != "" else (weapon_id in Game.progress.weapons):
		_open()


func prompt() -> String:
	return "" if is_open else "Open the chest"


func interact(room: Node) -> void:
	if is_open:
		return
	_open()
	if outfit_id != "":
		Burst.spawn(get_parent(), position + Vector2(0, -20), Color("d8d0ff"), 30, 90.0, true)
		room.found_outfit(outfit_id)
		return
	var weapon: Sprite2D = $Weapon
	weapon.texture = load("res://assets/weapons/%s.png" % weapon_id)
	weapon.show()
	weapon.position.y = -24.0
	var t := create_tween()
	t.tween_property(weapon, "position:y", -52.0, 0.4).set_ease(Tween.EASE_OUT).set_trans(Tween.TRANS_BACK)
	t.tween_interval(1.4)
	t.tween_property(weapon, "modulate:a", 0.0, 0.4)
	Burst.spawn(get_parent(), position + Vector2(0, -20), Color("f2dca0"), 24, 80.0)
	room.found_weapon(weapon_id)


func _open() -> void:
	is_open = true
	$Sprite.frame = 1
	$Glow.hide()


func _process(delta: float) -> void:
	_t += delta
	$Glow.modulate.a = 0.35 + 0.12 * sin(_t * 2.0)
