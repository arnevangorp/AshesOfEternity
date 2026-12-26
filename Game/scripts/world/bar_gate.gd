extends StaticBody2D
## The front gate of the fortress. The bar lies on the inside: come from behind and lift it.

const FIND := "fort_gate"
var reach := 64.0
var is_open := false


func _ready() -> void:
	add_to_group("interactable")
	_look.call_deferred()


func _look() -> void:
	if FIND in (get_tree().current_scene as Level).found_things:
		_open()


func _inside() -> bool:
	var p: Player = get_tree().get_first_node_in_group("player")
	return p.position.y < position.y - 12.0


func prompt() -> String:
	return "" if is_open else "Lift the bar" if _inside() else "Barred from the inside"


func interact(room: Node) -> void:
	if is_open:
		return
	if not _inside():
		Audio.play("deny")
		return
	_open()
	Audio.play("slam")
	Burst.spawn(get_parent(), position + Vector2(0, -6), Color("a87c5c"), 26, 90.0)
	(room as Level).found_things[FIND] = true
	(room as Level).save_state()


func _open() -> void:
	is_open = true
	$Sprite.frame = 1
	$Door.set_deferred("disabled", true)


## The gate is high: while you stand behind it, you can look through it.
func _process(delta: float) -> void:
	var p: Player = get_tree().get_first_node_in_group("player")
	if p == null:
		return
	var size: Vector2 = $Sprite.texture.get_size() * $Sprite.scale / Vector2($Sprite.hframes, 1)
	var d := p.global_position - global_position
	var hidden := d.y < -10.0 and d.y > -size.y + 40.0 and absf(d.x) < size.x * 0.5 - 10.0
	modulate.a = move_toward(modulate.a, 0.45 if hidden else 1.0, delta * 4.0)
