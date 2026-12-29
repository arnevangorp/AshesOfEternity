class_name AzraelGuest
extends StaticBody2D
## Azrael in the cave beside the still water. He does not fight here. He tells you who you are, says that he waits for you, and goes.
## His black cloak stays behind (World/BlackCloak, the thing the quest asks for). Words: data/azrael.json.

const NEAR := 230.0

var words: Dictionary = {}
var visual := ActorVisual.new()
var _level: Level
var _bars := FilmBars.new()
var _met := false
var _up := 0.0


func _ready() -> void:
	add_child(visual)
	visual.setup("res://assets/characters/enemies/azrael_fallen", "azrael_fallen")
	visual.play("idle_side")
	var c := CollisionShape2D.new()
	var s := CircleShape2D.new()
	s.radius = 26.0
	c.shape = s
	add_child(c)
	words = Game.read_json("res://data/azrael.json")
	_begin.call_deferred()


func _begin() -> void:
	_level = get_tree().current_scene as Level
	if _level == null:
		return
	_level.get_node("Hud").add_child(_bars)
	_level.get_node("Hud").move_child(_bars, 0)
	if _level.visiting or "azrael_left" in _level.found_things:
		_met = true
		if not _cloak().is_taken:
			_cloak().lie()
		queue_free()


func _cloak() -> CloakDrop:
	return get_parent().get_node("BlackCloak")


func speaker() -> String:
	return words.name


func set_talking(_on: bool) -> void:
	pass


func _physics_process(_delta: float) -> void:
	if _met or _level == null:
		return
	var p := _level.player
	if p.state == Player.State.MOVE and p.controls_enabled and p.position.distance_to(position) < NEAR:
		_met = true
		_meet()


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _scene(on: bool) -> void:
	_bars.roll(on)
	_level.player.controls_enabled = not on
	_level.player.velocity = Vector2.ZERO
	_level.hud.set_quiet(on)


func _meet() -> void:
	_scene(true)
	Audio.music("")
	var p := _level.player
	p.aim = (position - p.position).normalized()
	p._face(p.aim)
	_level.look_at_spot = position + Vector2(0, -70)
	await _wait(1.4)
	_bars.title(words.name, words.sub)
	Audio.music(words.music)
	await _wait(3.4)
	_level.talk(self, words.hello, _who)


func _who() -> void:
	await _wait(0.5)
	var step := WandererQuest.step()
	var first: String = words.first_home if step >= WandererQuest.Step.HEALED else words.first_cave if step >= WandererQuest.Step.MET else words.first_lost
	_level.talk(self, words.who + [first] + words.come, _leave)


func _leave() -> void:
	Game.progress.azrael = maxi(1, int(Game.progress.get("azrael", 0)))
	_level.found_things.azrael_left = true
	_level.save_state()
	_scene(true)
	await _wait(0.5)
	visual.play("spread_side")
	Audio.play("gather")
	await _wait(1.1)
	visual.play("fly_side")
	Audio.play("swing")
	_level.player.shake(3.0)
	Burst.spawn(get_parent(), position, Color("b8a48c"), 40, 190.0)
	var t := create_tween().set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_IN)
	t.tween_property(self, "_up", 470.0, 3.4)
	create_tween().tween_property(_level, "look_at_spot", position + Vector2(0, -150), 2.0)
	for i in 14:
		var f := Feather.new()
		f.position = position + Vector2(randf_range(-130, 130), 6)
		f.high = randf_range(150.0, 330.0)
		f.late = i * 0.16
		get_parent().add_child(f)
	for i in 4:
		await _wait(0.77)
		Audio.play("swing", 0.15)
		if i == 1:
			_cloak().fall()
	create_tween().tween_property(self, "modulate:a", 0.0, 0.5)
	create_tween().tween_property(_level, "look_at_spot", position + Vector2(0, -10), 1.2)
	await _wait(2.4)
	Audio.music(_level.music)
	_level.look_at_spot = Vector2.INF
	_scene(false)
	_level.goal.announce(words.left, true, 8.0)
	await _wait(0.4)
	queue_free()


func _process(_delta: float) -> void:
	visual.position.y = -roundf(_up)
	queue_redraw()


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -1), 46.0 * (1.0 - clampf(_up / 420.0, 0.0, 0.7)))


## One feather that takes its time.
class Feather extends Node2D:
	var high := 200.0
	var late := 0.0
	var _t := 0.0
	var _side := randf() * TAU

	func _process(delta: float) -> void:
		_t += delta
		if _t > late + 9.0:
			queue_free()
		queue_redraw()

	func _draw() -> void:
		var k := clampf((_t - late) / 5.0, 0.0, 1.0)
		if k <= 0.0:
			return
		var at := Vector2(sin(_t * 1.7 + _side) * 26.0 * (1.0 - k), -high * (1.0 - k)).round()
		var fade := clampf(late + 9.0 - _t, 0.0, 1.0)
		draw_set_transform(at, snappedf(cos(_t * 1.7 + _side) * 0.9 * (1.0 - k) + 0.4, PI / 8.0))
		for r: Array in [[-7, -2, 4, 2, "443f6d"], [-3, -2, 5, 4, "65639c"], [2, -2, 4, 4, "8f97cc"], [6, 0, 3, 2, "86c6d4"]]:
			draw_rect(Rect2(r[0], r[1], r[2], r[3]), Color(Color(r[4]), fade))
