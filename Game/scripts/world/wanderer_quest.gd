class_name WandererQuest
extends Node
## The secret quest of the old wanderer. Nothing tells you about it: it only begins when you wear his garb.
## Mother Cinder (after her fires are home) -> the key flies off your belt into the lava -> armor and helmet of the Ashbound -> jump ->
## the cave, Sylval, the golden water -> he goes home to the first village and gives you the Sword of Death.
## Words: data/wanderer.json. A level makes one of these in every place of PLACES.

enum Step { NONE, TOLD, KEY, MET, WATER, HEALED, DONE }

const PLACES := ["ashen_1", "ashen_secret", "level_1", "secret"]
const PERSON := preload("res://scenes/actors/npc.tscn")
const CAVE := "res://scenes/world/ashen_secret.tscn"
const VILLAGE := "res://scenes/world/ashen_1.tscn"
const FALL := Vector2(1778, 838)          # where the key falls, and where you come down
const BRIDGE := Rect2(1614, 930, 132, 100)
const WALL_X := 2040.0                    # the cave is left of this, the hall right of it
const CHEST := Vector2(2868, 512)         # the empty chest in the Lily Grave

static var words: Dictionary = {}
static var _heard := {}                   # who told you already that he is back
var level: Level
var _bars := FilmBars.new()
var _belt: BeltKey
var _busy := false
var _said := {}
var _him: Npc
var _room := ""


static func step() -> int:
	return int(Game.progress.get("wanderer", 0))


func begin(in_level: Level) -> void:
	level = in_level
	if words.is_empty():
		words = Game.read_json("res://data/wanderer.json")
	level.get_node("Hud").add_child(_bars)
	level.get_node("Hud").move_child(_bars, 0)
	match level.level_id:
		"ashen_1":
			_belt = BeltKey.new()
			level.player.add_child(_belt)
			StorySpot.put(level.world, level.world.get_node("LavaSpot").position, 44.0, _bridge_label, _bridge_act)
		"ashen_secret":
			_begin_cave()
		"level_1":
			if step() >= Step.HEALED:
				_him = _person("npc_oldwanderer", level.world.get_node("WandererHouseDoor").position + Vector2(56, 14))
		"secret":
			var c := Sprite2D.new()
			c.texture = load("res://assets/environment/village/chest.png")
			c.hframes = 2
			c.frame = 1
			c.scale = Vector2(2, 2)
			c.position = CHEST
			c.offset.y = -c.texture.get_height() / 2.0
			level.world.add_child(c)
			StorySpot.put(level.world, CHEST, 46.0, func() -> String: return words.chest_label, func() -> void: level.show_dialogue("", words.chest_text))


func _person(id: String, at: Vector2) -> Npc:
	var n: Npc = PERSON.instantiate()
	n.npc_id = id
	n.name = "OldWanderer"
	n.position = at
	level.world.add_child(n)
	return n


func _go(to: int) -> void:
	Game.progress.wanderer = maxi(step(), to)
	Game.dress_up()
	level.save_state()


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _scene(on: bool) -> void:
	_busy = on
	_bars.roll(on)
	level.player.controls_enabled = not on
	level.player.velocity = Vector2.ZERO
	level.hud.set_quiet(on)


func _next(key: String) -> String:
	var list: Array = words[key]
	_said[key] = int(_said.get(key, -1)) + 1
	return list[_said[key] % list.size()]


func _process(_delta: float) -> void:
	match level.level_id:
		"ashen_1":
			var on := _is_glowing()
			if on and not _belt.on and not _said.has("glow"):
				_said.glow = 1
				Audio.play("ready", 0.0)
				level.hud.message(words.glow, 4.0)
			_belt.on = on
			if on and not _busy and step() == Step.TOLD and BRIDGE.has_point(level.player.position) and level.player.state == Player.State.MOVE and level.player.controls_enabled:
				_key_leaves()
		"ashen_secret":
			_cave_rooms()


# --- the burnt village ------------------------------------------------------------

## Mother Cinder has her fires back, and you wear his clothes.
func _is_glowing() -> bool:
	return step() < Step.KEY and level.player.outfit == "wanderer" and level.quest != null and level.quest.step == Quest.Step.DONE


func wants(who: Npc) -> bool:
	if _busy:
		return true
	match level.level_id:
		"ashen_1":
			return who.npc_id == "npc_cinder" and (_is_glowing() or step() in [Step.KEY, Step.MET, Step.WATER] or (step() >= Step.HEALED and not _heard.has("Cinder")))
		"ashen_secret":
			return who == _him
		"level_1":
			return who == _him or (step() >= Step.HEALED and words.gossip.has(String(who.name)) and not _heard.has(String(who.name)))
	return false


func talk(who: Npc) -> void:
	if _busy:
		return
	if who.npc_id == "npc_cinder":
		if step() == Step.NONE:
			level.talk(who, words.cinder, func() -> void: _go(Step.TOLD))
		elif step() == Step.TOLD:
			level.talk(who, words.cinder_hint)
		elif step() >= Step.HEALED:
			_heard.Cinder = true
			level.talk(who, words.cinder_healed)
		else:
			level.talk(who, words.cinder_after)
	elif who == _him and level.level_id == "ashen_secret":
		_talk_cave()
	elif who == _him:
		_talk_home()
	else:
		_heard[String(who.name)] = true
		level.talk(who, [words.gossip[String(who.name)]])


## It gets out of the holder on your belt, looks around and is gone.
func _key_leaves() -> void:
	_scene(true)
	var p := level.player
	p.aim = Vector2.UP
	p._face(Vector2.UP)
	await _wait(0.5)
	_belt.on = false
	Game.progress.wanderer = Step.KEY
	Game.dress_up()
	p.set_outfit(p.outfit)
	var key := FlyingKey.new()
	key.position = p.position + Vector2(6, -26)
	key.z_index = 10
	level.world.add_child(key)
	Audio.play("shrine")
	var up := create_tween()
	up.tween_property(key, "position", p.position + Vector2(6, -92), 1.1).set_trans(Tween.TRANS_SINE)
	await up.finished
	await _wait(0.5)
	level.look_at_spot = FALL
	Audio.play("souls")
	var from := key.position
	var fly := create_tween()
	fly.tween_method(func(k: float) -> void: key.position = from.lerp(FALL, k) + Vector2(0, -46.0 * sin(k * PI)), 0.0, 1.0, 0.85).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN)
	await fly.finished
	key.queue_free()
	_splash(FALL, 1.0)
	await _wait(1.3)
	level.look_at_spot = Vector2.INF
	_scene(false)
	level.save_state()
	level.goal.announce(words.gone, false, 9.0)


func _splash(at: Vector2, big: float) -> void:
	Audio.play("fire_hit")
	Burst.spawn(level.world, at, Color("ffd96a"), int(26 * big), 120.0 * big, true)
	Burst.spawn(level.world, at, Color("f07a34"), int(20 * big), 90.0 * big)


func _bridge_label() -> String:
	if _busy or step() < Step.KEY:
		return ""
	return "Jump into the lava" if level.player.is_lava_proof() else "Look down"


func _bridge_act() -> void:
	if not level.player.is_lava_proof():
		level.show_dialogue("", words.look_half if level.player.outfit == "ashbound" else words.look_down)
		return
	_scene(true)
	var p := level.player
	p.aim = Vector2.UP
	p._face(Vector2.UP)
	await _wait(0.6)
	Audio.play("swing")
	p.collision_mask = 0
	var from := p.position
	var hop := create_tween()
	hop.tween_method(func(k: float) -> void: p.position = from.lerp(FALL, k) + Vector2(0, -70.0 * sin(k * PI)), 0.0, 1.0, 0.75)
	await hop.finished
	_splash(FALL, 1.8)
	p.shake(4.0)
	var sink := create_tween()
	sink.tween_property(p, "sunk", 60.0, 0.5)
	await sink.finished
	await _wait(0.35)
	level.travel(CAVE, "Landing")


# --- the cave ------------------------------------------------------------------------

func _begin_cave() -> void:
	var w := level.world
	var gate: Node2D = w.get_node("KeyGate")
	if step() >= Step.WATER or level.found_things.has("key_gate") or level.visiting:
		gate.open(true)
	w.get_node("GoldenBowl").frame = 1 if step() >= Step.WATER else 0
	StorySpot.put(w, w.get_node("GoldenBowl").position + Vector2(0, 10), 50.0, _bowl_label, _bowl_act)
	if step() < Step.HEALED:
		_him = _person("npc_oldwanderer_sit", w.get_node("WandererSpot").position)
	if step() < Step.MET:
		level.goal.announce(words.arrive, false, 7.0)


func gate_opened() -> void:
	level.found_things.key_gate = true
	level.save_state()
	level.goal.announce(words.gate_open, true, 5.0)


## Cave and hall are two rooms in one picture: the camera stays in the one where you are, and the gate leads from one to the other.
func _cave_rooms() -> void:
	var p := level.player
	var now := "cave" if p.position.x < WALL_X else "hall"
	if now != _room:
		_room = now
		p.camera.limit_left = 0 if now == "cave" else int(WALL_X)
		p.camera.limit_right = int(WALL_X) if now == "cave" else level.level_size.x
		p.camera.reset_smoothing()
	if level._moving or _busy or p.state != Player.State.MOVE or not p.controls_enabled:
		return
	var gate: Node2D = level.world.get_node("KeyGate")
	var d := p.position - gate.position - Vector2(-8, 0)
	if gate.is_open and absf(d.x) < 34.0 and d.y > -24.0 and d.y < 14.0 and Input.is_action_pressed("move_up"):
		level.go_through(level.world.get_node("BossStart").position, Vector2.UP)
	elif now == "hall" and p.position.y > level.world.get_node("HallEnd").position.y and Input.is_action_pressed("move_down"):
		level.go_through(level.world.get_node("GateFront").position, Vector2.DOWN)


func climb_out() -> void:
	if not level.player.is_lava_proof():
		Audio.play("deny")
		level.hud.message(words.no_suit, 3.0)
		return
	Audio.play("fire_hit")
	level.travel(VILLAGE, "LavaSpot")


func _talk_cave() -> void:
	if step() >= Step.HEALED:
		level.talk(_him, words.bye)
	elif step() == Step.WATER:
		level.talk(_him, words.heal, _heal)
	elif level.fight.is_won():
		_go(Step.MET)
		level.talk(_him, words.won)
	elif step() < Step.MET:
		level.talk(_him, words.meet, func() -> void: _go(Step.MET))
	else:
		level.talk(_him, [_next("waiting")])


func _bowl_label() -> String:
	if not level.fight.is_won():
		return ""
	return words.bowl if step() < Step.WATER else words.bowl_empty


func _bowl_act() -> void:
	if step() >= Step.WATER:
		level.show_dialogue("", words.bowl_text)
		return
	var bowl: Sprite2D = level.world.get_node("GoldenBowl")
	bowl.frame = 1
	Audio.play("pickup")
	Burst.spawn(level.world, bowl.position + Vector2(0, -50), Color("ffd96a"), 26, 80.0, true)
	_go(Step.WATER)
	level.goal.announce(words.water, true, 8.0)


## A splash, a light, and he stands up.
func _heal() -> void:
	_scene(true)
	level.look_at_spot = _him.position + Vector2(0, -20)
	await _wait(0.4)
	Audio.play("heal", 0.0)
	for i in 5:
		Burst.spawn(level.world, _him.position + Vector2(0, -14 - i * 6), Color("ffe08a"), 14, 60.0 + i * 12.0, true)
		await _wait(0.16)
	var at := _him.position
	_him.queue_free()
	_him.name = "Gone"
	_him = _person("npc_oldwanderer", at)
	Audio.play("fanfare", 0.0)
	_go(Step.HEALED)
	Game.complete_level(level.level_id)
	await _wait(1.0)
	level.look_at_spot = Vector2.INF
	_scene(false)
	level.talk(_him, words.healed, func() -> void: level.goal.announce(words.done, true, 9.0))


# --- the first village --------------------------------------------------------------------

func _talk_home() -> void:
	if step() >= Step.DONE:
		if int(Game.progress.get("azrael", 0)) == 1:      # now you know more than he does
			level.talk(_him, words.truth, func() -> void:
				Game.progress.azrael = 2
				level.save_state())
			return
		level.talk(_him, [_next("lore_after" if int(Game.progress.get("azrael", 0)) >= 2 else "lore")])
		return
	level.talk(_him, words.home, func() -> void:
		level.found_weapon("sword_of_death")
		Burst.spawn(level.world, level.player.position + Vector2(0, -36), Color("cbb8f0"), 30, 90.0, true)
		_go(Step.DONE))


## The light around the key on his belt.
class BeltKey extends Node2D:
	const GLOW := preload("res://assets/effects/fx_glow.png")
	var on := false
	var _k := 0.0
	var _t := 0.0

	func _process(delta: float) -> void:
		_t += delta
		_k = move_toward(_k, float(on), delta * 1.6)
		queue_redraw()

	func _draw() -> void:
		if _k <= 0.0:
			return
		var facing: String = get_parent().facing
		var at: Vector2 = {"down": Vector2(-3, -24), "right": Vector2(1, -24), "left": Vector2(-1, -24), "up": Vector2(0, -24)}[facing]
		var s := (0.62 + 0.08 * sin(_t * 3.4)) * _k
		draw_texture_rect(GLOW, Rect2(at - GLOW.get_size() * s / 2.0, GLOW.get_size() * s), false, Color(1.0, 0.82, 0.4, 0.55 * _k))
		for i in 4:
			var k := fmod(_t * 0.6 + i * 0.25, 1.0)
			draw_rect(Rect2((at + Vector2(sin(i * 2.4 + _t * 1.6) * 7.0, 6.0 - k * 26.0)).round(), Vector2(2, 2) if i % 2 else Vector2.ONE), Color(1.0, 0.9, 0.55, (1.0 - k) * _k))


## The key itself, on its way.
class FlyingKey extends Node2D:
	const GLOW := preload("res://assets/effects/fx_glow.png")
	var _t := 0.0

	func _process(delta: float) -> void:
		_t += delta
		queue_redraw()

	func _draw() -> void:
		var s := 0.9 + 0.1 * sin(_t * 5.0)
		draw_texture_rect(GLOW, Rect2(-GLOW.get_size() * s / 2.0, GLOW.get_size() * s), false, Color(1.0, 0.82, 0.4, 0.7))
		draw_set_transform(Vector2.ZERO, snappedf(sin(_t * 2.6) * 0.8 + maxf(0.0, _t - 1.5) * 5.0, PI / 8.0))
		for r: Array in [[-3, -12, 6, 2, 0], [-3, -6, 6, 2, 1], [-4, -11, 2, 6, 0], [2, -11, 2, 6, 1], [-1, -4, 2, 16, 0], [1, 6, 4, 2, 1], [1, 10, 4, 2, 0]]:
			draw_rect(Rect2(r[0], r[1], r[2], r[3]), Color("ffd968") if r[4] == 0 else Color("e0a43c"))
