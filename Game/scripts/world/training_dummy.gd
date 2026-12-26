extends StaticBody2D
## Never fights back. Tips over when beaten, stands up again by itself.

var radius := 9.0
var health := 80.0
var _t := 0.0
var _down := 0.0
@onready var sprite: Sprite2D = $Sprite


func _ready() -> void:
	add_to_group("hittable")


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if _down > 0.0:
		return false
	health -= amount
	_t = 0.25
	sprite.frame = 2 if knock.x >= 0.0 else 3
	Popup2D.spawn(get_parent(), position + Vector2(0, -58), str(roundi(amount)), Color("fff2d8"))
	Burst.spawn(get_parent(), position + Vector2(0, -30), Color("c9a27e"), 7, 60.0)
	if health <= 0.0:
		_down = 2.5
		sprite.frame = 4
	return true


func _physics_process(delta: float) -> void:
	if _down > 0.0:
		_down -= delta
		if _down <= 0.0:
			health = 80.0
			sprite.frame = 0
	elif _t > 0.0:
		_t -= delta
		if _t <= 0.0:
			sprite.frame = 0


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -1), 13.0)
