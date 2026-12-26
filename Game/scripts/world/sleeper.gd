extends AnimatedSprite2D
## The chief of the camp, asleep beside the fire of the hall. Walk softly: who runs or swings a weapon in here wakes him up.

const FOLDER := "res://assets/characters/enemies/ogre_brute"
var _awake := false
var _doubt := 0.0
var _t := 0.0


func _ready() -> void:
	sprite_frames = load(FOLDER + "/ogre_brute_frames.tres")
	var meta: Dictionary = Game.read_json(FOLDER + "/ogre_brute.json")
	centered = false
	offset = -Vector2(meta.foot[0], meta.foot[1])
	scale = Vector2(meta.pixel, meta.pixel)
	animation = "down_right"
	frame = int(meta.fall)


func _process(delta: float) -> void:
	_t += delta
	var first := 9
	var all := sprite_frames.get_frame_count(animation)
	first = mini(first, all - 2)
	frame = first + int(_t * 1.6) % (all - first)
	queue_redraw()
	var level := get_tree().current_scene as Level
	if _awake or level == null or level.inside == null:
		return
	var p := level.player
	if (p.state == Player.State.MOVE and p._sprinting) or p.state in [Player.State.ATTACK, Player.State.CAST]:
		_doubt += delta * (1.0 if p.state == Player.State.MOVE else 2.5)
	else:
		_doubt = maxf(0.0, _doubt - delta * 0.3)
	if _doubt > 0.7:
		_awake = true
		_wake(level)


## He roars, you are outside before you know it, and everybody in the yard knows.
func _wake(level: Level) -> void:
	Audio.play("roar")
	level.player.shake(6.0)
	level.player.controls_enabled = false
	level.hud.message("WHO RUNS IN MY HALL?!", 3.0)
	await get_tree().create_timer(0.9).timeout
	level.leave_house()
	await get_tree().create_timer(1.3).timeout
	if level.stealth:
		for e: Node in get_tree().get_nodes_in_group("enemies"):
			if e is Ogre and e.state != Enemy.State.DOWN and e.global_position.distance_to(level.player.global_position) < 330.0:
				e.wonder(level.player.global_position, 1.0)


## Breath and z's in big pixels.
func _draw() -> void:
	if _awake:
		return
	for i in 3:
		var k := fmod(_t * 0.45 + i / 3.0, 1.0)
		var at := (Vector2(12 + i * 1.0 + k * 8.0, -26 - k * 22.0)).round()
		var c := Color(0.85, 0.82, 1.0, sin(k * PI) * 0.9)
		var n := 3 + int(k * 2.0)
		draw_rect(Rect2(at, Vector2(n, 1)), c)
		draw_rect(Rect2(at + Vector2(0, n), Vector2(n, 1)), c)
		for j in n - 1:
			draw_rect(Rect2(at + Vector2(n - 1 - j, 1 + j), Vector2.ONE), c)
