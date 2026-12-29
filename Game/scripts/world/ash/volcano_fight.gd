class_name VolcanoFight
extends BossFight
## The last fight of the volcano island. A film when he wakes up; half way he kneels, puts up his hand, and the whole volcano comes down on him (film "volcano", then LavaPour in the
## arena itself); after the fight he talks, and the level is over. Who falls starts again in front of his door (Level puts you at BossStart as soon as the fight has been seen).

const WAKE := "king_awake"
const CHANGE := "volcano_change"

@export var middle := Vector2.ZERO

var _dark: CanvasModulate


func begin(level: Level, saved: Dictionary) -> void:
	(get_node(boss) as VolcanoKing).centre = middle
	_dark = CanvasModulate.new()
	add_child(_dark)
	super(level, saved)
	foe.broke.connect(_break)


func target() -> Vector2:
	return get_node("../World/BossStart").position + Vector2(0, -40) if part == Part.OPEN else super()


func _zoom(to: float, seconds: float) -> void:
	create_tween().set_trans(Tween.TRANS_SINE).tween_property(_level.player.camera, "zoom", Vector2(to, to), seconds)


func _dim(to: Color, seconds: float) -> void:
	create_tween().tween_property(_dark, "color", to, seconds)


## The first time you see him wake up, afterwards he only looks at you.
func _meet() -> void:
	if WAKE not in _level.found_things:
		_level.found_things[WAKE] = true
		part = Part.SCENE
		_level.player.velocity = Vector2.ZERO
		Audio.music("")
		await Film.play_over(_level, "king_awake").over
	super()


func _break() -> void:
	part = Part.SCENE
	_level.hud.boss = null
	Audio.music("")
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	_level.player.shake(4.0)
	await _wait(0.6)
	if _level.player.state == Player.State.DOWN:
		return
	_level.player.controls_enabled = true      # he may just have let you go
	_scene(true)
	var short: bool = CHANGE in _level.found_things
	_level.look_at_spot = foe.global_position + Vector2(0, -50)
	_dim(Color(0.80, 0.72, 0.82), 0.8)
	foe.show_pose("kneel", 11.0)
	var pour := LavaPour.new()
	pour.position = foe.position
	foe.get_parent().add_child(pour)
	if not short:
		_level.found_things[CHANGE] = true
		_level.save_state()
		_zoom(2.0, 0.9)
		await _wait(1.0)
		_bars.say(words.change[0], 1.9)
		await _wait(2.3)
		_bars.say(words.change[1], 2.0)
		await _wait(1.0)
		foe.show_pose("reach", 30.0, true)
		_level.look_at_spot = foe.global_position + Vector2(0, -104)
		Audio.play("gather")
		for i in 14:
			Burst.spawn(foe.get_parent(), foe.position + Vector2(100.0 * (-1.0 if foe.visual.flip_h else 1.0), -196) + Vector2(randf_range(-40, 40), randf_range(-30, 30)), Color("ffb04a"), 3, 40.0, true)
			_level.player.shake(0.6 + i * 0.16)
			await _wait(0.11)
		await Film.play_over(_level, "volcano").over
		Audio.music("")
	else:
		foe.show_pose("reach", 30.0, true)
		await _wait(0.7)
	_zoom(1.0, 0.3)
	_level.look_at_spot = foe.global_position + Vector2(0, -64)
	Audio.play("charge")
	_level.player.shake(5.0)
	await _wait(0.5)
	pour.fall()
	_level.player.shake(12.0)
	_flash(0.7)
	await _wait(0.22)
	foe.visual.hide()
	for i in 8:
		_level.player.shake(5.0)
		Burst.spawn(foe.get_parent(), foe.position + Vector2(randf_range(-70, 70), -10), Color("ffb04a"), 10, 200.0, true)
		await _wait(0.16)
	pour.cool()
	await _wait(0.9)
	for i in 5:
		_level.player.shake(1.5 + i * 0.8)
		Audio.play("step", 0.2)
		await _wait(0.13)
	Audio.play("roar")
	Audio.play("slam")
	Audio.play("fire")
	pour.open()
	foe.visual.show()
	foe.lit = true
	foe.show_pose("b_burst", 30.0, true)
	_flash(1.0)
	_level.player.shake(14.0)
	for i in 3:
		Shockwave.spawn(foe.get_parent(), foe.position, 460.0, 0.0, 330.0 + i * 70.0)._hit = true
	_dim(Color(0.96, 0.88, 0.90), 0.6)
	_bars.title(words.title, words.sub_burning)
	Audio.music(words.music)
	await _wait(1.8)
	pour.queue_free()
	foe.rise()
	_level.look_at_spot = Vector2.INF
	_scene(false)
	_level.player.potions_health = maxi(_level.player.potions_health, 3)
	_level.player.potions_mana = maxi(_level.player.potions_mana, 2)
	part = Part.FIGHT
	foe.passive = false
	_level.hud.boss = foe


func _flash(strong: float) -> void:
	var c := ColorRect.new()
	c.color = Color(1.0, 0.86, 0.6, strong)
	c.size = Vector2(640, 360)
	c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_level.get_node("Hud").add_child(c)
	var t := c.create_tween()
	t.tween_property(c, "color:a", 0.0, 0.5)
	t.tween_callback(c.queue_free)


func _won() -> void:
	_dim(Color.WHITE, 1.5)
	await super()
