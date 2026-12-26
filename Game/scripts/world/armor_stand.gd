extends StaticBody2D
## A hidden set of clothes. Stays empty once you have it.

@export var outfit_id := "ironfang"
var taken := false
var _t := 0.0


func _ready() -> void:
	add_to_group("interactable")
	if outfit_id in Game.progress.outfits:
		_empty()


func prompt() -> String:
	return "" if taken else "Take the armor"


func interact(room: Node) -> void:
	if taken:
		return
	_empty()
	Burst.spawn(get_parent(), position + Vector2(0, -34), Color("cfd485"), 26, 80.0)
	room.found_outfit(outfit_id)


func _empty() -> void:
	taken = true
	$Sprite.frame = 1
	$Glow.hide()


func _process(delta: float) -> void:
	_t += delta
	$Glow.modulate.a = 0.30 + 0.12 * sin(_t * 2.0)
