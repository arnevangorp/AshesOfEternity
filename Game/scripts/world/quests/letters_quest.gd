class_name LettersQuest
extends Node
## The Last Letters, the first long quest. Starts when King Gorath is beaten. Emil gives you his bag with four letters; you can bring them in any order, while you go on with the islands:
##   a  two brothers in the Field of the Great Sword, from their mother: the Bread Woman on the King's Bridge
##   b  Lord Aurelio, about who owns the factory: the paper lies on the cold floor under it
##   c  the King of the Volcano, from Mother Cinder. He writes back
##   d  Tomas, one of the undead on the Long Road: the one who hums
## The fifth one lies in the Room of Lost Letters under The Horned Fortress (ReaderFight). It is for you, and it leads to HouseQuest.
## Words: data/letters.json. A level makes one of these in every place of PLACES. The steps are saved as progress.letters and progress.letter_a to letter_d.

enum Step { NONE, BAG, BEATEN, READ, HOME }

const PLACES := ["level_1", "level_6", "level_7", "level_8", "ashen_1", "ashen_2", "ashen_7", "ashen_boss", "hollow_1", "hollow_2", "cold_floor", "lost_letters"]
const LAST := {"a": 3, "b": 3, "c": 4, "d": 1}      # the step in which a letter is delivered
const PERSON := preload("res://scenes/actors/npc.tscn")
const A := "res://assets/environment/quests/"
const HATCH_FACTORY := Vector2(2008, 1560)
const HATCH_FORT := Vector2(1930, 960)
const ROAD := [Vector2(1392, 4424), Vector2(912, 4144), Vector2(480, 3400), Vector2(1456, 3288), Vector2(1256, 2416), Vector2(2064, 2584)]
const HUMS := 3      # which of them it is
const WRITING := 46.0

static var words: Dictionary = {}
static var _came_from := ""
var level: Level
var _bars := FilmBars.new()
var _busy := false
var _said := {}
var _foes: Array[Enemy] = []
var _wave := 0
var _left := -1.0
var _line := 0
var _hum: Hum
var _heard := false


static func words_() -> Dictionary:
	if words.is_empty():
		words = Game.read_json("res://data/letters.json")
	return words


static func is_on() -> bool:
	return Game.is_done("palace") and not Game.is_beta()


static func step() -> int:
	return int(Game.progress.get("letters", 0))


static func at(letter: String) -> int:
	return int(Game.progress.get("letter_" + letter, 0))


static func delivered(letter: String) -> bool:
	return at(letter) >= int(LAST[letter])


static func all_delivered() -> bool:
	return LAST.keys().all(func(k: String) -> bool: return delivered(k))


static func reach(in_level: Level, to: int) -> void:
	Game.progress.letters = maxi(step(), to)
	in_level.save_state()


## For the Esc menu: who is still waiting for what.
static func note() -> String:
	if not is_on() or step() == Step.NONE or step() == Step.HOME:
		return ""
	var n: Dictionary = words_().note
	var out: Array = [n.head]
	if step() == Step.READ:
		return n.head + "\n" + n.f
	if all_delivered():
		return n.head + "\n" + n.e
	for k: String in LAST:
		if not delivered(k):
			out.append("- " + n[k + (str(at(k)) if at(k) > 0 else "")])
	return "\n".join(out)


func begin(in_level: Level) -> void:
	level = in_level
	words_()
	level.get_node("Hud").add_child(_bars)
	level.get_node("Hud").move_child(_bars, 0)
	var back := _came_from
	_came_from = ""
	match level.level_id:
		"level_6":
			_field()
		"level_7":
			if step() >= Step.BAG:
				_hatch(HATCH_FORT, _fort_label, func() -> void: _down("lost_letters"))
				_come_out(back, "lost_letters", HATCH_FORT)
		"level_8":
			if delivered("a"):      # she lives with her boys now
				var she := level.world.get_node_or_null("BreadWoman")
				if she:
					she.queue_free()
		"ashen_2":
			if at("b") >= 1:
				_hatch(HATCH_FACTORY, func() -> String: return "" if _busy else words.hatch_b.prompt, func() -> void: _down("cold_floor"))
				_come_out(back, "cold_floor", HATCH_FACTORY)
		"ashen_7":
			if at("c") == 1:
				var by: Vector2 = level.world.get_node("WaterText").position
				for down: float in [8.0, 130.0, 250.0]:      # the whole shore works, not one spot
					StorySpot.put(level.world, by + Vector2(0, down), 92.0, func() -> String: return words.king.ink_prompt if at("c") == 1 else "", _take_ink)
				_show_ink(by + Vector2(-8, 62))
				get_tree().create_timer(2.5).timeout.connect(func() -> void: if at("c") == 1: level.goal.announce(words.king.ink_here, false, 8.0))
		"ashen_boss":
			if step() >= Step.BAG and Game.is_done("ashen_boss"):
				StorySpot.put(level.world, level.world.get_node("King").position + Vector2(0, 40), 74.0, _king_label, _king_act)
		"hollow_1":
			if delivered("d"):
				_person("npc_tomas", "Tomas", level.world.get_node("Keeper").position + Vector2(54, 26))
		"hollow_2":
			if step() >= Step.BAG and at("d") == 0:
				_road()
		"cold_floor":
			_cold_floor()
		"lost_letters":
			_lost_letters()


# --- small things ------------------------------------------------------------------------------------

func _person(id: String, node: String, where: Vector2) -> Npc:
	var n: Npc = PERSON.instantiate()
	n.npc_id = id
	n.name = node
	n.position = where
	level.world.add_child(n)
	return n


## Somebody who talks and is only a picture for the rest.
func voice(called: String, where: Vector2) -> LandingQuest.Voice:
	var v := LandingQuest.Voice.new()
	v.called = called
	v.position = where
	level.world.add_child(v)
	return v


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


func _paper(lines: Array) -> void:
	await LetterPaper.open(level, lines).closed
	await get_tree().process_frame


func _put(letter: String, to: int) -> void:
	Game.progress["letter_" + letter] = maxi(at(letter), to)
	level.save_state()


## A letter has arrived.
func _delivered(letter: String, text: String) -> void:
	_put(letter, LAST[letter])
	Audio.play("fanfare", 0.0)
	Burst.spawn(level.world, level.player.position + Vector2(0, -34), Color("ffe6ac"), 26, 100.0, true)
	level.goal.announce(words.note.e if all_delivered() else text, not all_delivered(), 9.0)


## One line at a time, over and over.
func _next(key: String, lines: Array) -> Array:
	_said[key] = int(_said.get(key, -1)) + 1
	return [lines[_said[key] % lines.size()]]


func _hatch(where: Vector2, label: Callable, act: Callable) -> void:
	var s := Sprite2D.new()
	s.texture = load(A + "hatch.png")
	s.scale = Vector2(2, 2)
	s.position = where + Vector2(0, -30)
	s.z_index = -1
	level.world.add_child(s)
	StorySpot.put(level.world, where + Vector2(0, 14), 58.0, label, act)


func _down(to: String) -> void:
	if to == "lost_letters" and not all_delivered() and step() < Step.BEATEN:
		return
	Audio.play("unlock")
	level.travel("res://scenes/world/%s.tscn" % to, "Stairs")


func _come_out(back: String, from: String, where: Vector2) -> void:
	if back == from:
		level.player.position = where + Vector2(0, 40)
		level.player.reset_physics_interpolation()
		level.player.camera.reset_smoothing()


func _stairs(up_label: Callable, to: String) -> void:
	StorySpot.put(level.world, level.world.get_node("Stairs").position + Vector2(0, -8), 46.0, up_label, func() -> void:
		_came_from = level.level_id
		Audio.play("ui_select")
		level.travel("res://scenes/world/%s.tscn" % to))


func _spawn(id: String, where: Vector2, room: Rect2) -> Enemy:
	var row: Dictionary = Game.enemies[id]
	var e: Enemy = load(row.get("scene", "res://scenes/actors/enemy.tscn")).instantiate()
	e.enemy_id = id
	e.position = where
	e.sight = 900.0
	level.world.add_child(e)
	e.arena = room
	if e is Ogre:      # these know that you are here
		e.aware = true
		e.alert = 1.0
	e.reset_physics_interpolation()
	Burst.spawn(level.world, where + Vector2(0, -20), Color("e8d8c4"), 12, 70.0, true)
	_foes.append(e)
	return e


func _all_down() -> bool:
	return _foes.all(func(e: Enemy) -> bool: return not is_instance_valid(e) or e.state == Enemy.State.DOWN)


## They get up and limp away while you are busy with something better.
func _send_off() -> void:
	for e in _foes:
		if is_instance_valid(e):
			var go := e.create_tween()
			go.tween_interval(0.6)
			go.tween_property(e, "modulate:a", 0.0, 1.0)
			go.tween_callback(e.queue_free)
	_foes.clear()


# --- who has something to say -------------------------------------------------------------------------

func wants(who: Npc) -> bool:
	if _busy:
		return true
	match who.npc_id:
		"npc_emil":
			if Errands.is_on() and Errands.step() == Errands.Step.EMIL:
				return false
			return true
		"npc_fallen_c", "npc_fallen_d2":
			return step() >= Step.BAG
		"npc_maid":
			return at("a") in [1, 2]
		"npc_mother_field":
			return true
		"npc_aurelio":
			return step() >= Step.BAG
		"npc_ferro":
			return delivered("b") and Game.progress.factory == "give"
		"npc_cinder", "npc_cinder_road":
			return at("c") >= 3
		"npc_tomas":
			return true
	return false


func talk(who: Npc) -> void:
	if _busy:
		return
	match who.npc_id:
		"npc_emil":
			_emil(who)
		"npc_fallen_c", "npc_fallen_d2":
			_brother(who)
		"npc_maid":
			if at("a") == 1:
				level.talk(who, words.brothers.mother, func() -> void:
					_put("a", 2)
					level.goal.announce(words.note.a2, false, 9.0))
			else:
				level.talk(who, words.brothers.mother_stay)
		"npc_mother_field":
			level.talk(who, _next("mother", words.brothers.later_mother))
		"npc_aurelio":
			_aurelio(who)
		"npc_ferro":
			level.talk(who, _next("ferro", words.ferro_give))
		"npc_cinder", "npc_cinder_road":
			_cinder(who)
		"npc_tomas":
			level.talk(who, _next("tomas", words.road.later))


func _emil(who: Npc) -> void:
	var e: Dictionary = words.emil
	match step():
		Step.NONE:
			level.talk(who, e.ask, func() -> void:
				reach(level, Step.BAG)
				Audio.play("pickup")
				Burst.spawn(level.world, level.player.position + Vector2(0, -34), Color("ffe6ac"), 20, 80.0, true)
				level.goal.announce(words.started, false, 10.0))
		Step.BAG, Step.BEATEN:
			if all_delivered():
				level.talk(who, e.missing, func() -> void: level.goal.announce(words.note.e, false, 9.0))
			else:
				level.talk(who, _next("emil", e.wait))
		Step.READ:
			level.talk(who, e.home + [e.share if Game.progress.reader == "share" else e.keep], func() -> void:
				reach(level, Step.HOME)
				who.route = []
				who.set_process(false)
				Audio.play("fanfare", 0.0)
				level.goal.announce(words.title, true, 6.0)
				await _wait(6.5)
				if is_inside_tree() and HouseQuest.step() == 0:
					level.goal.announce(HouseQuest.words_().note[0], false, 10.0))
		_:
			level.talk(who, _next("emil", e.after))


# --- a: the two brothers ---------------------------------------------------------------------------------

func _field() -> void:
	if delivered("a"):
		_person("npc_mother_field", "Mother", _between())
	elif at("a") == 2:
		_ogres.call_deferred()


func _between() -> Vector2:
	var one: Vector2 = level.world.get_node("Fallen2").position
	var two: Vector2 = level.world.get_node("Fallen6").position
	return one.lerp(two, 0.42) + Vector2(18, 0)


func _brother(who: Npc) -> void:
	var b: Dictionary = words.brothers
	match at("a"):
		0:
			_film(true)
			await _say(who, b.ask)
			await _paper(b.paper)
			_film(true)
			await _wait(0.6)
			await _say(who, b.after)
			_film(false)
			_put("a", 1)
			level.goal.announce(words.note.a1, false, 9.0)
		1, 2:
			level.talk(who, _next("brother", b.stay))
		_:
			level.talk(who, b.later_one if who.npc_id == "npc_fallen_c" else b.later_two)


func _ogres() -> void:
	var mid := _between()
	var room := Rect2(mid - Vector2(360, 210), Vector2(720, 460))
	for q: Array in [["ogre_raider", -120, 90], ["ogre_raider", 130, 70], ["ogre_brute", 0, 130], ["ogre_raider", -60, 170], ["ogre_brute", 190, 150]]:
		var e := _spawn(q[0], mid + Vector2(q[1], q[2]), room)
		e.sight = 420.0
	level.goal.announce(words.brothers.ogres, false, 8.0)
	_wave = 1


func _meet_again() -> void:
	_wave = 0
	_send_off()
	_film(true)
	level.goal.announce("", true, 0.0)
	await _wait(1.2)
	var mid := _between()
	level.look_at_spot = mid + Vector2(20, -10)
	Audio.music("music_orla")
	var she := _person("npc_mother_field", "Mother", mid + Vector2(300, 46))
	if she.visual.sprite_frames.has_animation("walk_side"):
		she.visual.play("walk_side")
	she.visual.flip_h = true
	she.visual.offset.x = she.visual.foot.x - she.visual.meta.frame[0]
	var go := create_tween()
	go.tween_property(she, "position", mid, 5.2)
	await _wait(3.0)
	var people := {"mother": she, "one": level.world.get_node("Fallen2"), "two": level.world.get_node("Fallen6")}
	await go.finished
	she.visual.play("idle_side")
	await _wait(0.8)
	for row: Array in words.brothers.scene:
		await _say(people[row[0]], [row[1]])
		await _wait(0.35)
	await _wait(1.4)
	_film(false)
	_delivered("a", words.brothers.done)
	await _wait(14.0)
	if is_inside_tree():
		Audio.music(level.music)


# --- b: the factory -----------------------------------------------------------------------------------------

func _aurelio(who: Npc) -> void:
	var a: Dictionary = words.aurelio
	match at("b"):
		0:
			_film(true)
			await _say(who, a.ask)
			await _paper(a.paper)
			_film(true)
			await _wait(0.6)
			await _say(who, a.after)
			_film(false)
			_put("b", 1)
			_hatch(HATCH_FACTORY, func() -> String: return "" if _busy else words.hatch_b.prompt, func() -> void: _down("cold_floor"))
			level.goal.announce(words.note.b1, false, 9.0)
		1:
			level.talk(who, _next("aurelio", a.stay))
		2:
			_film(true)
			await _say(who, a.back)
			var ask := LevelComplete.new()
			level.get_node("Menus").add_child(ask)
			ask.open(a.choose, a.choose_note, [["give", a.give], ["burn", a.burn]], 400)
			var id: String = await ask.chosen
			ask.queue_free()
			Game.progress.factory = id
			if id == "burn":
				Audio.play("fire", 0.0)
				Burst.spawn(level.world, who.position + Vector2(10, -30), Color("ff9a50"), 34, 90.0, true)
			await _say(who, a.burned if id == "burn" else a.given)
			_film(false)
			_delivered("b", a.done)
		_:
			level.talk(who, a["later_" + ("burn" if Game.progress.factory == "burn" else "give")])


func _cold_floor() -> void:
	Audio.weather.call_deferred("wind")
	_stairs(func() -> String: return "" if _busy else words.hatch_b.up, "ashen_2")
	StorySpot.put(level.world, level.world.get_node("CabinetSpot").position, 56.0, func() -> String: return words.hatch_b.cabinet if at("b") == 1 and not _busy else "", func() -> void:
		if not _all_down():
			level.hud.message(words.hatch_b.not_yet, 2.5)
			return
		_put("b", 2)
		Audio.play("pickup")
		level.goal.announce(words.hatch_b.took, false, 9.0))
	if at("b") != 1:
		return
	var oven := _spawn("living_furnace", level.world.get_node("FurnaceSpot").position, Rect2(70, 170, level.level_size.x - 140, level.level_size.y - 230))
	oven.data = oven.data.duplicate()
	oven.data.name = words.hatch_b.furnace
	oven.max_health = 420.0
	oven.health = 420.0
	oven.visual.self_modulate = Color(0.72, 0.92, 1.35)      # it has gone out long ago, but it still walks
	level.goal.announce(words.hatch_b.first, false, 6.0)


# --- c: the King of the Volcano --------------------------------------------------------------------------------

func _king() -> Node2D:
	return level.world.get_node("King")


func _king_label() -> String:
	if _busy or _left > 0.0:
		return ""
	match at("c"):
		0: return words.king.prompt
		2: return words.king.give_ink
	return "Talk"


func _king_act() -> void:
	var k: Dictionary = words.king
	var who := voice(Game.enemies.volcano_king.name, _king().position)
	match at("c"):
		0:
			_film(true)
			await _say(who, k.ask)
			await _paper(k.paper)
			_film(true)
			await _wait(0.8)
			await _say(voice(Game.enemies.volcano_king.name, _king().position), k.after)
			_film(false)
			_put("c", 1)
			level.goal.announce(words.note.c1, false, 9.0)
		1:
			level.talk(who, k.stay)
		2:
			_film(true)
			await _say(who, k.write)
			_film(false)
			_left = WRITING
			_line = 0
			_wave = 0
			_foes.clear()
			Audio.music("music_magma")
			level.goal.announce(k.wave, false, 6.0)
		_:
			level.talk(who, k.later)


## A bottle that floats above the shore, so that you see from the road where the ink is.
var _bottle: Sprite2D


func _show_ink(where: Vector2) -> void:
	_bottle = Sprite2D.new()
	_bottle.texture = preload("res://assets/environment/quests/thing_ink.png")
	_bottle.scale = Vector2(2, 2)
	_bottle.position = where
	_bottle.z_index = 5
	level.world.add_child(_bottle)
	var glow := PointLight2D.new()
	glow.texture = _bottle_glow()
	glow.color = Color("ffdf9a")
	glow.energy = 1.3
	_bottle.add_child(glow)
	var t := _bottle.create_tween().set_loops().set_trans(Tween.TRANS_SINE)
	t.tween_property(_bottle, "position:y", where.y - 8.0, 0.9)
	t.tween_property(_bottle, "position:y", where.y, 0.9)


static func _bottle_glow() -> GradientTexture2D:
	var g := GradientTexture2D.new()
	g.gradient = Gradient.new()
	g.gradient.colors = PackedColorArray([Color.WHITE, Color.BLACK])
	g.fill = GradientTexture2D.FILL_RADIAL
	g.fill_from = Vector2(0.5, 0.5)
	g.fill_to = Vector2(1.0, 0.5)
	return g


func _take_ink() -> void:
	if at("c") != 1:
		return
	if _bottle:
		_bottle.queue_free()
	_put("c", 2)
	Audio.play("mana")
	Burst.spawn(level.world, level.player.position + Vector2(0, -10), Color("3a3478"), 18, 70.0, true)
	level.goal.announce(words.king.ink, false, 9.0)


## While he writes they come for him. When his letter is finished they are quiet.
func _writing(delta: float) -> void:
	_left -= delta
	var k: Dictionary = words.king
	var at_line := int((WRITING - _left) / (WRITING / k.lines.size()))
	if at_line >= _line and _line < k.lines.size():
		level.hud.message(k.lines[_line], 5.0)
		_line += 1
	var alive := _foes.filter(func(e: Enemy) -> bool: return e.state != Enemy.State.DOWN).size()
	if _left > 6.0 and alive < 4 and (WRITING - _left) > _wave * 4.2:
		_wave += 1
		var mid := _king().position
		var a := _wave * 2.4
		_spawn("ashbound_warrior" if _wave % 3 else "ember_spearman", mid + Vector2(cos(a) * 330.0, 150.0 + sin(a) * 90.0), Rect2(mid - Vector2(520, 10), Vector2(1040, 620)))
	if _left <= 0.0:
		_left = -1.0
		_written()


func _written() -> void:
	_film(true)
	Audio.music("")
	for e in _foes:
		if e.state != Enemy.State.DOWN:
			e.lay_down()
			Burst.spawn(level.world, e.position + Vector2(0, -20), Color("ffb070"), 14, 70.0, true)
	level.look_at_spot = _king().position + Vector2(0, -20)
	await _wait(1.6)
	await _say(voice(Game.enemies.volcano_king.name, _king().position), words.king.end)
	_film(false)
	_put("c", 3)
	Audio.play("pickup")
	Audio.music(level.music)
	level.goal.announce(words.note.c3, false, 9.0)


func _cinder(who: Npc) -> void:
	var c: Dictionary = words.cinder
	if at("c") >= 4:
		level.talk(who, c.later)
		return
	_film(true)
	await _say(who, c.back)
	await _paper(c.paper)
	_film(true)
	await _wait(0.8)
	await _say(who, c.after)
	_film(false)
	_delivered("c", words.brothers.done)


# --- d: the one who hums --------------------------------------------------------------------------------------------

func _road() -> void:
	for i in ROAD.size():
		var at_: Vector2 = ROAD[i]
		var e: Enemy = load("res://scenes/actors/enemy.tscn").instantiate()
		e.enemy_id = "hollow_wanderer"
		e.position = at_
		e.passive = true
		e.name = "Quiet%d" % i
		level.world.add_child(e)
		e.arena = Rect2(at_ - Vector2(260, 180), Vector2(520, 360))
		e.remove_from_group("hittable")
		e.collision_layer = 0
		if i == HUMS:
			_hum = Hum.new()
			_hum.position = at_ + Vector2(0, -4)
			level.world.add_child(_hum)
		StorySpot.put(e, Vector2(0, 4), 46.0, func() -> String: return words.road.prompt if e.passive and not _busy and at("d") == 0 and _wave == 0 else "", _read_to.bind(e, i))


func _read_to(e: Enemy, i: int) -> void:
	if i != HUMS:
		level.hud.message(words.road.wrong[0], 2.5)
		e.passive = false
		e.add_to_group("hittable")
		e.collision_layer = 2
		Audio.play("alert")
		return
	_film(true)
	Audio.music("")
	_hum.loud = 0.0
	level.look_at_spot = e.position + Vector2(0, -20)
	level.hud.message(words.road.right, 2.2)
	await _wait(1.8)
	await _paper(words.road.paper)
	_film(false)
	level.goal.announce(words.road.guard, false, 6.0)
	Audio.music("music_hollow")
	_foes.clear()
	_wave = 1
	_ghouls(e.position)


func _ghouls(mid: Vector2) -> void:
	for k in 4 + _wave:
		var a := TAU * k / (4 + _wave) + _wave
		_spawn("hollow_ghoul" if k % 3 else "lost_wisp", mid + Vector2(cos(a) * 190.0, sin(a) * 120.0), Rect2(mid - Vector2(420, 300), Vector2(840, 600)))


func _tomas() -> void:
	_wave = 0
	_send_off()
	_film(true)
	var e: Enemy = level.world.get_node("Quiet%d" % HUMS)
	level.look_at_spot = e.position + Vector2(0, -24)
	Audio.music("music_orla")
	await _wait(1.6)
	var he := _person("npc_tomas", "Tomas", e.position)
	he.modulate.a = 0.0
	Audio.play("heal", 0.0)
	Burst.spawn(level.world, e.position + Vector2(0, -30), Color("ffe6ac"), 40, 110.0, true)
	create_tween().tween_property(he, "modulate:a", 1.0, 1.2)
	create_tween().tween_property(e, "modulate:a", 0.0, 1.2)
	await _wait(1.9)
	e.queue_free()
	_hum.queue_free()
	await _say(he, words.road.after)
	level.fade.close_on(level.player_screen_position, func() -> void:
		he.queue_free()
		level.fade.open_on(level.player_screen_position)
		_film(false)
		_delivered("d", words.road.done))
	await _wait(16.0)
	if is_inside_tree():
		Audio.music(level.music)


# --- the fifth letter ----------------------------------------------------------------------------------------------

func _fort_label() -> String:
	return words.hatch_e.prompt if all_delivered() or step() >= Step.BEATEN else words.hatch_e.locked


func _lost_letters() -> void:
	var fight := ReaderFight.new()
	add_child(fight)
	fight.begin(level, self)
	_stairs(func() -> String: return "" if fight.fighting or _busy or not level.player.controls_enabled else words.hatch_e.up, "level_7")


# --- every moment ----------------------------------------------------------------------------------------------------

func _process(delta: float) -> void:
	if level == null or _busy:
		return
	if _left > 0.0:
		if level.player.state != Player.State.DOWN:
			_writing(delta)
	elif _wave > 0 and not _foes.is_empty() and _all_down():
		if level.level_id == "level_6":
			_meet_again()
		elif level.level_id == "hollow_2":
			if _wave < 3:
				_wave += 1
				_send_off()
				_ghouls(level.world.get_node("Quiet%d" % HUMS).position)
			else:
				_tomas()
	if _hum and _wave == 0 and is_instance_valid(_hum):
		var d := _hum.position.distance_to(level.player.position)
		_hum.loud = clampf((620.0 - d) / 420.0, 0.0, 1.0)
		if d < 520.0 and not _heard:
			_heard = true
			level.hud.message(words.road.hear, 4.0)


## He hums. You see it before you know which one of them it is.
class Hum extends Node2D:
	const NOTE := preload("res://assets/environment/quests/thing_note.png")
	var loud := 0.0
	var t := 0.0

	func _process(delta: float) -> void:
		t += delta
		queue_redraw()

	func _draw() -> void:
		if loud <= 0.0:
			return
		for i in 4:
			var k := fmod(t * 0.35 + i * 0.25, 1.0)
			draw_texture(NOTE, Vector2(sin(t * 1.6 + i * 2.0) * 16.0 - 6.0 + k * 22.0, -56.0 - k * 58.0).round(), Color(1, 1, 1, loud * sin(k * PI)))
