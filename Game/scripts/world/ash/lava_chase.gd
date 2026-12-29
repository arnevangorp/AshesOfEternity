class_name LavaChase
extends Node2D
## The mountain has broken open and the lava comes after you, through the whole cave, from the door of the arena to the daylight.
## It follows the shape of the cave (picture `flow`, see rising_lava.gdshader), goes slower when it is close and quicker when you are far ahead.
## No armor helps against it. If you go down you start again at the door. Pieces of the roof fall in front of you: look at the shadows.

const SLOWEST := 134.0
const FASTEST := 232.0
const LIKES := 250.0          # it wants to be this far behind you

@export var flow: Texture2D
@export var start_after := 1.6

var front := 0.0
var runs := false
var _map: Image
var _level: Level
var _t := 0.0
var _stone := 1.5
var _hiss := 0.0
@onready var _lava: Sprite2D = $Lava


func _ready() -> void:
	_level = get_tree().current_scene as Level
	if _level == null:
		_level = get_parent() as Level
	_map = flow.get_image()
	if _map.is_compressed():
		_map.decompress()
	_open.call_deferred()


func _open() -> void:
	_level.open_exit()
	if _level.visiting:
		_lava.hide()
		set_physics_process(false)


## How far a place is from the door, in pixels. -1 = rock.
func far(at: Vector2) -> float:
	var p := Vector2i(at / Vector2(_level.level_size) * Vector2(_map.get_size()))
	if not Rect2i(Vector2i.ZERO, _map.get_size()).has_point(p):
		return -1.0
	var c := _map.get_pixelv(p)
	return -1.0 if c.b > 0.5 else roundf(c.r * 255.0) * 256.0 + roundf(c.g * 255.0)


func _physics_process(delta: float) -> void:
	_t += delta
	var player := _level.player
	if _level.finished or player.state == Player.State.DOWN:
		return
	if not runs:
		runs = _t > start_after or far(player.position) > 340.0
		front = move_toward(front, 70.0, delta * 60.0)
	else:
		var gap := far(player.position) - front
		if far(player.position) < 0.0:
			gap = LIKES
		front += clampf(152.0 + (gap - LIKES) * 0.42, SLOWEST, FASTEST) * delta
		if gap < -4.0:
			_push(player)
		elif gap < 170.0:
			_hiss -= delta
			if _hiss <= 0.0:
				_hiss = 0.7
				player.shake(2.5)
				Audio.play("fire", 0.2)
		_stone -= delta
		if _stone <= 0.0:
			_stone = randf_range(0.7, 1.3)
			var at := player.position + player.velocity * 0.95 + Vector2.from_angle(randf() * TAU) * randf_range(0.0, 95.0)
			if far(at) > front + 60.0:
				SkyDrop.drop(player.get_parent(), at, true, 9.0, 0.95)
			if randf() < 0.4:
				player.shake(3.0)
	(_lava.material as ShaderMaterial).set_shader_parameter("front", front)


## It burns, and it pushes you on, in the direction where the cave goes.
func _push(player: Player) -> void:
	var best := Vector2.ZERO
	var most := -1.0
	for i in 12:
		var way := Vector2.from_angle(TAU * i / 12.0)
		var d := far(player.position + way * 60.0)
		if d > most:
			most = d
			best = way
	if player.take_hit(18.0, best * 260.0):
		Burst.spawn(player.get_parent(), player.position, Color("ffb04a"), 20, 110.0, true)
