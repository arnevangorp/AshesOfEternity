class_name BossFight
extends Node
## The boss of a level: the scene before the fight, the fight in a closed arena, the words after it and the weapon he leaves.
## Comes after the quest of the level. The words are in data/npcs.json.

enum Part { SHUT, OPEN, SCENE, FIGHT, WON }

@export var boss: NodePath
@export var entry: NodePath
@export var exit: NodePath
## Walking into this rectangle starts it.
@export var ring := Rect2()
@export var reward := ""
@export var talk_id := ""

var part := Part.SHUT
## He has said his piece once; the next try starts faster.
var seen := false
var foe: Variant      # Warden or LilyKnight: an ogre script with look_at_point() and show_roar()
var words: Dictionary = {}
var _level: Level
var _bars := FilmBars.new()


func begin(level: Level, saved: Dictionary) -> void:
	_level = level
	words = Game.npcs[talk_id]
	foe = get_node(boss)
	seen = saved.get("seen", false)
	level.get_node("Hud").add_child(_bars)
	level.get_node("Hud").move_child(_bars, 0)
	foe.went_down.connect(func(_who: Enemy) -> void: _won())
	if foe.state == Enemy.State.DOWN:
		part = Part.WON
		_open_all(true)
		_after()
	elif level.quest == null or level.quest.step == Quest.Step.DONE:
		unlock(true)


## The quest is done: the way up is open.
func unlock(at_once := false) -> void:
	if part == Part.SHUT:
		part = Part.OPEN
		get_node(entry).set_shut(false, at_once)


func is_won() -> bool:
	return part == Part.WON


## Where the arrow points to.
func target() -> Vector2:
	return get_node(entry).global_position + Vector2(0, -20) if part == Part.OPEN else _level.exit_door() if part == Part.WON else Vector2.INF


func _physics_process(_delta: float) -> void:
	if part == Part.OPEN and _level.player.state == Player.State.MOVE and ring.has_point(_level.player.position):
		_meet()


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _scene(on: bool) -> void:
	_bars.roll(on)
	_level.player.controls_enabled = not on
	_level.player.velocity = Vector2.ZERO
	_level.hud.set_quiet(on)


func _meet() -> void:
	part = Part.SCENE
	_scene(true)
	get_node(entry).set_shut(true)
	_level.player.shake(4.0)
	Audio.music("")
	await _wait(0.5)
	_level.look_at_spot = foe.global_position + Vector2(0, -44)
	foe.look_at_point(_level.player.global_position)
	await _wait(1.1)
	_level.talk(foe, words.again if seen else words.meet, _challenge)


func _challenge() -> void:
	seen = true
	_level.save_state()
	_bars.title(words.title, words.sub)
	Audio.music(words.music)
	foe.show_roar()
	_level.player.shake(5.0)
	await _wait(2.0)
	_level.look_at_spot = Vector2.INF
	_scene(false)
	part = Part.FIGHT
	foe.passive = false
	_level.hud.boss = foe


func _won() -> void:
	part = Part.WON
	_level.hud.boss = null
	Audio.music("")
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	_level.save_state()
	_level.player.shake(5.0)
	await _wait(1.4)
	if _level.player.state == Player.State.DOWN:      # both at once: the victory stays
		_open_all()
		_after()
		return
	_scene(true)
	_level.look_at_spot = foe.global_position + Vector2(0, -30)
	await _wait(1.0)
	_level.talk(foe, words.beaten, func() -> void:
		_level.look_at_spot = Vector2.INF
		_scene(false)
		_open_all()
		_after()
		Audio.music(_level.music)
		_level.goal.announce(words.take if _reward_left() else words.go, true, 9.0))


func _open_all(at_once := false) -> void:
	get_node(entry).set_shut(false, at_once)
	get_node(exit).set_shut(false, at_once)
	_level.open_exit()


func _reward_left() -> bool:
	return reward != "" and reward not in Game.progress.weapons


## The sword waits in the stone until you take it, also after saving and coming back.
func _after() -> void:
	foe.add_to_group("interactable")
	if foe.has_method("let_go"):
		foe.let_go()
	if not _reward_left():
		return
	var side := 1.0 if foe.position.x < ring.get_center().x else -1.0
	var drop := WeaponDrop.spawn(foe.get_parent(), foe.position + Vector2(74.0 * side, 10), reward)
	Audio.play("slam")
	drop.taken.connect(func() -> void: _level.goal.announce(words.go, true, 8.0))
