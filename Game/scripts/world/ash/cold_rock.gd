class_name ColdRock
extends StaticBody2D
## The rock at the end of the long hallway in the castle of the King of the Volcano. It has frost on it, in a castle full of fire. Hit it and it breaks;
## behind it is a hole, and behind the hole the cold cave (scenes/world/cold_cave.tscn). Broken stays broken (found_things).

const FIND := "cold_rock"
const HITS := 5

@export var room: PackedScene
@export var title := "The Cold Cave"
var radius := 40.0
var reach := 74.0
## Where you stand when you come out again.
var back := Vector2(0, -20)
var is_open := false
var _hits := 0
var _shake := 0.0
var _wait := 0.0
var _breath := 0.0
@onready var sprite: Sprite2D = $Sprite


func _ready() -> void:
	for g in ["hittable", "interactable"]:
		add_to_group(g)
	_look.call_deferred()


func _look() -> void:
	if FIND in (get_tree().current_scene as Level).found_things:
		_open()


func prompt() -> String:
	return "" if is_open else "Feel the stones"


func interact(level: Node) -> void:
	level.show_dialogue("", "They are cold. In here, where even the walls are warm. Something blows between them, and it smells like the sea.")


func take_hit(amount: float, _knock := Vector2.ZERO) -> bool:
	if is_open:
		return false
	_hits += 2 if amount >= 26.0 else 1
	_shake = 0.22
	Audio.play("dig", 0.15)
	Burst.spawn(get_parent(), position + Vector2(0, -20), Color("8a6a7c"), 14, 120.0)
	Burst.spawn(get_parent(), position + Vector2(-20, -30), Color("bfe6f4"), 10, 90.0)
	if _hits >= HITS:
		_open()
		Audio.play("slam")
		Audio.play("unlock")
		for i in 4:
			Burst.spawn(get_parent(), position + Vector2(randf_range(-40, 40), randf_range(-60, 0)), [Color("5a4058"), Color("bfe6f4")][i % 2], 26, 180.0)
		var level := get_tree().current_scene as Level
		level.player.shake(6.0)
		level.found_things[FIND] = true
		level.save_state()
	return true


func _open() -> void:
	is_open = true
	remove_from_group("hittable")
	sprite.hide()
	$Rock.set_deferred("disabled", true)


func _process(delta: float) -> void:
	_shake = maxf(0.0, _shake - delta)
	sprite.offset.x = roundf(sin(_shake * 90.0) * 1.5) if _shake > 0.0 else 0.0
	_breath -= delta
	if _breath <= 0.0:      # the cold comes out
		_breath = 0.35
		Burst.spawn(get_parent(), position + Vector2(randf_range(-26, 26), -12), Color("bfe6f4"), 1, 26.0, true)
	_wait = maxf(0.0, _wait - delta)
	var level := get_tree().current_scene as Level
	if not is_open or level == null or level.inside or _wait > 0.0:
		return
	var p := level.player
	if p.state != Player.State.MOVE or not p.controls_enabled:
		return
	var d := p.position - position
	if absf(d.x) < 30.0 and d.y > -90.0 and d.y < -40.0 and Input.is_action_pressed("move_up"):
		_wait = 1.0
		level.enter_house(self)
