class_name LilyKnight
extends Ogre
## The Sleeping Knight, boss of the secret place. A middle one among those who serve in the land of death, and he can talk.
## He steps out of his own statue. Wide cut with the scythe, vanishes into petals and appears beside you,
## lets lilies of light bloom under your feet. Below half health he throws a fan of cold light.

const PETALS := Color("e8e4ff")

var enraged := false
var _last := ""
var _word := 0
var _shown := false
var _gave := false


func _ready() -> void:
	super()
	_shown = get_node_or_null("../../BossFight") == null      # in the test room he is simply there
	visual.visible = _shown


## He is only there from the moment you stand before him.
func _process(_delta: float) -> void:
	if not _shown and state == State.DOWN:
		_shown = true
		visual.visible = true


## He gave the scythe away: from now on his hands are empty.
func let_go() -> void:
	_gave = true


func _update_visual() -> void:
	super()
	if _gave and state == State.DOWN:
		_hold("bare", int(_time * 4.0) % 6)


func _draw() -> void:
	if _shown:
		super()


# --- he can talk ----------------------------------------------------------------

func speaker() -> String:
	return Game.npcs.lily_knight.name


func set_talking(_on: bool) -> void:
	pass


func prompt() -> String:
	return "Talk"


func interact(room: Node) -> void:
	var lines: Array = Game.npcs.lily_knight["king" if Game.is_king_beaten() else "after"]
	room.talk(self, [lines[_word % lines.size()]])
	_word += 1


func look_at_point(at: Vector2) -> void:
	_dir = (at - global_position).normalized()
	_face(_dir)
	if not _shown:
		_shown = true
		visual.visible = true
		Audio.play("shrine")
		start("appear", 0.0)


func show_roar() -> void:
	start("greet", 0.0)


func _move_appear(_player: Player, _delta: float) -> bool:
	var f := int(act_time * 9.0)
	_hold("fade", clampi(7 - f, 0, 7))
	if at_frame("light", 0, 1.0):
		Burst.spawn(get_parent(), position + Vector2(0, -50), PETALS, 40, 90.0, true)
	return f > 8


func _move_greet(_player: Player, _delta: float) -> bool:
	const FPS := 10.0
	if at_frame("ring", 8, FPS):
		Audio.play("slam")
		Shockwave.spawn(get_parent(), position, 120.0, 0.0, 240.0)._hit = true
		Burst.spawn(get_parent(), position, PETALS, 30, 120.0, true)
	return play_move("bloom", FPS)


# --- the fight --------------------------------------------------------------------

func _think(_player: Player, dist: float, _delta: float) -> void:
	if not enraged and health < max_health * 0.5:
		enraged = true
		_anim_speed = 1.15
		start("fan", 7.0)
		return
	var options: Array[String] = []
	if dist < radius + 62.0 and ready_for("cut"):
		options.append("cut")
	if dist > 90.0 and ready_for("step"):
		options.append("step")
	if dist > 50.0 and ready_for("lilies"):
		options.append("lilies")
	if enraged and dist > 70.0 and ready_for("fan"):
		options.append("fan")
	if options.size() > 1:
		options.erase(_last)
	if not options.is_empty() and ready_for("breath"):
		_last = options.pick_random()
		start(_last, {"cut": 1.6, "step": 4.6, "lilies": 5.5, "fan": 7.0}[_last])
	elif dist > radius + 26.0:
		walk_toward(_dir, 1.15 if enraged else 1.0)
	else:
		walk_toward(_dir, 0.0)


## After every move he stands still for a moment.
func _finish() -> void:
	super()
	visual.modulate.a = 1.0
	_cool["breath"] = 0.5 if enraged else 0.85


func _move_cut(player: Player, _delta: float) -> bool:
	const FPS := 11.0
	var f := act_time * FPS * _anim_speed
	if f < 5.0:
		track(player)
	elif f < 8.0:
		velocity = _dir * 135.0
	if at_frame("hit", 7, FPS):
		if strike(player, radius + 60.0, 165.0, 13.0, 200.0):
			player.shake(3.0)
	return play_move("cut", FPS)


## Falls apart into petals, is beside or behind you a moment later, and cuts.
func _move_step(player: Player, _delta: float) -> bool:
	const GONE := 0.75
	if act_time < GONE:
		if at_frame("go", 0, 1.0):
			Audio.play("shoot")
			Burst.spawn(get_parent(), position + Vector2(0, -40), PETALS, 26, 80.0, true)
		_hold("fade", mini(7, int(act_time * 14.0)))
		collision_layer = 0
		return false
	if at_frame("back", 0, 1.0) and player:
		var side := Vector2.from_angle(player.aim.angle() + PI + randf_range(-0.7, 0.7)) * 58.0
		position = (player.global_position + side * Vector2(1, 0.7)).clamp(arena.position, arena.end)
		collision_layer = 2
		track(player)
		Burst.spawn(get_parent(), position + Vector2(0, -40), PETALS, 26, 80.0, true)
	var t := act_time - GONE
	if t < 0.55:
		_hold("fade", clampi(7 - int(t * 14.0), 0, 7))
		return false
	start("cut", 1.6)
	return false


## Rings of light on the floor: two under you, the rest around you. Step out of them.
func _move_lilies(player: Player, _delta: float) -> bool:
	const FPS := 11.0
	if act_time * FPS * _anim_speed < 6.0:
		track(player)
	if at_frame("root", 8, FPS) and player:
		Audio.play("slam")
		player.shake(3.0)
		for i in (7 if enraged else 5):
			var spot := player.global_position + (player.velocity * 0.3 * i if i < 2 else Vector2.from_angle(TAU * i / 5.0 + randf()) * randf_range(55.0, 105.0) * Vector2(1, 0.65))
			_track(GroundBlast.spawn(get_parent(), spot.clamp(arena.position, arena.end), 27.0, 12.0, 0.8 + 0.13 * i, "shade", true))
	return play_move("bloom", FPS)


## A fan of cold light, with gaps to slip through.
func _move_fan(player: Player, _delta: float) -> bool:
	const FPS := 10.0
	if act_time * FPS * _anim_speed < 6.0:
		track(player)
	for wave in 2:
		if at_frame("wave%d" % wave, 7 + wave * 4, FPS):
			Audio.play("shoot")
			for i in 5:
				_light(_dir.rotated(deg_to_rad(22.0) * (i - 2 + 0.5 * wave)))
	return play_move("bloom", FPS)


func _light(dir: Vector2) -> void:
	var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
	p.setup("shade", dir, 150.0, 9.0, false)
	p.position = position + dir * (radius + 6.0)
	get_parent().add_child(p)


func _incapacitate() -> void:
	super()
	visual.modulate.a = 1.0
	Burst.spawn(get_parent(), position + Vector2(0, -40), PETALS, 50, 110.0, true)
