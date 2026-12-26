class_name Winch
extends StaticBody2D
## A wheel with a chain that holds the bars of the great stairs. Turn it back and the chain goes slack. See Quest, kind levers.

signal freed(who: Winch)

const WATCH := 215.0

var tied := true
var reach := 58.0
var _run := -1.0      # seconds since it was let go


func _ready() -> void:
	add_to_group("interactable")
	add_to_group("levers")


func prompt() -> String:
	return "Let the chain go" if tied else ""


## A guard on his feet in the same room.
func watched() -> bool:
	return get_tree().get_nodes_in_group("enemies").any(func(e: Enemy) -> bool:
		return e.state != Enemy.State.DOWN and e.global_position.distance_to(global_position) < WATCH and e.arena.grow(30.0).has_point(global_position))


func interact(room: Node) -> void:
	if not tied:
		return
	if watched():
		Audio.play("deny")
		room.show_dialogue("", "It turns, but it screams like an animal. Not while somebody can still get up and look.")
		return
	tied = false
	_run = 0.0
	Audio.play("charge")
	room.player.shake(2.5)
	Burst.spawn(get_parent(), position + Vector2(0, -50), Color("c8bcd8"), 20, 90.0)
	freed.emit(self)


## Already loose when the place is entered again.
func untie() -> void:
	tied = false
	_run = 9.0
	$Sprite.frame = 4


func _process(delta: float) -> void:
	if _run < 0.0 or _run > 1.6:
		return
	_run += delta
	$Sprite.frame = 4 if _run > 1.5 else int(_run * 14.0) % 4
	if _run > 1.5:
		Audio.play("slam")
		_run = 9.0
