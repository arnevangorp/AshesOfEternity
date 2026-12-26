class_name DrayRoom
extends GameRoom
## The last hall, on its own: you stand at the gate with the Ash Cloak and the Raven Sword, he sits at the end. Nothing is saved.
## The films come once; whoever falls starts again in front of the gate and goes straight into the fight.

enum Part { WALK, SCENE, FIGHT, WON }

static var seen := false
static var seen_sky := false
## He has been the sky already: whoever falls then starts again there.
static var reached_sky := false

var part := Part.WALK
var view: HallView
var words: Dictionary = {}      # filled when the room is ready: as the first scene of its own .exe it is made before the texts are read
var _bars := FilmBars.new()
var _line := SpokenLine.new()
var _sleeper: Sprite2D
var _scythe: Sprite2D       # once he is on his feet, Death's scythe lies on the floor
var _broken: BrokenScythe      # what you pick up at the end
var _t := 0.0
var _bar_on := 0.0
var _bar: StaticBody2D
var _middle := Vector2.ZERO

@onready var foe: Variant = $World/Dray


func _room_ready() -> void:
	words = Game.npcs.dray
	help.queue_free()
	help = null
	view = HallView.new()
	add_child(view)
	move_child(view, 0)
	_middle = Vector2(view.info.center[0], view.info.center[1] + 8.0) * 2.0
	_build()
	Audio.music("")
	Audio.weather("wind")
	player.owned.clear()
	player.give_weapon("death_sword")
	player.outfits.assign(["ash"])
	player.set_outfit("ash")
	player.potions_health = 5
	player.potions_mana = 4
	player.safe_time = 1.3
	player.heal_amount = 55.0
	hud.set_tier(3)
	$Hud.add_child(_bars)
	$Hud.move_child(_bars, 0)
	$Hud.add_child(_line)
	lean = Vector2(0.52, 120.0)
	foe.hall = _middle
	foe.hall_size = Vector2(258, 149) * 2.0
	foe.broke.connect(_break)
	foe.went_down.connect(func(_who: Enemy) -> void: _won())
	foe.says.connect(_line.say)
	pause_menu.set_note("%s run     %s strike     %s lost souls     %s and %s potions" % [Game.key_name("sprint"), Game.key_name("attack"), Game.key_name("ability"), Game.key_name("potion_health"), Game.key_name("potion_mana")])
	if seen:
		player.position = Vector2(720, 960)
		player.camera.reset_smoothing()
	else:
		await get_tree().create_timer(1.4).timeout
		hud.message("%s run   %s or left mouse: strike   %s or right mouse: the lost souls" % [Game.key_name("sprint"), Game.key_name("attack"), Game.key_name("ability")], 7.0)


func pause_items() -> Array:
	return [["resume", "Resume"], ["again", "From the beginning, with the films"], ["settings", "Settings"], ["quit", "Quit"]]


func _on_pause_action(id: String) -> void:
	match id:
		"again":
			seen = false
			seen_sky = false
			reached_sky = false
			Game.change_scene(scene_file_path)
		"quit":
			get_tree().quit()


func retry() -> void:
	Game.change_scene(scene_file_path)


# --- the place ---------------------------------------------------------------

func _build() -> void:
	player.camera.limit_right = 2080
	player.camera.limit_bottom = 1360
	var line: Array = view.info.outline
	for i in line.size():
		var a := Vector2(line[i][0], line[i][1]) * 2.0
		var b := Vector2(line[(i + 1) % line.size()][0], line[(i + 1) % line.size()][1]) * 2.0
		_wall($Walls, a, b)
	var gate := Vector2(view.info.gate[0], view.info.gate[1]) * 2.0
	for row: Array in [["gate_back", view.info.gate_back_y], ["gate_front", view.info.gate_front_y]]:
		var s := Sprite2D.new()
		s.texture = load(HallView.DIR + row[0] + ".png")
		s.centered = false
		s.scale = Vector2(2, 2)
		s.position = Vector2(gate.x, float(row[1]) * 2.0)
		s.offset.y = -s.texture.get_height() + (gate.y / 2.0 - float(row[1]))
		world.add_child(s)
	_sleeper = Sprite2D.new()
	_sleeper.texture = load(HallView.DIR + "asleep.png")
	_sleeper.hframes = 8
	_sleeper.scale = Vector2(2, 2)
	_sleeper.centered = false
	_sleeper.offset = Vector2(-50, -108)
	_sleeper.position = Vector2(view.info.center[0], view.info.center[1] - view.info.radius[1] + 68.0) * 2.0
	world.add_child(_sleeper)
	_scythe = Sprite2D.new()
	_scythe.texture = load(HallView.DIR + "scythe_floor.png")
	_scythe.scale = Vector2(2, 2)
	_scythe.position = _middle + Vector2(300, 110)
	_scythe.z_index = -6
	_scythe.hide()
	world.add_child(_scythe)
	foe.position = _middle + Vector2(0, -150)
	foe.hide()
	foe.remove_from_group("hittable")
	foe.collision_layer = 0


func _wall(on: StaticBody2D, a: Vector2, b: Vector2) -> void:
	var c := CollisionShape2D.new()
	var box := RectangleShape2D.new()
	box.size = Vector2(a.distance_to(b) + 6.0, 12.0)
	c.shape = box
	c.position = (a + b) / 2.0
	c.rotation = (b - a).angle()
	on.add_child(c)


## Light closes the gate behind you.
func _shut(on: bool) -> void:
	if on and _bar == null:
		_bar = StaticBody2D.new()
		_bar.collision_layer = 1
		add_child(_bar)
		_wall(_bar, _bar_end(0), _bar_end(1))
		var glow := Node2D.new()
		glow.draw.connect(_draw_bar.bind(glow))
		glow.name = "Glow"
		glow.position.y = _bar_end(1).y
		world.add_child(glow)
		_bar.set_meta("glow", glow)
		Audio.play("dray_ring")
	elif not on and _bar:
		_bar.get_meta("glow").queue_free()
		_bar.queue_free()
		_bar = null


func _bar_end(i: int) -> Vector2:
	return Vector2(view.info.bar[i][0], view.info.bar[i][1]) * 2.0


func _draw_bar(on: Node2D) -> void:
	var a := _bar_end(0) - on.position
	var b := _bar_end(1) - on.position
	for i in 26:
		var p := a.lerp(b, i / 25.0).round()
		var h := (96.0 + sin(_t * 3.0 + i * 0.8) * 14.0) * _bar_on
		on.draw_rect(Rect2(p.x - 1, p.y - h, 2, h), Color(0.72, 0.5, 1.0, 0.30 + 0.22 * sin(_t * 5.0 + i * 1.7)))
		on.draw_rect(Rect2(p.x - 1, p.y - fmod(_t * 60.0 + i * 37.0, 100.0) * _bar_on, 2, 6), Color(0.95, 0.88, 1.0, 0.8))


func _process(delta: float) -> void:
	super(delta)
	_t += delta
	_sleeper.frame = int(_t * 4.0) % 8
	_bar_on = move_toward(_bar_on, 1.0 if _bar else 0.0, delta * 1.6)
	if _bar:
		_bar.get_meta("glow").queue_redraw()
	if part == Part.WALK and player.state == Player.State.MOVE and player.position.x > 900.0 and player.position.distance_to(_middle) < 480.0:
		_meet()


# --- the scenes ----------------------------------------------------------------

func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _scene(on: bool) -> void:
	_bars.roll(on)
	player.controls_enabled = not on
	player.velocity = Vector2.ZERO
	hud.set_quiet(on)


func _meet() -> void:
	part = Part.SCENE
	_scene(true)
	hud.message("", 0.01)
	_shut(true)
	player.shake(3.0)
	if not seen:
		await _wait(1.0)
		await Film.play_over(self, "wake").over
		player.position = _middle + Vector2(0, 92)
	player._face(Vector2.UP)
	player.aim = Vector2.UP
	_sleeper.hide()
	_scythe.show()
	foe.show()
	foe.look_at_point(player.global_position)
	foe.visual.modulate.a = 1.0
	Burst.spawn(world, foe.position + Vector2(0, -60), Color("b583ff"), 40, 200.0)
	Audio.play("dray_appear")
	look_at_spot = foe.global_position + Vector2(0, -50)
	await _wait(0.9)
	if reached_sky:      # straight on where you fell
		_turn_to_sky()
		return
	talk(foe, words.again if seen else words.meet, _challenge)


func _challenge() -> void:
	seen = true
	_bars.title(words.title, words.sub)
	Audio.weather("")
	Audio.music(words.music)
	foe.show_himself()
	await _wait(1.9)
	_fight()


func _fight() -> void:
	look_at_spot = Vector2.INF
	_scene(false)
	part = Part.FIGHT
	foe.add_to_group("hittable")
	foe.collision_layer = 2
	foe.passive = false
	hud.boss = foe


func _clear() -> void:
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()


## His first life is over. He is on his knee, and looks up.
func _break() -> void:
	part = Part.SCENE
	hud.boss = null
	Audio.music("")
	Audio.weather("wind")
	_clear()
	player.shake(5.0)
	await _wait(1.5)
	if player.state == Player.State.DOWN:
		return
	_scene(true)
	look_at_spot = foe.global_position + Vector2(0, -50)
	await _wait(1.1)
	if not seen_sky:
		seen_sky = true
		await Film.play_over(self, "sky").over
	reached_sky = true
	player.restore_all()
	_turn_to_sky()


func _turn_to_sky() -> void:
	create_tween().tween_property(_scythe, "modulate", Color(0.5, 0.45, 0.62), 1.5)
	view.turn(true)
	Audio.weather("")
	foe.passive = true
	foe.rise()
	hud.boss = null
	_bars.title(words.title, words.sub_sky)
	Audio.music("music_ender_cosmic")
	player.shake(8.0)
	player.potions_health = maxi(player.potions_health, 5)
	player.potions_mana = maxi(player.potions_mana, 3)
	await _wait(2.1)
	_fight()


func _won() -> void:
	part = Part.WON
	reached_sky = false
	hud.boss = null
	Audio.music("")
	Audio.weather("wind")
	_clear()
	player.shake(5.0)
	view.turn(false)
	await _wait(2.4)
	_scene(true)
	look_at_spot = foe.global_position + Vector2(0, -30)
	await _wait(1.2)
	await Film.play_over(self, "rest").over
	foe.queue_free()
	_sleeper.texture = load("res://assets/films/r6_dray.png")      # the same sleeper, his lap is empty now
	_sleeper.offset = Vector2(-60, -128)
	_sleeper.show()
	_scythe.modulate = Color.WHITE
	_broken = BrokenScythe.new()
	_broken.position = _scythe.position + Vector2(-90, 6)
	world.add_child(_broken)
	player.position = _middle + Vector2(0, 40)
	player.restore_all()
	player.state = Player.State.MOVE
	look_at_spot = Vector2.INF
	_scene(false)
	hud.message("Something on the floor is still beating.", 9.0)


## You bend down for it. It mends, and you are what it was waiting for.
func take_scythe() -> void:
	part = Part.SCENE
	_scene(true)
	player.velocity = Vector2.ZERO
	player._face((_broken.global_position - player.global_position).normalized())
	look_at_spot = _broken.global_position
	Audio.play("shrine")
	player.shake(3.0)
	Burst.spawn(world, _broken.position, Color("cfa8ff"), 50, 160.0, true)
	await _wait(1.5)
	await Film.play_over(self, "reborn").over
	_broken.queue_free()
	_scythe.hide()
	_sleeper.hide()
	player.outfits.append("death")
	player.set_outfit("death")
	player.give_weapon("death_scythe")
	player.position = _middle + Vector2(0, -60)
	player._face(Vector2.DOWN)
	player.restore_all()
	player.state = Player.State.MOVE
	look_at_spot = Vector2.INF
	part = Part.WON
	_scene(false)
	_shut(false)
	for n in 5:
		Burst.spawn(world, _sleeper.position + Vector2(randf_range(-40, 40), -randf_range(10, 120)), Color("e6ccff"), 8, 40.0, true)
	hud.message("The chair is empty. %s: from the beginning, or quit." % Game.key_name("pause"), 14.0)
