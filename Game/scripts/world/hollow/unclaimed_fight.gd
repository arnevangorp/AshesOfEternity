class_name UnclaimedFight
extends BossFight
## The fight on the Forgotten Landing. First there is only a heap of broken boats. Come close and it stands up. Nobody talks here: only the faces, once, when they wake up.
## Afterwards he is not beaten like the others: he falls apart into the people he was made of, and they can sleep. Only then the Staff of Shadows stands in the black where he was.

const NEAR := 265.0
const AWAKE := "unclaimed_awake"

## The black that lies on this island. Arms grow there too.
@export var pools: PackedVector2Array = []

var _tint: CanvasModulate
var _stirred := false


func begin(level: Level, saved: Dictionary) -> void:
	_level = level
	words = Game.npcs[talk_id]
	reward = "staff_shadows"
	foe = get_node(boss)
	seen = saved.get("seen", false)
	_tint = level.get_node_or_null("Night")
	level.get_node("Hud").add_child(_bars)
	level.get_node("Hud").move_child(_bars, 0)
	foe.went_down.connect(func(_who: Enemy) -> void: _won())
	foe.broke.connect(_break)
	part = Part.OPEN
	if foe.state == Enemy.State.DOWN or LandingQuest.step() >= LandingQuest.Step.BEATEN:
		part = Part.WON
		if foe.state != Enemy.State.DOWN:
			foe.lay_down()
		_lie_down(true)
		_staff()
	else:
		foe.show_pose("asleep", true)


func unlock(_at_once := false) -> void:
	pass


func target() -> Vector2:
	return Vector2.INF


func _physics_process(_delta: float) -> void:
	if part == Part.FIGHT:      # he is wide and tall: look a little to him, and never lose yourself
		var you := _level.player.global_position
		var to: Vector2 = foe.global_position + Vector2(0, -112) - you
		_level.look_at_spot = you + Vector2(clampf(to.x * 0.40, -130.0, 130.0), clampf(to.y * 0.7, -128.0, 60.0))
	if part != Part.OPEN or _level.player.state != Player.State.MOVE or not _level.player.controls_enabled:
		return
	var d: float = _level.player.global_position.distance_to(foe.global_position)
	if d < NEAR + 130.0 and not _stirred:      # something moved. Or not
		_stirred = true
		Audio.play("dig", 0.0)
		foe.dust(5, 60.0)
	if d < NEAR or _level.player.global_position.y < get_node(entry).global_position.y + 40.0:
		_meet()


func _zoom(to: float, seconds: float) -> void:
	create_tween().set_trans(Tween.TRANS_SINE).tween_property(_level.player.camera, "zoom", Vector2(to, to), seconds)


func _dim(c: Color, seconds: float) -> void:
	if _tint:
		create_tween().tween_property(_tint, "color", c, seconds)


func _meet() -> void:
	part = Part.SCENE
	_scene(true)
	_level.goal.announce("", true, 0.0)
	get_node(entry).set_shut(true)
	var p := _level.player
	p.aim = (foe.global_position - p.global_position).normalized()
	p._face(p.aim)
	_level.look_at_spot = foe.global_position + Vector2(-30, -70)
	foe.look_at_point(p.global_position)
	if not seen:
		Audio.play("thunder_far", 0.0)
		_zoom(1.35, 1.4)
		await _wait(1.7)
	else:
		await _wait(0.4)
	foe.show_pose("greet")
	foe._since = 0.0 if not seen else 1.4
	for i in 3:
		Audio.play("dig", 0.1)
		foe.dust(7, 90.0)
		p.shake(1.5 + i)
		await _wait(0.75 if not seen else 0.2)
	if not seen:
		_zoom(1.0, 0.8)
	while foe._since < foe._mark("greet", "eyes"):
		await get_tree().physics_frame
	Audio.play("gather", 0.0)
	Burst.spawn(foe.get_parent(), foe.position + Vector2(0, -120), DeadFx.BRIGHT, 20, 90.0, true)
	while foe._since < foe._mark("greet", "roar"):
		await get_tree().physics_frame
	Audio.play("roar", 0.0)
	p.shake(8.0)
	foe.dust(24, 190.0)
	_bars.title(words.title, words.sub)
	Audio.music(words.music)
	seen = true
	_level.save_state()
	while foe._since < foe._long("greet"):
		await get_tree().physics_frame
	foe.pose = []
	foe.state = Enemy.State.CHASE
	foe._cool["breath"] = 0.8
	foe.passive = false
	_scene(false)
	part = Part.FIGHT
	_level.hud.boss = foe


## Half way the faces open their eyes.
func _break() -> void:
	part = Part.SCENE
	_level.hud.boss = null
	Audio.music("")
	var p := _level.player
	p.shake(5.0)
	await _wait(0.5)
	if p.state == Player.State.DOWN:
		return
	_scene(true)
	_level.look_at_spot = foe.global_position + Vector2(0, -80)
	_dim(Color(0.66, 0.62, 0.84), 1.4)
	_zoom(1.5, 1.4)
	await _wait(1.8)
	Audio.play("shrine", 0.0)
	foe.wake_faces()
	Burst.spawn(foe.get_parent(), foe.position + Vector2(0, -80), DeadFx.BRIGHT, 26, 80.0, true)
	await _wait(0.7)
	if AWAKE not in _level.found_things:
		for line: String in words.faces:
			_level.hud.message(line, 1.25)
			Audio.play("souls", 0.25)
			await _wait(1.3)
		_level.found_things[AWAKE] = true
		_level.save_state()
		await _wait(0.5)
	_zoom(1.0, 0.3)
	foe.show_pose("cry_in")
	await _wait(foe._mark("cry_in", "open"))
	Audio.play("roar", 0.0)
	Audio.play("slam")
	p.shake(13.0)
	for i in 4:
		Shockwave.spawn(foe.get_parent(), foe.position, 520.0, 0.0, 300.0 + i * 70.0)._hit = true
	foe.show_pose("cry", true)
	_bars.title(words.title, words.sub_awake)
	Audio.music(words.music)
	await _wait(1.9)
	_dim(Color(0.78, 0.76, 0.95), 1.2)
	foe.rise()
	_scene(false)
	p.potions_health = maxi(p.potions_health, 2)
	p.potions_mana = maxi(p.potions_mana, 1)
	part = Part.FIGHT
	foe.passive = false
	_level.hud.boss = foe


func _won() -> void:
	part = Part.WON
	_level.hud.boss = null
	Audio.music("")
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	LandingQuest.go(_level, LandingQuest.Step.BEATEN)
	_level.player.shake(6.0)
	_dim(Color(0.86, 0.88, 1.0), 2.0)
	await _wait(1.9)
	if _level.player.state != Player.State.DOWN:
		_scene(true)
		_level.look_at_spot = foe.global_position + Vector2(0, -40)
	await _wait(1.2)
	# they let go of each other
	for i in 10:
		Audio.play("souls", 0.3)
		Burst.spawn(foe.get_parent(), foe.position + Vector2(randf_range(-110, 110), randf_range(-110, -10)), [Color("f4e6ff"), DeadFx.BRIGHT][i % 2], 9, 60.0, true)
		foe.modulate.a = 1.0 - i / 10.0
		if i == 4:
			_lie_down(false)
		await _wait(0.16)
	foe.hide()
	await _wait(2.2)
	Audio.play("shrine", 0.0)
	_staff()
	await _wait(1.8)
	_level.look_at_spot = Vector2.INF
	_scene(false)
	get_node(entry).set_shut(false)
	_level.save_state()
	_level.goal.announce(words.take, false, 8.0)


## The people he was made of, and what is left of two boats.
func _lie_down(at_once: bool) -> void:
	foe.visible = not at_once
	if at_once:
		get_node(entry).set_shut(false, true)
	var middle: Vector2 = foe.position
	for q: Array in [[-92, -34, 1], [104, -26, 2]]:
		_picture(DeadFx.BOATS, Rect2(q[2] * 65, 0, 65, 55), middle + Vector2(q[0], q[1]), 2.0, at_once)
	var spots := [Vector2(-86, 10), Vector2(-14, 26), Vector2(70, 12), Vector2(-46, 54), Vector2(34, 58), Vector2(122, 40)]
	for i in 6:
		var dark := DeadFx.Floor.new()      # they lie on the last of the black
		dark.r = 30.0
		dark.position = middle + spots[i] + Vector2(0, -9)
		foe.get_parent().add_child(dark)
		_picture(DeadFx.SLEEP, Rect2(i * 56, 0, 56, 27), middle + spots[i], 1.0, at_once, i % 2 == 1)


func _picture(tex: Texture2D, part_of: Rect2, at: Vector2, big: float, at_once: bool, flip := false) -> void:
	var s := Sprite2D.new()
	s.texture = tex
	s.region_enabled = true
	s.region_rect = part_of
	s.scale = Vector2(big, big)
	s.flip_h = flip
	s.position = at.round()
	s.offset.y = -part_of.size.y / 2.0
	foe.get_parent().add_child(s)
	if not at_once:
		s.modulate.a = 0.0
		create_tween().tween_property(s, "modulate:a", 1.0, 1.0)


## Only now. It waits until you take it, also after saving and coming back.
func _staff() -> void:
	if not _reward_left():
		return
	var ground := DeadFx.Floor.new()
	ground.r = 26.0
	ground.position = foe.position + Vector2(0, 6)
	foe.get_parent().add_child(ground)
	var drop := WeaponDrop.spawn(foe.get_parent(), foe.position + Vector2(0, 8), reward)
	drop.taken.connect(func() -> void:
		create_tween().tween_property(ground, "r", 0.0, 0.8)
		_level.goal.announce(words.go, false, 9.0))
