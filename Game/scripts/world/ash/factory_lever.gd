extends Winch
## A lever of the factory. Red = the machines run. Blue = they do not.


func prompt() -> String:
	return "Pull the lever" if tied else ""


func interact(room: Node) -> void:
	if not tied:
		return
	if watched():
		Audio.play("deny")
		room.show_dialogue("", "It is greased, but it is loud. Not while somebody can still get up and push it back.")
		return
	tied = false
	$Sprite.frame = 1
	Audio.play("unlock")
	room.player.shake(3.0)
	Burst.spawn(get_parent(), position + Vector2(0, -30), Color("8fe6ea"), 16, 80.0)
	freed.emit(self)


func untie() -> void:
	tied = false
	$Sprite.frame = 1


func _process(_delta: float) -> void:
	pass
