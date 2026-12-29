class_name VorathFight
extends BossFight
## The secret of the third island. You touch the star in the room behind the slab, it goes black, and you stand in it (Cosmos). There is Vorath. The hardest fight of the game, in two halves.
## Afterwards the Sleeping Star is the Star Eater again and the Cosmic Cloak is yours (StarGift). Who falls stands in front of the altar again; the second time it goes much faster.
## This place does not finish like a level: it is done (hollow_secret) when he kneels, and a door of light brings you back to the long road.

const TOUCHED := "first_star"
const BROKEN := "star_breaks"
const ROAD := "res://scenes/world/hollow_2.tscn"
const BACK := "SlabSpot"

@export var star: NodePath
@export var cosmos: NodePath
@export var room_dark: NodePath

var _star: FirstStar
var _sky: Cosmos
var _black: Sprite2D
var _in_sky := false
var _named := false
var _door: StarDoor


func begin(level: Level, saved: Dictionary) -> void:
	_level = level
	words = Game.npcs[talk_id]
	foe = get_node(boss)
	seen = saved.get("seen", false)
	_star = get_node(star)
	_star.fight = self
	_sky = get_node(cosmos)
	_black = get_node(room_dark)
	_black.modulate.a = 0.0
	foe.centre = _sky.position
	foe.cosmos = _sky
	foe.arena = Rect2(_sky.position - Vector2(Cosmos.RX, Cosmos.RY) * 0.9, Vector2(Cosmos.RX, Cosmos.RY) * 1.8)
	level.get_node("Hud").add_child(_bars)
	level.get_node("Hud").move_child(_bars, 0)
	foe.went_down.connect(func(_who: Enemy) -> void: _won())
	foe.broke.connect(_break)
	part = Part.OPEN
	if Game.is_done(level.level_id):
		part = Part.WON
		_star.gone = true
		_black.modulate.a = 0.55
	elif TOUCHED in level.found_things:
		level.goal.announce("It shines again, as if nothing happened.", false, 6.0)


func unlock(_at_once := false) -> void:
	pass


func target() -> Vector2:
	return Vector2.INF


## Down out of the room: back to the long road.
func _physics_process(_delta: float) -> void:
	if part == Part.FIGHT:      # he is tall: the camera looks at his chest, not at his feet, and you always stay in the picture
		var you := _level.player.global_position
		var to: Vector2 = foe.global_position + Vector2(0, -74) - you
		_level.look_at_spot = you + Vector2(clampf(to.x * 0.42, -120.0, 120.0), clampf(to.y * 0.72, -112.0, 60.0))
	if _in_sky or part == Part.SCENE or _level.player.state != Player.State.MOVE or not _level.player.controls_enabled:
		return
	var up := clampf((1180.0 - _level.player.position.y) * 0.4, 0.0, 112.0)      # near the altar you look up at the star
	_level.look_at_spot = _level.player.global_position + Vector2(0, -up - 16.0)
	if _level.player.position.y > 1070.0 and Input.is_action_pressed("move_down"):
		part = Part.SCENE
		_level.travel(ROAD, BACK)


func _zoom(to: float, seconds: float) -> void:
	create_tween().set_trans(Tween.TRANS_SINE).tween_property(_level.player.camera, "zoom", Vector2(to, to), seconds)


## You put your hand on it.
func touch() -> void:
	part = Part.SCENE
	_scene(true)
	var p := _level.player
	p.aim = Vector2.UP
	p._face(Vector2.UP)
	var first: bool = TOUCHED not in _level.found_things
	_level.look_at_spot = _star.global_position + Vector2(0, -114)
	Audio.music("")
	if first:
		_zoom(1.5, 1.4)
		create_tween().tween_property(p, "position", _star.position + Vector2(0, 4), 0.8)
		await _wait(1.7)
		Audio.play("shrine", 0.0)
		for i in 8:
			Burst.spawn(p.get_parent(), _star.position + FirstStar.HIGH, Color("d48cff"), 4, 50.0, true)
			p.shake(0.3 + i * 0.15)
			await _wait(0.14)
		await _wait(0.5)
	Audio.play("hole", 0.0)
	var out := 1.7 if first else 0.5
	create_tween().tween_property(_star, "black", 1.0, out)
	create_tween().tween_property(_black, "modulate:a", 1.0, out)
	await _wait(out + (0.8 if first else 0.05))
	Audio.play("slam")
	p.shake(5.0)
	_star.z_index = 60
	create_tween().set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN).tween_property(_star, "dark", 760.0, 1.1 if first else 0.5)
	await _wait(1.2 if first else 0.55)
	if first:
		_level.found_things[TOUCHED] = true
		_level.save_state()
		_go_in(true)
		await Film.play_over(_level, "first_star").over
		_named = true
		Audio.weather("wind")
	else:
		_go_in(false)
	await _arrive(first)


## Out of the room, into the star.
func _go_in(dark: bool) -> void:
	_in_sky = true
	var p := _level.player
	p.global_position = _sky.position + Vector2(-150, 96)
	p.velocity = Vector2.ZERO
	p.aim = Vector2.DOWN if dark else Vector2.RIGHT
	p._face(p.aim)
	var c := p.camera
	var half := _sky.first.texture.get_size()
	c.limit_left = int(_sky.position.x - half.x)
	c.limit_right = int(_sky.position.x + half.x)
	c.limit_top = int(_sky.position.y + _sky.first.position.y - half.y)
	c.limit_bottom = int(_sky.position.y + _sky.first.position.y + half.y)
	c.zoom = Vector2(2, 2) if dark else Vector2.ONE
	_level.look_at_spot = p.global_position + Vector2(0, -30)
	c.position = Vector2(0, -30)
	c.reset_smoothing()
	_star.hide()
	foe.position = _sky.position + Vector2(90, 20)
	foe.look_at_point(p.global_position)
	foe.visible = not dark
	_sky.people = [p, foe]
	_sky.active = true
	_level.get_node("Petals").hide()
	if dark:
		_sky.first.modulate = Color.BLACK


func _arrive(first: bool) -> void:
	var p := _level.player
	if first:
		# nothing. Then steps, then the sky
		await _wait(0.9)
		for way: Vector2 in [Vector2.LEFT, Vector2.RIGHT, Vector2.DOWN]:
			p.aim = way
			p._face(way)
			await _wait(0.75)
		Audio.play("shrine", 0.0)
		_sky.light(true, 2.4)
		await _wait(2.0)
		_zoom(1.0, 1.8)
		p.aim = Vector2.RIGHT
		p._face(Vector2.RIGHT)
		_level.look_at_spot = foe.global_position + Vector2(-60, -70)
		await _wait(1.2)
		# he was there all the time
		foe.modulate.a = 0.0
		foe.show()
		for i in 9:
			foe.modulate.a = (i + 1) / 9.0
			for k in 5:
				Burst.spawn(foe.get_parent(), foe.position + Vector2(randf_range(-80, 80), randf_range(-190, -10)), Color("d48cff"), 2, 30.0, true)
			await _wait(0.13)
		Audio.play("thunder_far", 0.0)
		await _wait(0.8)
	else:
		_sky.first.modulate = Color.WHITE
		_level.look_at_spot = foe.global_position + Vector2(-40, -60)
		await _wait(0.5)
	_level.talk(foe, words.again if seen else words.meet, _challenge)


func _challenge() -> void:
	seen = true
	_level.save_state()
	if not _named:      # the film has just shown his name
		_bars.title(words.title, words.sub)
	_named = false
	Audio.music(words.music)
	foe.show_roar()
	_level.player.shake(5.0)
	foe.state = Enemy.State.CHASE
	foe.passive = false
	await _wait(3.0)
	_level.look_at_spot = Vector2.INF
	_scene(false)
	part = Part.FIGHT
	_level.hud.boss = foe


func _break() -> void:
	part = Part.SCENE
	_level.hud.boss = null
	Audio.music("")
	var p := _level.player
	p.shake(6.0)
	await _wait(0.5)
	if p.state == Player.State.DOWN:
		return
	_scene(true)
	_level.look_at_spot = foe.global_position + Vector2(0, -70)
	await _wait(1.1)
	if BROKEN not in _level.found_things:
		_level.found_things[BROKEN] = true
		_level.save_state()
		_zoom(1.6, 0.8)
		await _wait(0.9)
		await Film.play_over(_level, "star_breaks").over
		_named = true
	foe.turn_to_sky()
	foe.show_pose("burst", 30.0, true)
	_zoom(1.0, 0.4)
	_sky.change(0.9)
	_flash()
	p.shake(14.0)
	Audio.play("slam")
	Audio.play("roar")
	Burst.spawn(foe.get_parent(), foe.position + Vector2(0, -90), Color("ffb0f0"), 90, 320.0, true)
	for i in 3:
		Shockwave.spawn(foe.get_parent(), foe.position, 460.0, 0.0, 330.0 + i * 70.0)._hit = true
	if not _named:
		_bars.title(words.title, words.sub_sky)
	_named = false
	Audio.music(words.music)
	await _wait(2.4)
	foe.rise()
	_level.look_at_spot = Vector2.INF
	_scene(false)
	p.potions_health = maxi(p.potions_health, 2)
	p.potions_mana = maxi(p.potions_mana, 1)
	part = Part.FIGHT
	foe.passive = false
	_level.hud.boss = foe


func _flash() -> void:
	var c := ColorRect.new()
	c.color = Color(0.96, 0.88, 1.0)
	c.size = Vector2(640, 360)
	c.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_level.get_node("Hud").add_child(c)
	var t := c.create_tween()
	t.tween_property(c, "color:a", 0.0, 0.6)
	t.tween_callback(c.queue_free)


func _won() -> void:
	part = Part.WON
	_level.hud.boss = null
	Audio.music("")
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	_sky.shrink(1.0, 1.0)
	_sky.dim(Color.WHITE, 1.0)
	_yours()
	_level.player.shake(8.0)
	await _wait(2.6)
	if _level.player.state == Player.State.DOWN:      # both at once: the victory stays
		return
	_scene(true)
	_level.look_at_spot = foe.global_position + Vector2(0, -50)
	await _wait(0.9)
	_level.talk(foe, words.beaten, _gift)


## Written down at once, so nothing can be lost while you watch.
func _yours() -> void:
	var p := _level.player
	Game.progress.star_awake = true
	for i in Game.weapons.size():
		if Game.weapons[i].id == "star_asleep":
			p.owned.erase(i)
	p.give_weapon("star_eater", false)
	if "cosmic" not in p.outfits:
		p.outfits.append("cosmic")
	Game.complete_level(_level.level_id)
	_level.save_state()


func _gift() -> void:
	var p := _level.player
	_scene(true)
	_level.look_at_spot = p.global_position.lerp(foe.global_position, 0.35) + Vector2(0, -50)
	await _wait(0.8)
	var gift := StarGift.new()
	_level.add_child(gift)
	await gift.play(_level, foe)
	_level.save_state()
	_scene(false)
	_level.look_at_spot = Vector2.INF
	Audio.music("music_hollow")
	_level.hud.message("The Star Eater is awake.   The Cosmic Cloak is yours.", 6.0)
	_level.goal.announce(words.go, true, 10.0)
	foe.add_to_group("interactable")
	_door = StarDoor.new()
	_door.position = _sky.pull_in(_sky.position + Vector2(0, 230 if p.position.y < _sky.position.y else -190))
	_door.used.connect(func() -> void: _level.travel(ROAD, BACK))
	foe.get_parent().add_child(_door)
