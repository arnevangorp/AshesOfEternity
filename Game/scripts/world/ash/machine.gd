@tool
class_name Machine
extends Prop
## A part of the factory that moves as long as the factory runs: belt, bucket, wheel, chimney. The last picture of the sheet is the still one.

## Pictures per second.
@export var rate := 8.0
## Pictures that belong to the movement. What comes after them is shown when it stands still.
@export var loop := 4
## Lever that stops it: 1 = in the hall, 2 = on the gallery.
@export var part := 2

var running := true
var _speed := 1.0
var _t := 0.0


func _ready() -> void:
	super()
	add_to_group("machines")
	_t = randf() * loop
	set_process(not Engine.is_editor_hint())


func picture_size() -> Vector2:
	var s := super()
	s.x /= ($Sprite as Sprite2D).hframes
	return s


func _process(delta: float) -> void:
	if fades:
		super(delta)
	_speed = move_toward(_speed, 1.0 if running else 0.0, delta * 0.45)
	_t += delta * rate * _speed
	var s: Sprite2D = $Sprite
	s.frame = s.hframes - 1 if _speed < 0.05 and s.hframes > loop else int(_t) % loop


func stop(quiet := false) -> void:
	running = false
	if quiet:
		_speed = 0.0
