extends StaticBody2D
## The wardrobe of the wanderer. A lock with four wheels keeps it shut (see WheelLock). His clothes still hang in it.

func _ready() -> void:
	add_to_group("interactable")
	$Sprite.frame = 2 if "wanderer" in Game.progress.outfits else 0


func prompt() -> String:
	return ["Look at the lock", "Take the garb", "Look in the wardrobe"][$Sprite.frame]


func interact(room: Node) -> void:
	var level := room as Level
	match $Sprite.frame:
		0:
			_turn_wheels(level)
		1:
			$Sprite.frame = 2
			Burst.spawn(get_parent(), position + Vector2(0, -60), Color("c3c1da"), 30, 90.0, true)
			level.found_outfit("wanderer")
			if level.errands and Errands.step() == Errands.Step.HOUSE:
				level.errands.go(Errands.Step.BACK)
		2:
			level.show_dialogue("", "Empty hangers. On the inside of the door somebody carved: \"Take it. It was never mine either.\"")


func _turn_wheels(level: Level) -> void:
	Errands.row()
	level.player.controls_enabled = false
	level.player.velocity = Vector2.ZERO
	var lock := WheelLock.new()
	level.get_node("Menus").add_child(lock)
	lock.closed.connect(func() -> void:
		level.player.controls_enabled = true
		if level.errands and not Game.progress.get("lock_seen", false):
			Game.progress.lock_seen = true
			level.errands._tell(10.0))
	lock.opened.connect(func() -> void:
		level.player.controls_enabled = true
		$Sprite.frame = 1
		Burst.spawn(get_parent(), position + Vector2(0, -60), Color("cfc8dc"), 20, 50.0)
		level.show_dialogue("", "It smells of dust and rain. A blue mantle, a long key, and everything neatly folded. As if he wanted somebody to find it."))
