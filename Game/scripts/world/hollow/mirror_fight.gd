class_name MirrorFight
extends BossFight
## The fight at the end of the long road: the one before you. Before and after it he stands there with his hood down; for the fight he puts it up.

func _meet() -> void:
	foe.show_face(true)
	super()


func _challenge() -> void:
	foe.hood_up()
	super()


func _after() -> void:
	foe.stand_up()
	super()
