class_name AzraelMorning
extends StaticBody2D
## Azrael in the garden, when The Last Shadow is gone and the sun comes up. He comes down to the bench with the two cups, says what he thinks of you, and stays there when you go.
## Words: data/house.json "azrael". progress.azrael_garden = he was here.

var quest: HouseQuest
var words: Dictionary = {}
var visual := ActorVisual.new()
var _up := 520.0


func _ready() -> void:
	z_index = 0
	add_child(visual)
	visual.setup("res://assets/characters/enemies/azrael_fallen", "azrael_fallen")
	visual.play("fly_side")
	words = HouseQuest.words_().azrael
	modulate.a = 0.0


func speaker() -> String:
	return words.name


func set_talking(_on: bool) -> void:
	pass


func meet() -> void:
	var level := quest.level
	var p := level.player
	quest._film(true)
	level.look_at_spot = position + Vector2(-88, -64)
	Audio.music("")
	await quest._wait(1.6)
	Audio.play("swing", 0.1)
	create_tween().tween_property(self, "modulate:a", 1.0, 0.6)
	create_tween().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT).tween_property(self, "_up", 0.0, 3.0)
	for i in 10:
		var f := AzraelGuest.Feather.new()
		f.position = position + Vector2(randf_range(-150, 130), randf_range(-10, 40))
		f.high = randf_range(150.0, 330.0)
		f.late = 0.6 + i * 0.22
		get_parent().add_child(f)
	for i in 3:
		await quest._wait(0.9)
		Audio.play("swing", 0.1)
	await quest._wait(0.4)
	visual.play("spread_side")
	Burst.spawn(get_parent(), position, Color("ffe6ac"), 24, 120.0, true)
	await quest._wait(0.8)
	visual.play("idle_side")
	# you walk up to him: only a little step, so that both of you are in the picture
	var spot := position + Vector2(-168, 22)
	if p.position.distance_to(spot) > 60.0:
		level.fade.close_on(level.player_screen_position, func() -> void: pass)
		await quest._wait(0.7)
		p.position = spot
		p.reset_physics_interpolation()
		level.fade.open_on(level.player_screen_position)
	p.aim = (position - p.position).normalized()
	p._face(p.aim)
	Audio.music("music_orla")
	await quest._wait(1.0)
	for part: String in ["meet", "letter", "one", "lantern"]:
		await quest._say(self, words[part])
		if part == "one":
			Burst.spawn(get_parent(), p.position + Vector2(0, -20), Color("ffe6ac"), 26, 70.0, true)
			Audio.play("heal", 0.0)
			p.health = Player.MAX_HEALTH
			p.mana = Player.MAX_MANA
			p.stats_changed.emit()
		await quest._wait(1.1 if part != "one" else 2.0)
	Game.progress.azrael_garden = true
	level.save_state()
	_body()
	quest._film(false)
	if quest._fight:      # the bars of the fight were still there
		quest._fight._film(false)
	Audio.music(level.music)
	quest._spot(position + Vector2(0, 6), 62.0, func() -> String: return "" if quest._busy else words.prompt, func() -> void:
		level.talk(self, quest._next_line("azrael", words.stay)))


## Now you can walk again, so he is really there.
func _body() -> void:
	var c := CollisionShape2D.new()
	var s := CircleShape2D.new()
	s.radius = 22.0
	c.shape = s
	add_child(c)


func _process(_delta: float) -> void:
	visual.position.y = -roundf(_up)
	queue_redraw()


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -1), 46.0 * (1.0 - clampf(_up / 520.0, 0.0, 0.8)))


## The next time you come he is gone, and something of him is still here.
static func leave_feather(world: Node2D, bench: Vector2) -> void:
	var f := Feather.new()
	f.position = bench + Vector2(12, -20)
	f.z_index = 1
	world.add_child(f)


class Feather extends Node2D:
	func _draw() -> void:
		for r: Array in [[-7, -2, 4, 2, "443f6d"], [-3, -2, 5, 4, "65639c"], [2, -2, 4, 4, "8f97cc"], [6, 0, 3, 2, "86c6d4"]]:
			draw_rect(Rect2(r[0], r[1], r[2], r[3]), Color(r[4]))
