class_name Grille
extends StaticBody2D
## Iron bars that slide in and out of the ground. The way into and out of the arena.

var is_shut := true
var _k := 0.0
@onready var sprite: Sprite2D = $Sprite
@onready var shape: CollisionShape2D = $Shape


func set_shut(on: bool, at_once := false) -> void:
	if on == is_shut and not at_once:
		return
	is_shut = on
	shape.set_deferred("disabled", not on)
	if at_once:
		_k = 0.0 if on else 4.0
		sprite.frame = int(_k)
		return
	Audio.play("slam" if on else "unlock")
	Burst.spawn(get_parent(), position + Vector2(0, -4), Color("a8a0b4"), 18, 80.0)


func _process(delta: float) -> void:
	_k = move_toward(_k, 0.0 if is_shut else 4.0, delta * (26.0 if is_shut else 7.0))
	sprite.frame = roundi(_k)
	# flat in the ground: do not cover the feet of somebody who walks over it
	z_index = -5 if sprite.frame == 4 else 0
