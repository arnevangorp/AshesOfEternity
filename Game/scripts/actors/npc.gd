class_name Npc
extends StaticBody2D
## Villagers. Non-hostile: they cannot be hit, only spoken to. When the quest of the level is done they thank you.

@export var npc_id := "npc_elder_woman"
var _line := 0
var _thanked := 0
var _cheered := 0
var _called := false
@onready var visual: ActorVisual = $Visual


func _ready() -> void:
	var body: String = Game.npcs[npc_id].get("body", npc_id)      # the same person in another place
	visual.setup("res://assets/characters/npcs/%s" % body, body)
	visual.play("idle_side")
	visual.frame = randi() % 4
	add_to_group("interactable")


func prompt() -> String:
	return "Talk"


## The King is beaten: whoever sees you coming calls out.
func _physics_process(_delta: float) -> void:
	if _called or not visual.visible or get("tied") == true:
		return
	var player: Player = get_tree().get_first_node_in_group("player")
	if player == null or player.global_position.distance_to(global_position) > 120.0 or not Game.is_king_beaten():
		return
	_called = true
	Popup2D.spawn(get_parent(), position + Vector2(0, -64), Game.npcs[npc_id].get("call", "It's you!"), Color("ffd577"), 1.8)


func interact(room: Node) -> void:
	var news: Array = Game.npcs[npc_id].get("king", [])
	if not news.is_empty() and Game.is_king_beaten():
		room.talk(self, [news[_cheered % news.size()]])
		_cheered += 1
		return
	var quest: Quest = room.get("quest")
	if quest and quest.person == self:
		quest.talk()
		return
	var info: Dictionary = Game.npcs[npc_id]
	if quest and quest.is_saved() and info.has("thanks"):
		room.talk(self, [info.thanks[_thanked % info.thanks.size()]])
		_thanked += 1
		return
	room.talk(self, [info.lines[_line % info.lines.size()]])
	_line += 1


func speaker() -> String:
	return Game.npcs[npc_id].name


func set_talking(on: bool) -> void:
	visual.play("talk_side" if on else "idle_side")


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -1), 10.0)
