class_name Prisoner
extends Npc
## A villager tied to a post by the ogres. Can be untied when no ogre keeps watch any more.

signal freed(who: Prisoner)

const WATCH := 250.0
const WOOD := [Color("4a3040"), Color("7a4a48"), Color("a86c54")]
const ROPE := [Color("8a6a5a"), Color("e2c79a")]

var tied := true
var _ropes := Node2D.new()


func _ready() -> void:
	super()
	add_to_group("prisoners")
	_ropes.draw.connect(_draw_ropes)
	add_child(_ropes)


func watched() -> bool:
	return get_tree().get_nodes_in_group("enemies").any(func(e: Enemy) -> bool: return e.state != Enemy.State.DOWN and e.global_position.distance_to(global_position) < WATCH)


func prompt() -> String:
	return "Untie" if tied else "Talk"


func interact(room: Node) -> void:
	if not tied:
		super(room)
	elif watched():
		Audio.play("deny")
		room.talk(self, ["Not now! They are watching. Bring them down first."])
	else:
		untie()
		Audio.play("unlock")
		Burst.spawn(get_parent(), position + Vector2(0, -26), Color("e2c79a"), 14, 60.0)
		room.talk(self, [Game.npcs[npc_id].freed])
		freed.emit(self)


func untie() -> void:
	tied = false
	_ropes.queue_redraw()


func _draw() -> void:
	super()
	# the post stays behind the back
	draw_rect(Rect2(-4, -66, 8, 66), WOOD[1])
	draw_rect(Rect2(-4, -66, 2, 66), WOOD[2])
	draw_rect(Rect2(2, -66, 2, 66), WOOD[0])
	draw_rect(Rect2(-4, -68, 8, 2), WOOD[2])


func _draw_ropes() -> void:
	if not tied:
		return
	for y in [-32, -26, -14]:
		draw_rope(y)


func draw_rope(y: int) -> void:
	_ropes.draw_rect(Rect2(-12, y, 24, 4), ROPE[0])
	for x in range(-12, 12, 4):
		_ropes.draw_rect(Rect2(x, y, 2, 2), ROPE[1])
