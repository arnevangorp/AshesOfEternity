class_name KingFight
extends BossFight
## The fight with King Gorath. Before it a film, in the middle a film, after it he gives you the cloak off his shoulders.
## Falling down does not show the films again.

const CHANGE := "king_change"


func begin(level: Level, saved: Dictionary) -> void:
	super(level, saved)
	foe.broke.connect(_break)


## In the hall the arrow leads to him, not back to the stairs.
func target() -> Vector2:
	if part == Part.OPEN and _level.player.position.y < get_node(entry).position.y - 40.0:
		return foe.global_position + Vector2(0, -20)
	return super()


func _meet() -> void:
	part = Part.SCENE
	_scene(true)
	get_node(entry).set_shut(true)
	_level.player.shake(4.0)
	Audio.music("")
	if seen:
		await _wait(0.4)
		_level.look_at_spot = foe.global_position + Vector2(0, -60)
		await _wait(0.9)
		_level.talk(foe, words.again, _challenge)
		return
	await _wait(0.7)
	await Film.play_over(_level, "king").over
	_level.player.position = _level.get_node("World/KingSpot").position
	_level.player._face(Vector2.UP)
	foe.stand_up()
	_level.look_at_spot = foe.global_position + Vector2(0, -60)
	await _wait(0.8)
	_level.talk(foe, words.meet, _challenge)


## His first life is used up. He goes down on one knee and thinks it is over.
func _break() -> void:
	part = Part.SCENE
	_level.hud.boss = null
	Audio.music("")
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	_level.player.shake(4.0)
	await _wait(1.3)
	if _level.player.state == Player.State.DOWN:
		return
	_scene(true)
	_level.look_at_spot = foe.global_position + Vector2(0, -50)
	await _wait(1.0)
	if CHANGE in _level.found_things:
		await _wait(0.5)
	else:
		_level.found_things[CHANGE] = true
		_level.save_state()
		await Film.play_over(_level, "change").over
	foe.rise()
	_bars.title(words.title, words.sub_burning)
	Audio.music("music_king")
	_level.player.shake(6.0)
	await _wait(1.5)
	_level.look_at_spot = Vector2.INF
	_scene(false)
	part = Part.FIGHT
	_level.player.potions_health = maxi(_level.player.potions_health, 2)
	foe.passive = false
	_level.hud.boss = foe


func _open_all(at_once := false) -> void:
	super(at_once)
	if not at_once and "king" not in Game.progress.outfits:
		_level.found_outfit("king")
