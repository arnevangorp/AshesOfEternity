extends Node2D
## Something in a house you can look at: a shelf, a bed, drawers. May hide a potion, once.

@export var find_id := ""
@export var label := "Look"
@export_multiline var text := ""
## "", "health" or "mana"
@export var gift := ""
@export var reach := 36.0


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return label


func interact(room: Node) -> void:
	var level := room as Level
	var line := text
	if find_id == "wanderer_house_desk" and Errands.is_on() and Errands.step() == Errands.Step.HOUSE:
		line = Errands.row().letter      # the list for the wheels of the wardrobe
	if gift != "":
		if find_id in level.found_things:
			line = "Nothing left in here."
		else:
			var p := level.player
			var have := p.potions_health if gift == "health" else p.potions_mana
			if have >= Player.MAX_POTIONS:
				line += " You cannot carry more of them."
			else:
				if gift == "health":
					p.potions_health += 1
				else:
					p.potions_mana += 1
				p.stats_changed.emit()
				Audio.play("pickup")
				level.found_things[find_id] = true
	room.show_dialogue("", line)
