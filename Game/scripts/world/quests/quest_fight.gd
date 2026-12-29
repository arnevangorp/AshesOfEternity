class_name QuestFight
extends Node
## A fight that belongs to one of the long quests, not to a level: bars, camera, and the scenes around it. ReaderFight and ShadowFight build on this.

var level: Level
var foe: QuestBoss
var words: Dictionary = {}
var fighting := false
var _bars := FilmBars.new()


func _prepare(in_level: Level, scene: String, at: Vector2, room: Rect2) -> void:
	level = in_level
	level.get_node("Hud").add_child(_bars)
	level.get_node("Hud").move_child(_bars, 0)
	foe = load(scene).instantiate()
	foe.position = at
	foe.passive = true
	level.world.add_child(foe)
	foe.arena = room
	foe.reset_physics_interpolation()
	foe.went_down.connect(func(_who: Enemy) -> void: _won())
	foe.broke.connect(_half)


func _won() -> void:
	pass


func _half() -> void:
	pass


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _film(on: bool) -> void:
	_bars.roll(on)
	level.player.controls_enabled = not on
	level.player.velocity = Vector2.ZERO
	level.hud.set_quiet(on)


func _zoom(to: float, seconds: float) -> void:
	create_tween().set_trans(Tween.TRANS_SINE).tween_property(level.player.camera, "zoom", Vector2(to, to), seconds)


func _until(anim: String, what: String) -> void:
	while foe._since < foe._mark(anim, what):
		await get_tree().physics_frame


func _say(who: Node2D, lines: Array) -> void:
	var read := [false]
	level.talk(who, lines, func() -> void: read[0] = true)
	while not read[0]:
		await get_tree().process_frame


func _go() -> void:
	foe.pose = []
	foe.act = ""
	foe.state = Enemy.State.CHASE
	foe._cool["breath"] = 0.8
	foe.passive = false
	level.look_at_spot = Vector2.INF
	_film(false)
	fighting = true
	level.hud.boss = foe


func _stop() -> void:
	fighting = false
	level.hud.boss = null
	Audio.music("")
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()


## He is tall: the camera looks a little to him, and never loses you.
func _physics_process(_delta: float) -> void:
	if fighting:
		var you := level.player.global_position
		var to: Vector2 = foe.global_position + Vector2(0, -110) - you
		level.look_at_spot = you + Vector2(clampf(to.x * 0.38, -120.0, 120.0), clampf(to.y * 0.62, -132.0, 50.0))
