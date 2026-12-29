class_name HouseRoom
extends Node2D
## The inside of a house. Always the same room (640 x 360): exit mat in the middle of the lower wall, fireplace, two windows,
## table on a rug. Only colours and furniture differ. Step on the mat and walk down to leave.

## Where the player stands after coming in.
@export var exit_point := Vector2(320, 320)
## How big the place is that the camera may show, and where you look when you come in (you leave the other way).
@export var area := Vector2(640, 360)
@export var look := Vector2.UP


func wants_out(player: Player) -> bool:
	var d := player.global_position - global_position - exit_point
	var way := -look
	if absf(d.cross(way)) > 28.0 or d.dot(way) < 14.0:
		return false
	return Input.get_vector("move_left", "move_right", "move_up", "move_down").dot(way) > 0.5
