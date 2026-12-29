extends "res://scripts/world/village_gate.gd"
## The arch at the end of the road, with a rock in it as big as a house. When everybody is free they push it away together.


func open() -> void:
	if is_open:
		return
	super()
	for c in [Color("5a4058"), Color("b49eb2"), Color("8a6a7c")]:
		Burst.spawn(get_parent(), position + Vector2(randf_range(-30, 30), -50), c, 40, 220.0)
	Burst.spawn(get_parent(), position + Vector2(0, -40), Color("ff9a3c"), 26, 160.0, true)
