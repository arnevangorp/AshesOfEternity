class_name Grave
extends Prisoner
## Somebody who was put into the ground alive, because nobody can die. Dig three times and he climbs out.
## With cloth = true it is somebody in a cloth beside an open grave.

const DIGS := 3
const KNOCKS := ["knock knock", "...", "is somebody there?", "knock", "please"]

@export var cloth := false
## Where he stands when he is out.
@export var out := Vector2(44, 10)
var reach := 58.0
var _dug := 0
var _knock_in := 2.0
@onready var hole: Sprite2D = $Hole


func _ready() -> void:
	super()
	visual.hide()


## Two who carry the cloth are always near. Others only matter when they are close or have seen you.
func watched() -> bool:
	return get_tree().get_nodes_in_group("enemies").any(func(e: Enemy) -> bool:
		var far := e.global_position.distance_to(global_position)
		return e.state != Enemy.State.DOWN and (far < 120.0 or (far < 280.0 and e is Ogre and e.aware)))


func prompt() -> String:
	return ("Open the cloth" if cloth else "Dig") if tied else "Talk"


func interact(room: Node) -> void:
	if not tied:
		super(room)
		return
	if watched():
		Audio.play("deny")
		room.talk(self, ["They are too close. Bring them down first." if not cloth else "The two big ones are still standing here. Bring them down first."])
		return
	_dug += 1
	Audio.play("dig", 0.12)
	Burst.spawn(get_parent(), position + Vector2(randf_range(-24, 24), -14), Color("99776a") if not cloth else Color("d2c4d0"), 16, 80.0)
	if _dug < (1 if cloth else DIGS):
		hole.frame = _dug
		return
	untie()
	visual.position = Vector2(out.x * 0.4, -4)
	create_tween().tween_property(visual, "position", out, 0.7).set_ease(Tween.EASE_OUT)
	Burst.spawn(get_parent(), position + Vector2(0, -10), Color("b8977e"), 24, 90.0)
	room.talk(self, [Game.npcs[npc_id].freed])
	freed.emit(self)


func untie() -> void:
	super()
	hole.frame = hole.hframes - 1
	visual.show()
	visual.position = out


func _process(delta: float) -> void:
	if not tied or cloth:
		return
	var player: Player = get_tree().get_first_node_in_group("player")
	if player == null or player.global_position.distance_to(global_position) > 210.0:
		return
	_knock_in -= delta
	if _knock_in <= 0.0:
		_knock_in = randf_range(3.0, 5.5)
		Popup2D.spawn(get_parent(), position + Vector2(0, -34), KNOCKS.pick_random(), Color("cbbbe0"))
		Audio.play("step", 0.3)


func _draw() -> void:
	if not tied:
		PixelShapes.shadow(self, out + Vector2(0, -1), 10.0)


func _draw_ropes() -> void:
	pass
