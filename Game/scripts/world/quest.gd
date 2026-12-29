class_name Quest
extends Node
## The task of a level: somebody asks, you do it, you go back, the gate opens. Words and kind: data/quests.json.
## Kind fires: catch every runaway fire. Kind levers: let every chain go. Kind take: you fetch one thing, and with it in your hand the gate opens. Nobody has to be visited again.
## Kind stones: free everybody behind the rocks. Kind lanterns: light every lantern, once the undead around it lie down.

enum Step { MEET, BUSY, BACK, DONE }

@export var quest_id := "village"
@export var giver: NodePath

var step := Step.MEET
var data: Dictionary = {}
var person: Npc
var _level: Level
var _things: Array = []      # ogres, prisoners, or the one thing to take
var _said := 0
var _keeper: Enemy           # the ogre who carries the key, or null
var _post: KeyPost           # the post where the key hangs, or null
var _side: KeyPost           # the key of cells that are not part of the task, or null


## Called by the level after it put back what was already done.
func begin(level: Level, saved_step := 0) -> void:
	_level = level
	data = Game.quests[quest_id]
	person = get_node_or_null(giver) if giver else null      # nobody has to ask you: then you start with the work at once
	if person == null and saved_step == Step.MEET:
		saved_step = Step.BUSY
	if data.kind == "take":
		_things = [_level.get_node("World/" + data.item)]
		if _things[0].find_id in _level.found_things:
			_things[0].empty()
	else:
		_things = get_tree().get_nodes_in_group({"ogres": "enemies", "prisoners": "prisoners", "levers": "levers", "fires": "fires", "stones": "stones", "lanterns": "lanterns"}[data.kind])
	if data.has("key_holder"):
		_keeper = _level.get_node("World/" + data.key_holder)
		_keeper.went_down.connect(func(_who: Enemy) -> void: _found_key())
	if data.has("key_item"):
		_post = _level.get_node("World/" + data.key_item)
		if _post.find_id in _level.found_things:
			_post.empty()
			if data.has("opens"):
				_level.get_node("World/" + data.opens).set_shut(false, true)
		_post.taken.connect(_take_key)
	if data.has("side_key"):      # cells that do not belong to the task itself
		_side = _level.get_node("World/" + data.side_key)
		if _side.find_id in _level.found_things:
			_side.empty()
		_side.taken.connect(func(post: KeyPost) -> void:
			_level.found_things[post.find_id] = true
			_say(data.side_found, true, 7.0)
			_level.save_state())
		for p: Prisoner in get_tree().get_nodes_in_group("prisoners"):
			p.freed.connect(func(_who: Node) -> void: _level.save_state())
	for t: Node in _things:
		t.connect({"ogres": "went_down", "prisoners": "freed", "levers": "freed", "fires": "freed", "stones": "freed", "lanterns": "freed", "take": "taken"}[data.kind], func(_who: Node) -> void: _progress())
	step = saved_step as Step
	_level.pause_menu.set_note(note())
	match step:
		Step.MEET:
			_say(data.meet, false, 9.0)
		Step.BUSY:
			_say(busy_line(), false, 7.0)
		_:
			_say(data.back if step == Step.BACK else data.done, true, 9.0)


## How far you are. A mission with one thing to take has nothing to count.
func busy_line() -> String:
	return data.busy if data.kind == "take" else data.busy % [count(), _things.size()]


func count() -> int:
	return _things.filter(_is_done).size()


func left() -> Array:
	return _things.filter(func(t: Node) -> bool: return not _is_done(t))


## True when the cells can be opened.
func has_key() -> bool:
	return (_keeper == null or _keeper.state == Enemy.State.DOWN) and (_post == null or _post.is_taken)


## The same for the cells of this place.
func has_cell_key() -> bool:
	return _side.is_taken if _side else has_key()


func _take_key(post: KeyPost) -> void:
	_level.found_things[post.find_id] = true
	if data.has("opens"):
		_level.get_node("World/" + data.opens).set_shut(false)
	_say(data.key_found, true, 8.0)
	_level.pause_menu.set_note(note())
	_level.save_state()


func _found_key() -> void:
	Audio.play("pickup")
	Burst.spawn(_keeper.get_parent(), _keeper.position + Vector2(0, -20), Color("ffd577"), 16, 70.0, true)
	_say(data.key_found, true, 6.0)
	_level.pause_menu.set_note(note())
	_level.save_state()


func _is_done(t: Node) -> bool:
	if t is KeyPost:
		return t.is_taken
	return t.state == Enemy.State.DOWN if t is Enemy else not t.tied


## What the pause menu says.
func note() -> String:
	match step:
		Step.MEET:
			return data.meet
		Step.BUSY:
			if not has_key():
				return data.goal
			return data.goal if data.kind == "take" else "%s  %s" % [data.get("goal_after", data.goal), busy_line()]
		Step.BACK:
			return data.back
	return data.done


func _say(text: String, good: bool, stay: float) -> void:
	_level.goal.announce(text, good, stay)


func _progress() -> void:
	if step >= Step.BACK:
		return
	if data.kind == "take":
		step = Step.DONE
		_level.found_things[_things[0].find_id] = true
		Audio.play("fanfare", 0.0)
		_level.try_gate()
		_after()
		return
	if left().is_empty() and data.get("no_return", false):      # nobody has to be visited again
		step = Step.DONE
		Audio.play("fanfare", 0.0)
		_level.try_gate()
	elif left().is_empty():
		step = Step.BACK
		Audio.play("fanfare", 0.0)
		_say(data.back, true, 10.0)
	else:
		_say(busy_line(), false, 4.0)
	_level.pause_menu.set_note(note())
	_level.save_state()


## Talking to the person who gave the quest.
func talk() -> void:
	match step:
		Step.MEET:
			_level.talk(person, data.ask, func() -> void:
				step = Step.BUSY
				_say(data.goal, false, 9.0)
				_after())
		Step.BUSY:
			_level.talk(person, [data.waiting[_said % data.waiting.size()]])
			_said += 1
		Step.BACK:
			_level.talk(person, data.thanks, func() -> void:
				step = Step.DONE
				_level.try_gate()
				_after())
		Step.DONE:
			_level.talk(person, data.after)


func _after() -> void:
	_level.pause_menu.set_note(note())
	_level.save_state()


## True as soon as the work is done: everybody has something kind to say.
func is_saved() -> bool:
	return step >= Step.BACK


func why_shut() -> String:
	return [data.barred_meet, data.barred_busy, data.barred_back, ""][step]


## Where the arrow points, INF for nowhere.
func target() -> Vector2:
	if _level.visiting:
		return Vector2.INF
	match step:
		Step.BUSY:
			if not has_key():
				return _post.global_position if _post else _keeper.global_position
			var rest := left()
			if rest.size() <= int(data.hint):
				var here := _level.player.global_position
				rest.sort_custom(func(a: Node2D, b: Node2D) -> bool: return a.global_position.distance_to(here) < b.global_position.distance_to(here))
				return rest[0].global_position if not rest.is_empty() else Vector2.INF
		Step.BACK:
			return person.global_position
		Step.DONE:
			return _level.gate_door()
	return Vector2.INF
