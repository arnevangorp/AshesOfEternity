class_name MagmaFight
extends BossFight
## The fight inside the volcano. In the middle a film that is played by himself: his cape burns and becomes wings. After it the mountain breaks out,
## and Azrael turns his head (film "eruption"). Then the door is open and the lava comes: out, into the caves.

const CHANGE := "magma_change"
const FILM := "eruption_film"

@export var floor_node: NodePath

var hall: ArenaFloor
var _rumble := 0.0


func begin(level: Level, saved: Dictionary) -> void:
	hall = get_node(floor_node)
	(get_node(boss) as MagmaLord).centre = hall.position
	super(level, saved)
	foe.broke.connect(_break)


## Into the hall, not to a door.
func target() -> Vector2:
	return foe.global_position + Vector2(0, -20) if part == Part.OPEN else super()


func _zoom(to: float, seconds: float) -> void:
	var t := create_tween().set_trans(Tween.TRANS_SINE)
	t.tween_property(_level.player.camera, "zoom", Vector2(to, to), seconds)


func _break() -> void:
	part = Part.SCENE
	_level.hud.boss = null
	Audio.music("")
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	_level.player.shake(4.0)
	await _wait(0.5)
	if _level.player.state == Player.State.DOWN:
		return
	_scene(true)
	hall.origin = foe.global_position + Vector2(0, 8) - hall.global_position
	hall.dim(Color(0.86, 0.78, 0.83), 0.8)
	var short: bool = CHANGE in _level.found_things
	_level.look_at_spot = foe.global_position + Vector2(0, -56)
	await _wait(0.5)
	foe.show_pose("kneel", 5.0)
	if short:
		await _wait(0.6)
	else:
		_level.found_things[CHANGE] = true
		_level.save_state()
		_zoom(2.0, 0.9)
		await _wait(1.0)
		_bars.say(words.change[0], 1.5)
		await _wait(1.9)
		hall.from_middle = true
		var t := create_tween()
		t.tween_property(hall, "grown", 0.99, 2.6)
		Audio.play("slam")
		_level.player.shake(5.0)
		_bars.say(words.change[1], 2.6)
		await _wait(1.0)
		foe.show_pose("burn", 3.2, true)
		_level.player.shake(3.0)
		await _wait(2.0)
		_level.look_at_spot = foe.global_position + Vector2(0, -104)      # he looks up
		_zoom(3.2, 0.5)
		Audio.play("charge")
		_bars.say(words.change[2], 2.0)
		await _wait(2.2)
		_level.look_at_spot = foe.global_position + Vector2(0, -60)
		_zoom(2.0, 0.3)
		Audio.play("fire")
		for i in 9:      # the cape
			for side: float in [-1.0, 1.0]:
				GroundFire.light(foe.get_parent(), foe.position + Vector2(side * (20.0 + i * 5.0), 2.0 - randf() * i * 7.0), 1.1, 0.0, 1.0)
				Burst.spawn(foe.get_parent(), foe.position + Vector2(side * (26.0 + i * 4.0), -20.0 - i * 9.0), Color("ff9a3c"), 5, 70.0, true)
			_level.player.shake(2.0 + i * 0.4)
			await _wait(0.14)
	foe.show_pose("fold", 12.0, true)
	_flash()
	Audio.play("gather")
	await _wait(0.55)
	foe.show_pose("open", 22.0, true)
	_zoom(1.0, 0.35)
	_flash()
	Audio.play("roar")
	Audio.play("slam")
	_level.player.shake(9.0)
	hall.from_middle = true
	hall.grown = 0.99
	var up := create_tween().set_trans(Tween.TRANS_SINE)
	up.tween_property(hall, "spout", 1.0, 0.3)
	up.tween_interval(0.7)
	up.tween_property(hall, "spout", 0.0, 0.6)
	Shockwave.spawn(foe.get_parent(), foe.position, 420.0, 0.0, 420.0)._hit = true
	FireRing.light(foe.get_parent(), hall.position, hall.inner, 0.05, 1.5, 0.0)
	await _wait(0.4)
	_bars.title(words.title, words.sub_burning)
	Audio.music(words.music)
	foe.rise()
	await _wait(1.7)
	hall.break_open()
	_level.look_at_spot = Vector2.INF
	_scene(false)
	_level.player.potions_health = maxi(_level.player.potions_health, 2)
	part = Part.FIGHT
	foe.passive = false
	_level.hud.boss = foe


func _flash() -> void:
	var c := ColorRect.new()
	c.color = Color(1.0, 0.86, 0.6, 0.85)
	c.size = Vector2(640, 360)
	c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_level.get_node("Hud").add_child(c)
	var t := c.create_tween()
	t.tween_property(c, "color:a", 0.0, 0.5)
	t.tween_callback(c.queue_free)


func _won() -> void:
	hall.calm()
	await super()


## The last words are said: the mountain answers. The door opens, and now you should run.
func _open_all(at_once := false) -> void:
	if not at_once and FILM not in _level.found_things:
		_level.found_things[FILM] = true
		_level.save_state()
		await get_tree().process_frame      # first let the last word of the fight pass
		await Film.play_over(_level, "eruption").over
		_level.player.shake(9.0)
		Audio.play("slam")
		_level.goal.announce(words.go, true, 9.0)
	super(at_once)
	Audio.music("music_escape")


## As long as you stay in here the roof comes down, but not on your head: it is only meant to make you go.
func _process(delta: float) -> void:
	if part != Part.WON or _level.visiting or _level.finished or _level.player.state == Player.State.DOWN or not _level.player.controls_enabled:
		return
	_rumble -= delta
	if _rumble <= 0.0:
		_rumble = randf_range(1.1, 2.2)
		_level.player.shake(randf_range(2.0, 4.5))
		for i in 2:
			SkyDrop.drop(foe.get_parent(), _level.player.position + Vector2.from_angle(randf() * TAU) * randf_range(60.0, 190.0) * Vector2(1, 0.7), true, 6.0, 1.1)
