extends StaticBody2D
## Mother Cinder's hearth in front of her house. Cold, until the runaway fires sit in it again.

var fires := 0


func light_one(loud := true) -> void:
	fires = mini(3, fires + 1)
	$Sprite.frame = fires
	if loud:
		Audio.play("fire")
		Burst.spawn(get_parent(), position + Vector2(0, -16), Color("ffb45c"), 18, 90.0, true)
	if fires == 1:
		var glow := Node2D.new()
		glow.set_script(preload("res://scripts/world/fire_glow.gd"))
		glow.position = Vector2(0, -18)
		add_child(glow)


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -4), 24.0)
