extends StaticBody2D
## Iron plate on a rail, closes the east side of the gallery.


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	return "" if $Shape.disabled else "Shut. It hangs on the lever of the gallery"


func interact(_room: Node) -> void:
	if not $Shape.disabled:
		Audio.play("deny")


func switch_off(quiet: bool) -> void:
	$Shape.set_deferred("disabled", true)
	$Sprite.frame = 1
	if not quiet:
		Audio.play("slam")
		Burst.spawn(get_parent(), position + Vector2(0, -20), Color("a08cab"), 24, 90.0)
