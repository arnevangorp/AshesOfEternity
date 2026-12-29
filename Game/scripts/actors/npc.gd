class_name Npc
extends StaticBody2D
## Villagers. Non-hostile: they cannot be hit, only spoken to. When the quest of the level is done they thank you.

@export var npc_id := "npc_elder_woman"
## Some people walk about: points relative to where they stand. They wait a moment here and there, and stop for you.
@export var route: PackedVector2Array = []
@export var speed := 26.0
var _home := Vector2.ZERO
var _next := 0
var _rest := 1.0
var _talks := false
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
	_home = position
	if visual.meta.has("solid"):
		var c := CircleShape2D.new()
		c.radius = visual.meta.solid
		$Shape.shape = c
	set_process(not route.is_empty())
	add_to_group("interactable")


func _process(delta: float) -> void:
	var player: Player = get_tree().get_first_node_in_group("player")
	var near := player != null and player.global_position.distance_to(global_position) < 44.0
	_rest -= delta
	if _talks or near or _rest > 0.0:
		if visual.animation == &"walk_side":
			visual.play("idle_side")
		return
	if visual.animation != &"walk_side":
		visual.play("walk_side")
	var to := _home + route[_next] - position
	if to.length() <= speed * delta:
		position = _home + route[_next]
		_next = (_next + 1) % route.size()
		if randf() < 0.45:
			_rest = randf_range(0.8, 3.0)
		return
	if absf(to.x) > 2.0:
		visual.flip_h = to.x < 0.0
		visual.offset.x = visual.foot.x - visual.meta.frame[0] if visual.flip_h else -visual.foot.x
	position += to.normalized() * speed * delta


func prompt() -> String:
	return "Talk"


## The King is beaten: whoever sees you coming calls out.
func _physics_process(_delta: float) -> void:
	if _called or not visual.visible or get("tied") == true:
		return
	var player: Player = get_tree().get_first_node_in_group("player")
	if player == null or player.global_position.distance_to(global_position) > 120.0 or not Game.is_king_beaten() or Game.npcs[npc_id].get("call", "-") == "":
		return
	_called = true
	Popup2D.spawn(get_parent(), position + Vector2(0, -64), Game.npcs[npc_id].get("call", "It's you!"), Color("ffd577"), 1.8)


func interact(room: Node) -> void:
	var landing: LandingQuest = room.get("landing")
	if landing and landing.wants(self):
		landing.talk(self)
		return
	for q: String in ["letters", "house"]:
		var long_: Node = room.get(q)
		if long_ and long_.wants(self):
			long_.talk(self)
			return
	var secret: WandererQuest = room.get("wanderer")
	if secret and secret.wants(self):
		secret.talk(self)
		return
	var errands: Errands = room.get("errands")
	if errands and errands.wants(self):
		errands.talk(self)
		return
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
	if info.get("echo", false):      # he only has the last words that you heard yourself
		room.talk(self, [GameRoom.heard if GameRoom.heard != "" else info.lines[0]])
		return
	if quest and quest.is_saved() and info.has("thanks"):
		room.talk(self, [info.thanks[_thanked % info.thanks.size()]])
		_thanked += 1
		return
	room.talk(self, [info.lines[_line % info.lines.size()]])
	_line += 1


func speaker() -> String:
	return Game.npcs[npc_id].name


func set_talking(on: bool) -> void:
	_talks = on
	visual.play("talk_side" if on else "idle_side")


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -1), visual.meta.get("shadow", 10.0))
