extends StaticBody2D
## The gate at the end of the wanderer's cave. The key that flew off your belt sits in the lock. Pictures: shut with the key, open.

var is_open := false
var reach := 66.0
@onready var sprite: Sprite2D = $Sprite
@onready var door: CollisionShape2D = $Door


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "" if is_open else "Turn the key"


func interact(_room: Node) -> void:
	open()
	(get_tree().current_scene as Level).wanderer.gate_opened()


func open(quiet := false) -> void:
	is_open = true
	sprite.frame = 1
	door.set_deferred("disabled", true)
	if quiet:
		return
	Audio.play("unlock")
	Audio.play("slam")
	Burst.spawn(get_parent(), position + Vector2(-8, -20), Color("ffd577"), 30, 90.0, true)
