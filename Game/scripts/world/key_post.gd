class_name KeyPost
extends StaticBody2D
## A key on a post: of the camp gate, of the gold cave. See Quest (kind take, or key_item).

signal taken(post: KeyPost)

## Under this name the level remembers that it was taken.
@export var find_id := "camp_key"
@export var label := "Take the gate key"
var is_taken := false
var reach := 56.0
var _t := 0.0


func _ready() -> void:
	add_to_group("interactable")
	add_to_group("keys")


func prompt() -> String:
	return "" if is_taken else label


func interact(_room: Node) -> void:
	if is_taken:
		return
	empty()
	Audio.play("unlock")
	Burst.spawn(get_parent(), position + Vector2(14, -44), Color("ffd577"), 18, 70.0, true)
	taken.emit(self)


## Also used when the place is entered again and the key was already gone.
func empty() -> void:
	is_taken = true
	$Sprite.frame = 1
	$Glow.hide()


func _process(delta: float) -> void:
	_t += delta
	$Glow.modulate.a = 0.34 + 0.12 * sin(_t * 2.2)
