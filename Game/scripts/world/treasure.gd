extends Node2D
## A thing that lies hidden somewhere and is kept for good (Game.progress.things), like the golden key.

@export var thing := ""
@export var label := "Look"
@export_multiline var text := ""
@export_multiline var again := "Nothing left here."
## Shown at the top after it was found.
@export var goal := ""
@export var reach := 40.0
var _t := 0.0


func _ready() -> void:
	add_to_group("interactable")
	_show()


func _show() -> void:
	for n: Node in get_children():
		n.visible = thing not in Game.progress.things


func prompt() -> String:
	return label


func interact(room: Node) -> void:
	if thing in Game.progress.things:
		room.show_dialogue("", again)
		return
	Game.progress.things.append(thing)
	_show()
	Audio.play("shrine")
	Burst.spawn(get_parent(), position + Vector2(0, -20), Color("ffd577"), 26, 80.0, true)
	room.show_dialogue("", text)
	var level := room as Level
	level.goal.announce(goal, true, 10.0)
	level.save_state()


func _process(delta: float) -> void:
	_t += delta
	for n: Node in get_children():
		if n is Sprite2D and n.name == "Glow":
			n.modulate.a = 0.35 + 0.15 * sin(_t * 2.0)
