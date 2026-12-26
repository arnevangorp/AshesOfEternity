class_name Critter
extends Node2D
## Chickens and a goat. They peck, stroll around their spot, and run when you come too close. Nothing can happen to them.
## Frames of a walker: stand, step, step, peck. Of one that stays: stand, eat.

@export var picture: Texture2D
@export var frames := 4
@export var walks := true
var _home := Vector2.ZERO
var _to := Vector2.ZERO
var _wait := 0.0
var _t := 0.0
var _peck := false
var _scared := 0.0
var _sprite := Sprite2D.new()


func _ready() -> void:
	add_to_group("critters")
	_home = position
	_to = position
	_wait = randf_range(0.0, 2.0)
	_sprite.texture = picture
	_sprite.hframes = frames
	_sprite.scale = Vector2(2, 2)
	_sprite.position.y = -picture.get_height()
	_sprite.flip_h = randf() < 0.5
	add_child(_sprite)


func _process(delta: float) -> void:
	_t += delta
	_wait -= delta
	_scared -= delta
	if not walks:
		if _wait <= 0.0:
			_peck = not _peck
			_wait = randf_range(1.5, 4.0)
		_sprite.frame = 1 if _peck else 0
		return
	var player: Player = get_tree().get_first_node_in_group("player")
	if player and player.global_position.distance_to(global_position) < 34.0 and _scared < 0.4:
		_scared = 1.0
		_to = position + (position - player.position).normalized().rotated(randf_range(-0.6, 0.6)) * 46.0
		if _to.distance_to(_home) > 74.0:
			_to = _home + (_to - _home).normalized() * 74.0
	var step := _to - position
	if step.length() > 2.0:
		var pace := 110.0 if _scared > 0.0 else 16.0
		position += step.normalized() * minf(pace * delta, step.length())
		_sprite.flip_h = step.x < 0.0
		_sprite.frame = 1 + int(_t * (16.0 if _scared > 0.0 else 6.0)) % 2
		_wait = randf_range(0.6, 2.5)
		_peck = false
		return
	if _wait <= 0.0:
		_wait = randf_range(0.5, 1.6)
		_peck = randf() < 0.6
		if not _peck and randf() < 0.5:
			_to = _home + Vector2(randf_range(-30, 30), randf_range(-14, 14))
	_sprite.frame = 3 if _peck and int(_t * 5.0) % 3 != 0 else 0


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -1), 6.0 if walks else 13.0)
