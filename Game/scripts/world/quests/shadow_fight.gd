class_name ShadowFight
extends QuestFight
## The garden at night. What the old Death left behind stands up out of his flowers. When it is over the sun comes up.

const NIGHT := Color(0.52, 0.54, 0.86)
const DAY := Color(1, 1, 1)

static var seen := false
var quest: HouseQuest
var _tint: CanvasModulate


func begin(in_level: Level, p_quest: HouseQuest) -> void:
	quest = p_quest
	words = HouseQuest.words_().shadow
	var from := in_level.world.get_node("BossStart").position as Vector2
	_prepare(in_level, "res://scenes/actors/quests/last_shadow.tscn", from + Vector2(120, -96), Rect2(from.x - 440, from.y - 330, 830, 420))
	_tint = level.get_node("Night")
	_tint.color = NIGHT
	foe.night = _tint
	foe.visual.modulate = Color(1.6, 1.42, 1.06)      # the night is blue; his trim and folds stay clear, like the other bosses
	foe.visible = false
	level.get_node("Petals").visible = false
	Audio.music("")
	Audio.weather.call_deferred("wind")
	var p := level.player
	p.position = from
	p.reset_physics_interpolation()
	p.aim = Vector2.UP
	p._face(Vector2.UP)
	p.camera.reset_smoothing()
	_rise.call_deferred()


func _rise() -> void:
	var p := level.player
	_film(true)
	level.look_at_spot = foe.position + Vector2(-30, -112)
	await _wait(1.6 if not seen else 0.7)
	foe.look_at_point(p.global_position)
	foe.visible = true
	foe.show_pose("greet")
	Audio.play("hole", 0.0)
	Burst.spawn(foe.get_parent(), foe.position, ShadeFx.DARK, 30, 120.0, true)
	await _until("greet", "eyes")
	Audio.play("gather", 0.0)
	foe.set_physics_process(false)      # he looks at you
	await _say(quest.voice(words.title, foe.position), words.again if seen else words.meet)
	foe.set_physics_process(true)
	await _until("greet", "roar")
	Audio.play("swing", 0.0)
	Audio.play("dray_appear", 0.0)
	p.shake(8.0)
	_bars.title(words.title, words.sub)
	Audio.music("music_shadow")
	seen = true
	while foe._since < foe._long("greet"):
		await get_tree().physics_frame
	_go()


func _half() -> void:
	_stop()
	var p := level.player
	p.shake(5.0)
	await _wait(0.6)
	if p.state == Player.State.DOWN:
		return
	_film(true)
	level.look_at_spot = foe.position + Vector2(-30, -112)
	_zoom(1.3, 1.0)
	create_tween().tween_property(_tint, "color", NIGHT * Color(0.72, 0.70, 0.86), 1.2)
	await _wait(1.3)
	await _say(quest.voice(words.title, foe.position), words.half)
	_zoom(1.0, 0.4)
	foe.show_pose("call_in")
	await _wait(foe._long("call_in"))
	foe.show_pose("call", true)
	Audio.play("roar", 0.0)
	p.shake(9.0)
	for i in 12:
		Burst.spawn(foe.get_parent(), foe.position + Vector2.from_angle(TAU * i / 12.0) * Vector2(90, 50), ShadeFx.MOON, 5, 90.0, true)
	_bars.title(words.title, words.sub2)
	Audio.music("music_shadow")
	await _wait(1.2)
	foe.rise()
	p.potions_health = maxi(p.potions_health, 2)
	p.potions_mana = maxi(p.potions_mana, 1)
	_go()


## Morning.
func _won() -> void:
	_stop()
	HouseQuest.reach(level, HouseQuest.Step.MORNING)
	var p := level.player
	p.shake(6.0)
	await _wait(1.6)
	var standing := p.state != Player.State.DOWN
	if standing:
		_film(true)
		level.look_at_spot = foe.position + Vector2(-30, -112)
	foe.state = Enemy.State.IDLE
	foe.passive = true
	foe.show_pose("mourn", true)
	create_tween().tween_property(_tint, "color", Color(1.0, 0.80, 0.72), 5.0)
	create_tween().tween_property(foe.visual, "modulate", Color.WHITE, 4.0)
	Audio.weather("")
	Audio.music("music_garden")
	if standing:
		await _say(quest.voice(words.title, foe.position), words.beaten)
	for i in 14:
		Burst.spawn(foe.get_parent(), foe.position + Vector2(randf_range(-50, 50), randf_range(-150, -10)), [Color("ffe6ac"), Color("fff8e4")][i % 2], 7, 50.0, true)
		foe.modulate.a = 1.0 - i / 14.0
		await _wait(0.14)
	foe.queue_free()
	level.get_node("Petals").visible = true
	create_tween().tween_property(_tint, "color", DAY, 4.0)
	Audio.play("shrine", 0.0)
	if standing:
		await _wait(1.0)
		quest.morning()
	else:      # you fell in the same moment: he comes when you are back
		level.look_at_spot = Vector2.INF
