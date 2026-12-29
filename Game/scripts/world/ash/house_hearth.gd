extends StaticBody2D
## Fireplace in a house of the burnt village. All the fires left. When Mother Cinder's three are home again, the others dare to come back too.


func _ready() -> void:
	var level := get_tree().current_scene as Level
	if level and level.quest and level.quest.step == Quest.Step.DONE:
		$Sprite.frame = 1
		var glow := Node2D.new()
		glow.set_script(preload("res://scripts/world/fire_glow.gd"))
		glow.position = Vector2(0, -24)
		add_child(glow)
