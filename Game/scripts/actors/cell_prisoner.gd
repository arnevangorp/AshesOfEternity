class_name CellPrisoner
extends Prisoner
## A villager locked in a cell of the keep. The jailer carries the key.

var reach := 52.0
@onready var bars: Sprite2D = $Bars


func _ready() -> void:
	super()
	visual.position = Vector2(-14, -12)
	visual.modulate = Color(0.9, 0.86, 1.0)


func prompt() -> String:
	return "Open the cell" if tied else "Talk"


func interact(room: Node) -> void:
	if not tied:
		super(room)
	elif not room.quest.has_cell_key():
		Audio.play("deny")
		room.talk(self, [Game.npcs[npc_id].locked])
	elif watched():
		Audio.play("deny")
		room.talk(self, ["Wait! One of them is still looking. Bring him down first."])
	else:
		untie()
		Audio.play("unlock")
		Burst.spawn(get_parent(), position + Vector2(0, -40), Color("c8bcd8"), 16, 70.0)
		room.talk(self, [Game.npcs[npc_id].freed])
		freed.emit(self)


func untie() -> void:
	super()
	bars.frame = 1
	visual.modulate = Color.WHITE
	create_tween().tween_property(visual, "position", Vector2(-4, 0), 0.8)


## No post and no ropes here, the bars do the work.
func _draw() -> void:
	pass


func _draw_ropes() -> void:
	pass
