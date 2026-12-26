extends StaticBody2D
## The fortified ogre gate at the end of a level. The level decides when it opens; walking in ends the level.

var is_open := false
@onready var sprite: Sprite2D = $Sprite
@onready var door: CollisionShape2D = $Door


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	if is_open:
		return ""
	return (get_tree().current_scene as Level).why_shut() + "."


func interact(_room: Node) -> void:
	Audio.play("deny")


func open() -> void:
	if is_open:
		return
	is_open = true
	sprite.frame = 1
	door.set_deferred("disabled", true)
	Audio.play("slam")
	Burst.spawn(get_parent(), position + Vector2(door.position.x, -6), Color("a87c5c"), 34, 110.0)


func _process(_delta: float) -> void:
	var player: Player = get_tree().get_first_node_in_group("player")
	if is_open and player and player.state != Player.State.DOWN:
		var d := player.position - position - Vector2(door.position.x, 0)
		if absf(d.x) < 56.0 and d.y < 4.0 and d.y > -60.0:
			set_process(false)
			(get_tree().current_scene as Level).finish()
