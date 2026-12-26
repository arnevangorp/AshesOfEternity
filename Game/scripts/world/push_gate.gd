extends StaticBody2D
## The inner gate of the palace. Heavy, but not locked: lean on it. Stays open.

@export var find_id := "palace_gate"
@export var label := "Push the gate open"
var reach := 88.0
var is_open := false


func _ready() -> void:
	add_to_group("interactable")
	_look.call_deferred()


func _look() -> void:
	if find_id in (get_tree().current_scene as Level).found_things:
		_open()


func prompt() -> String:
	return "" if is_open else label


func interact(room: Node) -> void:
	if is_open:
		return
	_open()
	Audio.play("slam")
	(room as Level).player.shake(3.0)
	Burst.spawn(get_parent(), position + Vector2(0, -6), Color("a87c5c"), 26, 90.0)
	(room as Level).found_things[find_id] = true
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
	var hidden := d.y < -10.0 and d.y > -size.y + 20.0 and absf(d.x) < size.x * 0.5 - 10.0
	$Sprite.modulate.a = move_toward($Sprite.modulate.a, 0.45 if hidden else 1.0, delta * 4.0)
