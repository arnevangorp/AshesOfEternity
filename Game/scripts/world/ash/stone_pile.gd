class_name StonePile
extends StaticBody2D
## Rocks from the volcano in front of a small cave, and somebody behind them. Hit the stones, with any weapon: they come apart one after the other,
## and whoever was in there comes out. You can also talk to the stones. Quest kind "stones"; words: data/npcs.json (hello = through the stones, freed, lines).

signal freed(who: StonePile)

const PERSON := preload("res://scenes/actors/npc.tscn")
const PICS := "res://assets/environment/ashslope/boulder_%s.png"
const ROCKS := [["3_0", -38, 8], ["3_1", 38, 10], ["2_2", 0, 30]]      # picture, place
const HITS := 6

@export var npc_id := "npc_berta"

var tied := true
var radius := 38.0
var reach := 78.0
var person: Npc
var _hits := 0
var _shake := 0.0
var _rocks: Array[Sprite2D] = []
var _line := 0
var _wait := 1.0
var _shape := CollisionShape2D.new()


func _ready() -> void:
	for g in ["stones", "hittable", "interactable"]:
		add_to_group(g)
	for r: Array in ROCKS:
		var s := Sprite2D.new()
		s.texture = load(PICS % r[0])
		s.scale = Vector2(2, 2)
		s.position = Vector2(r[1], r[2])
		s.offset.y = -s.texture.get_height() / 2.0
		add_child(s)
		_rocks.append(s)
	var box := RectangleShape2D.new()
	box.size = Vector2(118, 40)
	_shape.shape = box
	_shape.position = Vector2(0, 8)
	add_child(_shape)


func prompt() -> String:
	return "Call through the stones" if tied else ""


func interact(room: Node) -> void:
	var words: Array = Game.npcs[npc_id].hello
	room.show_dialogue("Behind the stones", words[_line % words.size()])
	_line += 1


func take_hit(amount: float, _knock := Vector2.ZERO) -> bool:
	if not tied:
		return false
	_hits += 2 if amount >= 28.0 else 1
	_shake = 0.22
	Audio.play("dig", 0.15)
	Burst.spawn(get_parent(), position + Vector2(0, -6), Color("8a6a7c"), 12, 110.0)
	Burst.spawn(get_parent(), position + Vector2(0, -6), Color("ff9a3c"), 6, 80.0, true)
	while not _rocks.is_empty() and _hits >= (ROCKS.size() - _rocks.size() + 1) * HITS / ROCKS.size():
		var s: Sprite2D = _rocks.pop_front()
		Audio.play("slam", 0.1)
		Burst.spawn(get_parent(), position + s.position + Vector2(0, -20), Color("5a4058"), 30, 170.0)
		Burst.spawn(get_parent(), position + s.position + Vector2(0, -20), Color("b49eb2"), 14, 130.0)
		s.queue_free()
	if _rocks.is_empty():
		_out()
	return true


func _out() -> void:
	untie()
	Audio.play("unlock")
	var player: Player = get_tree().get_first_node_in_group("player")
	if player:
		player.shake(4.0)
	person.position = position + Vector2(0, -14)
	person.modulate = Color(0.35, 0.3, 0.42)
	person.set_physics_process(false)
	var t := create_tween().set_parallel()
	t.tween_property(person, "position", position + Vector2(0, 22), 0.8).set_delay(0.35)
	t.tween_property(person, "modulate", Color.WHITE, 0.8).set_delay(0.35)
	freed.emit(self)
	await t.finished
	var room := get_tree().current_scene as Level
	if room and player and not room.dialogue.visible and player.position.distance_to(person.position) < 150.0:
		room.talk(person, Game.npcs[npc_id].freed)


## Also when the place is entered again and the stones were gone already.
func untie() -> void:
	tied = false
	remove_from_group("hittable")
	_shape.set_deferred("disabled", true)
	for s in _rocks:
		s.queue_free()
	_rocks.clear()
	person = PERSON.instantiate()
	person.npc_id = npc_id
	person.position = position + Vector2(0, 22)
	get_parent().add_child.call_deferred(person)


## Somebody hears you coming.
func _process(delta: float) -> void:
	_shake = maxf(0.0, _shake - delta)
	for s in _rocks:
		s.offset.x = roundf(sin(_shake * 90.0) * 1.5) if _shake > 0.0 else 0.0
	if not tied:
		return
	_wait -= delta
	var player: Player = get_tree().get_first_node_in_group("player")
	if _wait <= 0.0 and player and player.position.distance_to(position) < 210.0:
		_wait = randf_range(3.2, 5.0)
		var calls: Array = Game.npcs[npc_id].calls
		Popup2D.spawn(get_parent(), position + Vector2(randf_range(-20, 20), -76), calls.pick_random(), Color("ffe2b0"), 1.7)
