class_name HouseRoom
extends Node2D
## The inside of a house. Always the same room (640 x 360): exit mat in the middle of the lower wall, fireplace, two windows,
## table on a rug. Only colours and furniture differ. Step on the mat and walk down to leave.

## Where the player stands after coming in.
@export var exit_point := Vector2(320, 320)


func wants_out(player: Player) -> bool:
	var d := player.global_position - global_position - exit_point
	return absf(d.x) < 28.0 and d.y > 14.0 and Input.is_action_pressed("move_down")
