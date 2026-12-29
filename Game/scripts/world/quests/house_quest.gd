class_name HouseQuest
extends Node
## The House of the Old Death, the second long quest. Starts when you have read the last letter: there is a key in it, and an address.
## The waterfall in the Field of the Great Sword opens for the key -> the Garden That Stayed -> his broken house. Behind the door the house is whole again: a hallway and four rooms, every room a memory
## (The Morning: find three things; The First Night: bring four people to the door; The Long Years: keep the candles burning; The Last Evening: somebody comes) -> the garden at night (ShadowFight) -> morning, his lantern.
## Nobody says who the visitor was. He has your face: they all have the face of the old Death. Words: data/house.json. Saved as progress.house.

enum Step { NONE, OPEN, INSIDE, MORNING_DONE, NIGHT_DONE, YEARS_DONE, EVENING_DONE, MORNING, DONE }

const PLACES := ["level_6", "garden", "old_house"]
const PERSON := preload("res://scenes/actors/npc.tscn")
const A := "res://assets/environment/quests/"
const GLOW := preload("res://assets/effects/fx_glow.png")
const FALL := Vector2(384, 380)          # the upper edge of the waterfall in the field, its middle
const BANK := Vector2(384, 734)
const HOLD_OUT := 52.0
const CANDLES := 10

static var words: Dictionary = {}
static var _from := ""
var level: Level
var _bars := FilmBars.new()
var _busy := false
var _said := {}
var _fight: ShadowFight
# the house
var _doors: Array[Node2D] = []
var _dark: Array[ColorRect] = []
var _in := -1
var _running := -1          # the room whose task is going on
var _got: Array[String] = []
var _gardener: Npc
var _guests: Array[Guest] = []
var _home := 0
var _light: Sprite2D
var _next := 0.0
var _left := 0.0
var _flames: Array[Flame] = []
var _shown := -1


static func words_() -> Dictionary:
	if words.is_empty():
		words = Game.read_json("res://data/house.json")
	return words


static func is_on() -> bool:
	return LettersQuest.step() >= LettersQuest.Step.READ and not Game.is_beta()


static func step() -> int:
	return int(Game.progress.get("house", 0))


static func reach(in_level: Level, to: int) -> void:
	Game.progress.house = maxi(step(), to)
	in_level.save_state()


static func note() -> String:
	if not is_on() or step() >= Step.DONE:
		return ""
	return words_().note[[0, 1, 2, 2, 2, 2, 3, 3][step()]]


func begin(in_level: Level) -> void:
	level = in_level
	words_()
	level.get_node("Hud").add_child(_bars)
	level.get_node("Hud").move_child(_bars, 0)
	var back := _from
	_from = ""
	match level.level_id:
		"level_6":
			_field(back)
		"garden":
			_garden(back)
		"old_house":
			_house()


# --- small things ----------------------------------------------------------------------------------------

func voice(called: String, at: Vector2) -> LandingQuest.Voice:
	var v := LandingQuest.Voice.new()
	v.called = called
	v.position = at
	level.world.add_child(v)
	return v


func _person(id: String, node: String, at: Vector2) -> Npc:
	var n: Npc = PERSON.instantiate()
	n.npc_id = id
	n.name = node
	n.position = at
	level.world.add_child(n)
	return n


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _film(on: bool) -> void:
	_busy = on
	_bars.roll(on)
	level.player.controls_enabled = not on
	level.player.velocity = Vector2.ZERO
	level.hud.set_quiet(on)
	if not on:
		level.look_at_spot = Vector2.INF


func _say(who: Node2D, lines: Array) -> void:
	var read := [false]
	level.talk(who, lines, func() -> void: read[0] = true)
	while not read[0]:
		await get_tree().process_frame


func _next_line(key: String, lines: Array) -> Array:
	_said[key] = int(_said.get(key, -1)) + 1
	return [lines[_said[key] % lines.size()]]


func _spot(at: Vector2, reach_: float, label: Callable, act: Callable) -> StorySpot:
	return StorySpot.put(level.world, at, reach_, label, act)


func _sprite(file: String, at: Vector2, big := 2.0, z := 0) -> Sprite2D:
	var s := Sprite2D.new()
	s.texture = load(A + file + ".png")
	s.scale = Vector2(big, big)
	s.position = at
	s.offset.y = -s.texture.get_height() / 2.0
	s.z_index = z
	level.world.add_child(s)
	return s


func wants(who: Npc) -> bool:
	return _busy or who.npc_id in ["npc_gardener", "npc_wanderer_garden", "npc_orla_garden"]


func talk(who: Npc) -> void:
	if _busy:
		return
	match who.npc_id:
		"npc_gardener":
			_morning_talk()
		"npc_wanderer_garden":
			level.talk(who, _next_line("wanderer", words.after.wanderer))
		"npc_orla_garden":
			level.talk(who, _next_line("orla", words.after.orla))


# --- the water ----------------------------------------------------------------------------------------------

func _field(back: String) -> void:
	_spot(BANK, 96.0, func() -> String: return "" if _busy else words.water.go if step() >= Step.OPEN else words.water.shut, _open_water)
	if step() >= Step.OPEN:
		_part(true)
	if back == "garden":
		level.player.position = BANK + Vector2(0, 26)
		level.player.reset_physics_interpolation()
		level.player.camera.reset_smoothing()


func _part(at_once: bool) -> Sprite2D:
	var door := Sprite2D.new()
	door.texture = load(A + "water_door.png")
	door.hframes = 4
	door.scale = Vector2(2, 2)
	door.position = FALL + Vector2(0, 52)
	door.z_index = -9
	door.frame = 3 if at_once else 0
	level.world.add_child(door)
	for i in 5:
		var s := _sprite("step_stone", Vector2(FALL.x + (-14.0 if i % 2 else 14.0), 520.0 + i * 38.0), 2.0, -8)
		if not at_once:
			s.modulate.a = 0.0
			s.position.y += 14.0
			var go := create_tween()
			go.tween_interval(2.2 + i * 0.28)
			go.tween_property(s, "modulate:a", 1.0, 0.3)
			go.parallel().tween_property(s, "position:y", s.position.y - 14.0, 0.3)
			go.tween_callback(func() -> void: Audio.play("dig", 0.1))
	return door


func _open_water() -> void:
	var p := level.player
	if step() < Step.OPEN:
		_film(true)
		p.aim = Vector2.UP
		p._face(Vector2.UP)
		Audio.play("unlock")
		Burst.spawn(level.world, p.position + Vector2(0, -46), Color("ffe6ac"), 24, 80.0, true)
		await _wait(0.9)
		level.look_at_spot = FALL + Vector2(0, 90)
		await _wait(1.3)
		var door := _part(false)
		Audio.play("shrine", 0.0)
		for f in 4:
			door.frame = f
			p.shake(1.5)
			await _wait(0.34)
		level.hud.message(words.water.open, 3.5)
		await _wait(2.4)
		reach(level, Step.OPEN)
		_film(false)
		return
	# over the stones
	_film(true)
	var walk := create_tween()
	p.aim = Vector2.UP
	p._face(Vector2.UP)
	p._play("walk")
	walk.tween_property(p, "position", Vector2(FALL.x, 520.0), 1.5)
	await _wait(0.9)
	level.travel("res://scenes/world/garden.tscn", "CaveSpot")


# --- the garden ------------------------------------------------------------------------------------------------

func _garden(back: String) -> void:
	var w := level.world
	_spot(w.get_node("CaveSpot").position + Vector2(0, -18), 54.0, func() -> String: return "" if _busy or (_fight and _fight.fighting) else words.water.back, func() -> void:
		_from = "garden"
		level.travel("res://scenes/world/level_6.tscn"))
	if step() == Step.EVENING_DONE:      # it is night, whatever you try
		_fight = ShadowFight.new()
		add_child(_fight)
		_fight.begin(level, self)
		return
	if back == "house":
		level.player.position = w.get_node("DoorSpot").position + Vector2(0, 14)
		level.player.reset_physics_interpolation()
		level.player.camera.reset_smoothing()
	elif step() == Step.OPEN:
		level.goal.announce(words.garden, true, 6.0)
	_spot(w.get_node("DoorSpot").position, 52.0, func() -> String: return "" if _busy else words.door if step() < Step.INSIDE else words.door_again, func() -> void:
		Audio.play("unlock")
		reach(level, Step.INSIDE)
		level.travel("res://scenes/world/old_house.tscn", "Mat"))
	if step() >= Step.MORNING:
		morning()
	_spot(w.get_node("BenchSpot").position, 48.0, func() -> String: return words.after.bench if step() >= Step.DONE and not _busy else "", _rest)
	if step() >= Step.DONE:
		_person("npc_wanderer_garden", "Wanderer", w.get_node("WandererSpot").position + Vector2(-26, 8))
		if LandingQuest.step() >= LandingQuest.Step.HOME:
			_person("npc_orla_garden", "Orla", w.get_node("OrlaSpot").position)


## The sun is up. Azrael comes to the bench he never knew about, then the lantern is yours.
func morning() -> void:
	if step() < Step.DONE and not Game.progress.get("azrael_garden", false):
		var he := AzraelMorning.new()
		he.quest = self
		he.position = level.world.get_node("BenchSpot").position + Vector2(186, 36)
		level.world.add_child(he)
		await he.meet()
	elif Game.progress.get("azrael_garden", false):
		AzraelMorning.leave_feather(level.world, level.world.get_node("BenchSpot").position)
	lantern()


## His lantern stands on the bench.
func lantern() -> void:
	if "last_lantern" in Game.progress.weapons:
		reach(level, Step.DONE)
		return
	var at: Vector2 = level.world.get_node("BenchSpot").position
	var lamp := _sprite("thing_lantern", at + Vector2(0, -20), 1.0, 1)
	var glow := Sprite2D.new()
	glow.texture = GLOW
	glow.position = lamp.position + Vector2(0, -12)
	glow.scale = Vector2(1.2, 1.2)
	glow.modulate = Color(1, 0.85, 0.5, 0.5)
	glow.z_index = 1
	level.world.add_child(glow)
	var spot: Array[StorySpot] = [null]
	spot[0] = _spot(at + Vector2(0, 2), 56.0, func() -> String: return words.after.lantern, func() -> void:
		spot[0].queue_free()
		lamp.queue_free()
		glow.queue_free()
		level.found_weapon("last_lantern")
		Burst.spawn(level.world, at + Vector2(0, -30), Color("ffe6ac"), 40, 130.0, true)
		reach(level, Step.DONE)
		level.goal.announce(words.after.go, true, 10.0))


func _rest() -> void:
	_film(true)
	level.fade.close_on(level.player_screen_position, func() -> void:
		var p := level.player
		p.health = Player.MAX_HEALTH
		p.mana = Player.MAX_MANA
		p.potions_health = maxi(p.potions_health, 3)
		p.potions_mana = maxi(p.potions_mana, 3)
		p.stats_changed.emit()
		level.save_state()
		await _wait(0.9)
		Audio.play("heal", 0.0)
		level.fade.open_on(level.player_screen_position)
		var first: bool = Game.progress.get("azrael_garden", false) and not Game.progress.get("cups_seen", false)
		if first:
			Game.progress.cups_seen = true
			level.save_state()
		level.hud.message(words.azrael.gone if first else words.after.rest, 5.0)
		_film(false))


# --- the house ----------------------------------------------------------------------------------------------------

func _rooms_done() -> int:
	return clampi(step() - Step.INSIDE, 0, 4)


func _floor(i: int) -> Rect2:
	var mid: Vector2 = level.world.get_node("Room%d" % (i + 1)).position
	return Rect2(mid.x - 208.0, 112.0, 416.0, 220.0)


func _exit_of(i: int) -> Vector2:
	return Vector2(level.world.get_node("Room%d" % (i + 1)).position.x, 326.0)


func _house() -> void:
	var w := level.world
	_spot(w.get_node("Mat").position + Vector2(0, 4), 30.0, func() -> String: return "" if _busy or _running > 0 else words.out, func() -> void:
		_from = "house"
		level.travel("res://scenes/world/garden.tscn"))
	for i in 4:
		var door := _sprite("room_door", w.get_node("Door%d" % (i + 1)).position)
		door.z_index = 0
		var body := StaticBody2D.new()
		body.collision_layer = 1
		body.collision_mask = 0
		body.position = door.position
		var shape := CollisionShape2D.new()
		shape.shape = RectangleShape2D.new()
		shape.shape.size = Vector2(56, 20)
		shape.position.y = -10.0
		body.add_child(shape)
		w.add_child(body)
		door.set_meta("body", body)
		_doors.append(door)
		var dark := ColorRect.new()
		dark.color = Color("0d0a18")
		var f := _floor(i)
		dark.position = Vector2(f.position.x - 14.0, 0)
		dark.size = Vector2(f.size.x + 28.0, 344.0)
		dark.z_index = 25
		dark.mouse_filter = Control.MOUSE_FILTER_IGNORE
		level.add_child(dark)
		_dark.append(dark)
		_spot(door.position + Vector2(0, 10), 40.0, func() -> String: return words.locked if door.has_meta("body") else "", func() -> void: Audio.play("deny"))
	for i in 4:
		if i <= _rooms_done():
			_open(i, true)
	if step() >= Step.DONE or (step() >= Step.MORNING and Game.progress.get("azrael_garden", false)):
		_old_clothes()
	for n: Node in w.get_children():      # the many candles of the third room burn low, the ten that matter stand on their own
		if String(n.name).begins_with("Candle"):
			(n as Sprite2D).modulate = Color(0.50, 0.44, 0.66)
	_light = Sprite2D.new()
	_light.texture = GLOW
	_light.scale = Vector2(3.4, 2.6)
	_light.modulate = Color(1.0, 0.82, 0.5, 0.0)
	_light.z_index = 3
	w.add_child(_light)
	if _rooms_done() == 0:
		level.goal.announce(words.inside, true, 7.0)
		_gardener = _person("npc_gardener", "Gardener", w.get_node("Room1").position + Vector2(-92, -26))
		_lay_things()
	else:
		_gardener = _person("npc_gardener", "Gardener", w.get_node("Room1").position + Vector2(-92, -26))


## What he wore on his last evening. It lies where he sat, folded, when you come back after Azrael.
func _old_clothes() -> void:
	if "olddeath" in Game.progress.outfits:
		return
	var at := _floor(3).position + Vector2(118, 122)
	var glow := Sprite2D.new()
	glow.texture = GLOW
	glow.position = at + Vector2(16, -14)
	glow.scale = Vector2(1.6, 1.2)
	glow.modulate = Color(0.72, 0.6, 1.0, 0.5)
	level.world.add_child(glow)
	var pile := _sprite("old_clothes", at + Vector2(13, 9))
	pile.offset.y -= 13.0      # on the stool; whoever stands in front of it stays in front
	var boots := _sprite("old_boots", at + Vector2(-8, 8))
	var spot: Array[StorySpot] = [null]
	spot[0] = _spot(at + Vector2(0, 4), 52.0, func() -> String: return words.after.clothes, func() -> void:
		spot[0].queue_free()
		pile.queue_free()
		boots.queue_free()
		glow.queue_free()
		Burst.spawn(level.world, at + Vector2(0, -20), Color("a596dc"), 34, 110.0, true)
		level.found_outfit("olddeath")
		level.goal.announce(words.after.clothes_go, true, 8.0))


func _open(i: int, at_once := false) -> void:
	var door := _doors[i]
	if not door.has_meta("body"):
		return
	(door.get_meta("body") as Node).queue_free()
	door.remove_meta("body")
	door.offset.x = 15.0      # it turns around its hinge
	door.position.x -= 30.0
	door.z_index = -5
	if at_once:
		door.scale.x = 0.36
	else:
		Audio.play("unlock")
		create_tween().tween_property(door, "scale:x", 0.36, 0.5)


## A room is done: the next door opens, somewhere in the hallway.
func _room_done(i: int) -> void:
	_running = -1
	reach(level, Step.MORNING_DONE + i)
	if i < 3:
		_open(i + 1)
		level.goal.announce(words.next, true, 6.0)


func _which_room(at: Vector2) -> int:
	if at.y > 346.0:
		return -1
	for i in 4:
		if _floor(i).grow_individual(4, 120, 4, 30).has_point(at):
			return i
	return _in


func _process(delta: float) -> void:
	if level == null or level.level_id != "old_house" or _doors.is_empty():
		return
	var p := level.player
	_in = _which_room(p.position)
	for i in 4:
		var see := i == _in or i == _running
		_dark[i].modulate.a = move_toward(_dark[i].modulate.a, 0.0 if see else 0.93, delta * 1.8)
	_light.position = p.position + Vector2(0, -20)
	var lamp := 0.0
	if _running == 1:
		lamp = 0.55 + 0.05 * sin(_next * 9.0)
	_light.modulate.a = move_toward(_light.modulate.a, lamp, delta)
	if _busy or p.state == Player.State.DOWN:
		return
	if _in > 0 and _in == _rooms_done() and _running == -1 and p.position.y < 310.0:
		_begin_room(_in)
	elif _running == 1:
		_first_night(delta)
	elif _running == 2:
		_long_years(delta)


func _begin_room(i: int) -> void:
	_running = i
	match i:
		1:
			_start_night()
		2:
			_start_years()
		3:
			_running = -1      # nobody has to fight here
			_start_evening()


## Somebody who only speaks: the voice of the old Death, in his own house.
func _old(at: Vector2) -> LandingQuest.Voice:
	return voice(words.people.old, at)


# --- room 1: the morning ---------------------------------------------------------------------------------------------

func _lay_things() -> void:
	var f := _floor(0)
	var hall: Vector2 = level.world.get_node("Door1").position
	for q: Array in [["tin", f.position + Vector2(56, 44)], ["can", f.position + Vector2(372, 196)], ["cup", hall + Vector2(232, 26)]]:
		var id: String = q[0]
		var s := _sprite("thing_" + id, q[1], 2.0, 1)
		var spot: Array[StorySpot] = [null]
		spot[0] = _spot(q[1] + Vector2(0, 6), 44.0, func() -> String: return words.morning.things[id] if _running == 0 and not _busy else "", func() -> void:
			_got.append(id)
			Audio.play("pickup")
			Burst.spawn(level.world, s.position + Vector2(0, -10), Color("ffe6ac"), 12, 60.0, true)
			level.hud.message(words.morning.got[id], 3.0)
			s.queue_free()
			spot[0].queue_free())


func _morning_talk() -> void:
	var m: Dictionary = words.morning
	if _rooms_done() > 0:
		level.talk(_gardener, [m.hello[1]] if randf() < 0.5 else [m.thanks[2]])
	elif _running != 0:
		_film(true)
		await _say(_gardener, m.hello)
		_film(false)
		_running = 0
		level.goal.announce(m.wait[0], false, 8.0)
	elif _got.size() < 3:
		level.talk(_gardener, m.wait)
	else:
		_film(true)
		await _say(_gardener, m.thanks)
		_film(false)
		_room_done(0)


# --- room 2: the first night --------------------------------------------------------------------------------------------

func _start_night() -> void:
	var f := _floor(1)
	_home = 0
	_guests.clear()
	_film(true)
	Audio.music("music_hollow")
	level.look_at_spot = f.get_center() + Vector2(0, -20)
	await _wait(0.8)
	await _say(_old(f.get_center()), words.night.start)
	for i in 4:
		var g := Guest.new()
		g.npc_id = "npc_night_" + "abcd"[i]
		g.quest = self
		g.at_bed = Vector2(f.position.x + [52.0, 144.0, 272.0, 364.0][i], 246.0)
		g.words_ = words.night.wake[i]
		g.bye = words.night.bye[i]
		g.place(level.world)
		_guests.append(g)
	_film(false)
	_next = 2.5
	level.goal.announce(words.night.task, false, 8.0)


func _first_night(delta: float) -> void:
	_next -= delta
	var f := _floor(1)
	var alive := get_tree().get_nodes_in_group("projectiles").filter(func(n: Node) -> bool: return n is DeadFx.Walker).size()
	if _next <= 0.0 and alive < 3 + _home / 2:
		_next = 2.6 - _home * 0.3
		var at := Vector2(randf_range(f.position.x + 24, f.end.x - 24), randf_range(f.position.y + 30, f.end.y - 34))
		if at.distance_to(level.player.position) > 110.0:
			DeadFx.Walker.rise(level.world, at, 74.0 + _home * 5.0)
	if _home >= 4:
		_clear()
		_running = -1
		_night_over()


func _night_over() -> void:
	_film(true)
	await _wait(0.8)
	await _say(_old(level.player.position), words.night.done)
	_film(false)
	Audio.music(level.music)
	_room_done(1)


func guest_home() -> void:
	_home += 1
	Audio.play("heal", 0.0)


func _clear() -> void:
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()


## Somebody who wakes up in one of the four beds. He holds your hand, as long as you stay close.
class Guest extends RefCounted:
	const FAR := 92.0
	var npc_id := ""
	var quest: HouseQuest
	var at_bed := Vector2.ZERO
	var words_: Array = []
	var bye := ""
	var who: Npc
	var walking := false
	var gone := false
	var _told := false

	func place(world: Node2D) -> void:
		who = PERSON.instantiate()
		who.npc_id = npc_id
		who.position = at_bed
		world.add_child(who)
		who.remove_from_group("interactable")
		who.collision_layer = 0
		var mover := Mover.new()
		mover.guest = self
		who.add_child(mover)
		StorySpot.put(who, Vector2.ZERO, 44.0, func() -> String: return HouseQuest.words_().night.prompt if not walking and not gone and not quest._busy else "", func() -> void:
			walking = true
			_told = false
			Audio.play("pickup")
			quest.level.hud.message(words_[0], 3.0))

	func move(delta: float) -> void:
		if gone or not walking:
			return
		var p := quest.level.player
		var out: Vector2 = quest._exit_of(1)
		if who.position.distance_to(out) < 48.0:
			gone = true
			walking = false
			who.visual.play("talk_side")
			quest.level.hud.message(bye, 3.0)
			quest.guest_home()
			Burst.spawn(who.get_parent(), who.position + Vector2(0, -30), Color("fff0c8"), 26, 80.0, true)
			var t := who.create_tween()
			t.tween_interval(0.7)
			t.tween_property(who, "modulate:a", 0.0, 0.9)
			t.tween_callback(who.queue_free)
			return
		var to := p.position - who.position
		if to.length() > FAR + 46.0 or p.state == Player.State.DOWN:      # lost your hand
			walking = false
			who.visual.play("idle_side")
			if not _told:
				_told = true
				quest.level.hud.message(HouseQuest.words_().night.scared, 2.4)
			return
		if to.length() > 34.0:
			who.position += to.normalized() * minf(104.0, to.length() * 1.7) * delta
			if who.visual.animation != &"walk_side":
				who.visual.play("walk_side")
			if absf(to.x) > 3.0:
				who.visual.flip_h = to.x < 0.0
				who.visual.offset.x = who.visual.foot.x - who.visual.meta.frame[0] if who.visual.flip_h else -who.visual.foot.x
		elif who.visual.animation == &"walk_side":
			who.visual.play("idle_side")


class Mover extends Node:
	var guest: Guest

	func _physics_process(delta: float) -> void:
		guest.move(delta)


# --- room 3: the long years -----------------------------------------------------------------------------------------------

func _start_years() -> void:
	var f := _floor(2)
	_film(true)
	Audio.music("music_hollow")
	level.look_at_spot = f.get_center() + Vector2(0, -20)
	for i in CANDLES:
		var a := TAU * i / CANDLES + 0.3
		var c := Flame.new()
		c.position = (f.get_center() + Vector2(cos(a) * 158.0, sin(a) * 74.0 + 8.0)).round()
		level.world.add_child(c)
		_flames.append(c)
	await _wait(0.8)
	await _say(_old(f.get_center()), words.years.start)
	_film(false)
	level.goal.announce(words.years.task, false, 8.0)
	_years_again()


func _years_again() -> void:
	_left = HOLD_OUT
	_next = 1.4
	_shown = -1
	_clear()
	for c in _flames:
		c.lit = true


func _long_years(delta: float) -> void:
	_left -= delta
	_next -= delta
	var f := _floor(2)
	var p := level.player
	for c in _flames:
		if not c.lit and p.position.distance_to(c.position) < 26.0:
			c.light()
	if _next <= 0.0 and _left > 3.0:
		var done := 1.0 - _left / HOLD_OUT
		_next = lerpf(1.9, 0.95, done)
		var burning := _flames.filter(func(c: Flame) -> bool: return c.lit)
		if not burning.is_empty():
			var side := randi() % 4
			var from := Vector2(f.position.x + 14, randf_range(f.position.y + 30, f.end.y - 20)) if side == 0 else Vector2(f.end.x - 14, randf_range(f.position.y + 30, f.end.y - 20)) if side == 1 else Vector2(randf_range(f.position.x + 20, f.end.x - 20), f.end.y - 16 if side == 2 else f.position.y + 26)
			Snuffer.send(level.world, from, burning.pick_random(), lerpf(46.0, 74.0, done))
	var s := ceili(_left)
	if s != _shown and s >= 0:
		_shown = s
		level.hud.message(words.years.left % s, 1.4)
	if _flames.all(func(c: Flame) -> bool: return not c.lit):
		Audio.play("dray_hole", 0.0)
		level.hud.message(words.years.lost, 3.0)
		_years_again()
	elif _left <= 0.0:
		_running = -1
		for n: Node in get_tree().get_nodes_in_group("projectiles"):
			if n is Snuffer:
				n._go()
		_years_over()


func _years_over() -> void:
	_film(true)
	for c in _flames:
		c.light()
	Audio.play("shrine", 0.0)
	await _wait(1.2)
	await _say(_old(level.player.position), words.years.done)
	_film(false)
	Audio.music(level.music)
	_room_done(2)


## One of the candles that matter.
class Flame extends Node2D:
	const PIC := preload("res://assets/environment/quests/candle_4.png")
	var lit := true
	var t := randf() * 9.0

	func light() -> void:
		if not lit:
			lit = true
			Audio.play("fire", 0.2)
			Burst.spawn(get_parent(), position + Vector2(0, -26), Color("ffd890"), 10, 60.0, true)

	func snuff() -> void:
		if lit:
			lit = false
			Audio.play("deny", 0.2)
			Burst.spawn(get_parent(), position + Vector2(0, -26), Color("6b5bb4"), 10, 50.0, true)

	func _process(delta: float) -> void:
		t += delta
		queue_redraw()

	func _draw() -> void:
		var size := PIC.get_size() * 3.0
		draw_rect(Rect2(-14, -4, 28, 8), Color("5a3f3c"))
		draw_rect(Rect2(-14, -4, 28, 2), Color("eec27a"))
		if lit:
			var r := 58.0 + 4.0 * sin(t * 8.0)
			draw_texture_rect(HouseQuest.GLOW, Rect2(-r, -38 - r, r * 2.0, r * 2.0), false, Color(1.0, 0.78, 0.4, 0.55))
			draw_texture_rect(PIC, Rect2(Vector2(-size.x / 2.0, -size.y), size), false)
		else:
			draw_texture_rect_region(PIC, Rect2(-size.x / 2.0, -size.y + 18.0, size.x, size.y - 18.0), Rect2(0, 6, PIC.get_width(), PIC.get_height() - 6), Color(0.45, 0.42, 0.66))
			for i in 3:
				var k := fmod(t * 0.6 + i * 0.33, 1.0)
				draw_rect(Rect2((Vector2(sin(t * 2.0 + i) * 4.0, -34.0 - k * 26.0)).round(), Vector2(2, 2)), Color(0.7, 0.66, 0.9, 1.0 - k))


## It wants the dark. It does not care about you, only about the candle.
class Snuffer extends DeadFx.Walker:
	var candle: Flame
	var _blow := 0.0

	static func send(parent: Node, at: Vector2, to: Flame, p_speed: float) -> void:
		var s := Snuffer.new()
		s.kind = randi() % 6
		s.speed = p_speed
		s.candle = to
		s.add_child(s.ground)
		DeadFx.add(parent, s, at)
		s.add_to_group("hittable")
		Settings.glide(s)

	func _physics_process(delta: float) -> void:
		t += delta
		ground.r = 17.0 * clampf(t / 0.3, 0.0, 1.0) * clampf((1.3 - t) / 0.4, 0.0, 1.0)
		if off >= 0.0:
			off += delta
			modulate.a = 1.0 - off / 0.3
			if off > 0.3:
				queue_free()
		elif t > 0.85 and is_instance_valid(candle):
			var to := candle.position - position
			left = to.x < 0.0
			if not candle.lit:
				_go()
			elif to.length() > 17.0:
				position += to.normalized() * speed * delta
			else:
				_blow += delta
				if _blow > 0.7:
					candle.snuff()
					_go()
		queue_redraw()


# --- room 4: the last evening ---------------------------------------------------------------------------------------------------

func _start_evening() -> void:
	var f := _floor(3)
	var he := _person("npc_old_death", "OldDeath", f.position + Vector2(118, 122))
	he.remove_from_group("interactable")
	var sit: Array[StorySpot] = [null]
	sit[0] = _spot(f.position + Vector2(300, 128), 60.0, func() -> String: return "" if _busy else words.evening.prompt, func() -> void:
		sit[0].queue_free()
		_evening(he))
	_running = 3


func _evening(he: Npc) -> void:
	var f := _floor(3)
	var p := level.player
	_film(true)
	p.position = f.position + Vector2(292, 122)
	p.aim = Vector2.LEFT
	p._face(Vector2.LEFT)
	level.look_at_spot = f.get_center() + Vector2(0, -8)
	Audio.music("music_orla")
	await _wait(1.0)
	var visitor := Sprite2D.new()
	visitor.texture = load(A + "visitor.png")
	visitor.scale = Vector2(2, 2)
	visitor.position = Vector2(f.get_center().x, f.end.y - 100.0)
	visitor.z_index = 2
	visitor.modulate = Color(1, 1, 1, 0)
	level.add_child(visitor)
	for row: Array in words.evening.scene:
		match row[0]:
			"knock":
				Audio.music("")
				await _wait(1.0)
				for i in 3:
					Audio.play("step", 0.0)
					p.shake(1.0)
					await _wait(0.42)
				await _wait(1.2)
				Audio.play("chain", 0.0)
				he.visual.flip_h = false
				create_tween().tween_property(visitor, "modulate:a", 0.66, 2.2)
				await _wait(2.6)
			"dark":
				await _wait(1.4)
				Audio.play("swing", 0.0)
				var black := ColorRect.new()
				black.color = Color("06040c")
				black.size = Vector2(640, 360)
				level.get_node("Hud").add_child(black)
				level.get_node("Hud").move_child(black, 0)
				Audio.play("incapacitated", 0.0)
				await _wait(2.6)
			_:
				await _say(he, [row[1]])
				await _wait(0.5)
	reach(level, Step.EVENING_DONE)
	_from = "house"
	level.travel("res://scenes/world/garden.tscn")
