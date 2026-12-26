extends StaticBody2D
## A barrier of logs across a road that leaves the picture on the right. The level opens it; walking on ends the place.

var is_open := false
var reach := 60.0


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "" if is_open else (get_tree().current_scene as Level).why_shut() + "."


func interact(_room: Node) -> void:
	Audio.play("deny")


func open() -> void:
	if is_open:
		return
	is_open = true
	$Sprite.frame = 1
	$Door.set_deferred("disabled", true)
	Audio.play("slam")
	Burst.spawn(get_parent(), position + Vector2(0, -30), Color("a87c5c"), 30, 100.0)


func _process(_delta: float) -> void:
	var player: Player = get_tree().get_first_node_in_group("player")
	if is_open and player and player.state != Player.State.DOWN:
		var d := player.position - position
		if d.x > 16.0 and d.x < 200.0 and absf(d.y + 70.0) < 90.0:
			set_process(false)
			(get_tree().current_scene as Level).finish()
