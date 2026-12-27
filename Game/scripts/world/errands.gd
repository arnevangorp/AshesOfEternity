class_name Errands
extends Node
## The missions after King Gorath, always one after the other: the wanderer's house, the old man's wife, the golden stone.
## Words, order and places: data/errands.json. Nothing shows the way: the goal is a riddle, the innkeeper helps who is stuck.
## The running step is saved by name as progress.mission. A level makes one of these when the King is beaten.

enum Step { CHIEF, HOUSE, BACK, OLD_MAN, EMIL, ARROW_1, ARROW_2, ARROW_3, WIFE, HOME, SMITH, IRON, FLAME, STONE, FORGE, DONE }

## First step of each mission, and the step after its last one (for the bar on the map).
const MISSIONS := [[Step.CHIEF, Step.OLD_MAN], [Step.OLD_MAN, Step.SMITH], [Step.SMITH, Step.DONE]]

const FOE := preload("res://scenes/actors/enemy.tscn")
const PERSON := preload("res://scenes/actors/npc.tscn")
const TREE := Vector2(668, 752)            # where she hangs, in the Lily Grave
const GRAVE := Rect2(330, 560, 960, 470)
const CHAINS := [Vector2(400, 700), Vector2(1010, 716), Vector2(560, 1000)]      # the three stones that hold her
const STONE := Vector2(2432, 744)          # where the golden stone lies, in the gold cave
const CAVE_FLOOR := Rect2(1580, 636, 1290, 170)
## Up to version 0.15 the step was saved as a number.
const BEFORE := ["chief", "house", "back", "old_man", "emil", "home", "smith", "iron", "forge", "done"]

static var words: Dictionary = {}
## You fell in the middle of a fight: there you start again. And the chain stones you broke already.
static var again: Dictionary = {}
static var broken: Array = []
var level: Level
var _bars := FilmBars.new()
var _marla: Npc
var _ghosts: Array[Enemy] = []
var _stones: Array[ChainStone] = []
var _spot: FindSpot
var _foe: Enemy
var _helpers: Array[Enemy] = []
var _phase := 1
var _bubble: Node2D
var _from := Vector2.INF
var _busy := false
var _lit := false
var _waves := 0
var _hinted := false


static func step() -> int:
	var id: String = Game.progress.get("mission", "")
	if id == "":
		id = BEFORE[clampi(int(Game.progress.get("errand", 0)), 0, BEFORE.size() - 1)]
	return Step.keys().find(id.to_upper())


static func is_on() -> bool:
	return Game.is_done("palace")


static func row(of := -1) -> Dictionary:
	if words.is_empty():
		words = Game.read_json("res://data/errands.json")
	return words.steps[step() if of < 0 else of]


## Level that has something to do for the running mission, "" = none. Only for the script: the player has to find out himself.
static func place() -> String:
	return row().place if is_on() else ""


func begin(in_level: Level) -> void:
	level = in_level
	var hud := level.get_node("Hud")
	hud.add_child(_bars)
	hud.move_child(_bars, 0)
	var guide := ErrandGuide.new()
	guide.errands = self
	guide.room = level
	hud.add_child(guide)
	hud.move_child(guide, 0)
	if level.level_id == "level_1":
		if step() > Step.HOUSE:      # there is light in the big house again
			level.get_node("World/WandererHouse/Sprite").texture = load("res://assets/environment/village/house_wanderer_lit.png")
		if step() >= Step.HOME:
			_marla = _person("npc_marla", "Marla", person("OldMan").position + Vector2(30, 5))
	if row().has("find") and _here() and (level.fight == null or level.visiting):      # a boss who still stands comes first
		_spot = FindSpot.new()
		_spot.name = "FindSpot"
		_spot.errands = self
		_spot.row = row()
		_spot.position = Vector2(row().at[0], row().at[1])
		level.world.add_child(_spot)
	match level.level_id:
		"secret":
			if step() == Step.WIFE:
				_hang_her()
			elif step() == Step.DONE:
				_haunt()
		"level_4":
			if step() == Step.STONE:
				_lay_stone()
	if again.get("step", -1) == step() and again.get("level", "") == level.level_id:
		level.player.position = again.at
		level.player.camera.reset_smoothing()
	again = {}
	if step() < Step.DONE:
		_tell(9.0)


## Called when you rise again: not all the way from the entrance.
func remember() -> void:
	if _from != Vector2.INF and step() < Step.DONE:
		again = {"step": step(), "level": level.level_id, "at": _from}


func person(node: String) -> Npc:
	return level.get_node_or_null("World/" + node)


func _person(id: String, node: String, at: Vector2) -> Npc:
	var n: Npc = PERSON.instantiate()
	n.npc_id = id
	n.name = node
	n.position = at
	level.world.add_child(n)
	return n


## The line of the running step: a riddle, or what to do right now.
func goal() -> String:
	var r := row()
	match step():
		Step.HOUSE:
			return r.goal_lock if Game.progress.get("lock_seen", false) else r.goal
		Step.WIFE:
			if level.level_id != "secret":
				return r.goal if Game.is_done("secret") else r.goal_cave
			if not _lit:
				return r.goal
			if not _all_down(_ghosts):
				return r.ghosts if _waves < 2 else r.more
			return r.free if _chains_left() == 0 else r.stones
		Step.STONE:
			if _foe:
				return r.take if _foe.state == Enemy.State.DOWN else r.shield if _bubble else r.fight
	if _spot and _spot.awake and not _spot.is_free():
		return r.fight
	return r.goal


## The mission goes on in this very place.
func _here() -> bool:
	return place() == level.level_id


func _tell(stay := 9.0) -> void:
	level.goal.announce(goal(), step() == Step.DONE, stay)
	level.pause_menu.set_note("\n".join(Objective.lines_of(goal())) + ("\n" + words.ask_inn if row().get("hint", "") != "" else ""))


func go(to: int) -> void:
	Game.progress.mission = String(Step.keys()[to]).to_lower()
	_from = Vector2.INF
	broken.clear()
	_hinted = false
	level.save_state()
	_tell(11.0)


## Who gets a gold mark, INF for nobody.
func target() -> Vector2:
	if _busy or step() == Step.DONE or not _here() or row().person == "" or not row().get("mark", true):
		return Vector2.INF
	var who := person(row().person)
	return who.global_position if who else Vector2.INF


## True when this person has something to say for the running mission.
func wants(who: Npc) -> bool:
	if step() == Step.DONE:
		return false
	if who.npc_id == "npc_innkeeper":      # every second time, so that he still tells his own stories
		_hinted = not _hinted
		return _hinted and row().get("hint", "") != ""
	return level.level_id == "level_1" and (row().person == String(who.name) or row().get("gossip", {}).has(String(who.name)))


func talk(who: Npc) -> void:
	if _busy:
		return
	var r := row()
	if who.npc_id == "npc_innkeeper":
		level.talk(who, [words.inn[step() % words.inn.size()], r.hint])
		return
	if r.get("gossip", {}).has(String(who.name)):
		level.talk(who, r.gossip[String(who.name)])
		return
	match step():
		Step.CHIEF:
			level.talk(who, r.talk, func() -> void:
				Audio.play("pickup")
				Burst.spawn(level.world, level.player.position + Vector2(0, -30), Color("ffd577"), 18, 70.0, true)
				go(Step.HOUSE))
		Step.BACK, Step.OLD_MAN, Step.EMIL, Step.SMITH:
			level.talk(who, r.talk, func() -> void: go(step() + 1))
		Step.HOME:
			_hold(true)
			await _speak(r.scene)
			_hold(false)
			level.found_weapon("bow_wood")
			go(Step.SMITH)
			level.goal.announce("Marla's Bow: %s shoots an arrow where you look." % Game.key_name("attack"), true, 7.0)
			await _wait(7.5)
			_tell(9.0)
		Step.FORGE:
			_forge()


# --- small scenes -------------------------------------------------------------

func _wait(seconds: float) -> void:
	await level.get_tree().create_timer(seconds, false).timeout


func _hold(on: bool) -> void:
	_busy = on
	_bars.roll(on)
	level.player.controls_enabled = not on
	level.player.velocity = Vector2.ZERO
	level.hud.set_quiet(on)
	if not on:
		level.look_at_spot = Vector2.INF


## Several people talk in turn: [[node, [pages]], ...]
func _speak(lines: Array) -> void:
	for part: Array in lines:
		var who := person(part[0])
		level.look_at_spot = who.global_position + Vector2(0, -26)
		await _wait(0.25)
		var read := [false]
		level.talk(who, part[1], func() -> void: read[0] = true)
		while not read[0]:
			await level.get_tree().process_frame


# --- things to find -----------------------------------------------------------

func _all_down(list: Array[Enemy]) -> bool:
	return list.all(func(e: Enemy) -> bool: return e.state == Enemy.State.DOWN)


func _spawn(id: String, at: Vector2, area: Rect2) -> Enemy:
	var e: Enemy = FOE.instantiate()
	e.enemy_id = id
	e.name = "Mission%d" % level.world.get_child_count()
	e.position = at
	e.arena = area
	level.world.add_child(e)
	Burst.spawn(level.world, at + Vector2(0, -24), Color("ffe9a8") if e.data.region == "gilded" else Color("a7e6f0"), 22, 90.0, true)
	return e


func _physics_process(_delta: float) -> void:
	if level == null or _busy or level.inside:
		return
	var p := level.player.position
	if _spot and not _spot.awake and p.distance_to(_spot.position) < FindSpot.NEAR:
		_ambush()
	elif step() == Step.WIFE and level.level_id == "secret" and not _lit and p.distance_to(TREE) < 215.0:
		_wake_ghosts()
	elif step() == Step.STONE and level.level_id == "level_4" and _foe == null and p.distance_to(STONE) < 150.0 and p.y > 620.0:
		_meet_sentinel()
	elif _foe and _foe.state != Enemy.State.DOWN:
		if _bubble:
			if _all_down(_helpers):
				_drop_shield()
		elif _phase < 3 and _foe.health < _foe.max_health * (0.68 if _phase == 1 else 0.36):
			_raise_shield()


## You come close to the arrow, the crown, the flame: you were not the only one who was looking.
func _ambush() -> void:
	_spot.awake = true
	_from = level.player.position
	var r := row()
	Audio.play("souls" if r.find == "marla_arrow" else "beam", 0.0)
	level.player.shake(3.0)
	for f: Array in r.foes:
		var e := _spawn(f[0], _spot.position + Vector2(f[1], f[2]), Rect2(_spot.position - Vector2(260, 170), Vector2(520, 340)))
		_spot.foes.append(e)
		e.went_down.connect(func(_who: Enemy) -> void:
			if _spot and _spot.is_free():
				Audio.play("shrine")
				_tell(6.0))
		await _wait(0.16)
	_tell(6.0)


func found(spot: FindSpot) -> void:
	var r := row()
	Audio.play("pickup", 0.0)
	Burst.spawn(level.world, spot.position + Vector2(0, -26), Color("ffd577") if r.find == "crown" else Color("c8f6f8"), 30, 100.0, true)
	spot.queue_free()
	_spot = null
	if r.has("gives") and r.gives not in Game.progress.things:
		Game.progress.things.append(r.gives)
	go(step() + 1)
	_busy = true
	level.player.controls_enabled = false
	level.player.velocity = Vector2.ZERO
	await _wait(0.45)
	for page: String in r.read:
		var read := [false]
		level.show_dialogue("", page, func() -> void: read[0] = true)
		while not read[0]:
			await level.get_tree().process_frame
		await _wait(0.12)
	level.player.controls_enabled = true
	_busy = false
	_tell(12.0)


# --- the Lily Grave -----------------------------------------------------------

func _hang_her() -> void:
	var h := HangingWife.new()
	h.name = "Hanging"
	h.position = TREE
	h.errands = self
	level.world.add_child(h)
	for i in CHAINS.size():
		var c := ChainStone.new()
		c.name = "Chain%d" % i
		c.position = CHAINS[i]
		c.to = TREE + Vector2(0, -64)
		level.world.add_child(c)
		_stones.append(c)
		c.broke.connect(_chain_broke)
		if i in broken:
			c.fall()


func _chains_left() -> int:
	return _stones.filter(func(c: ChainStone) -> bool: return not c.is_broken()).size()


func is_free() -> bool:
	return _lit and _chains_left() == 0 and _all_down(_ghosts)


func _wave(list: Array) -> void:
	_waves += 1
	Audio.play("souls")
	level.player.shake(3.0)
	for g: Array in list:
		var e := _spawn(g[0], g[1], GRAVE)
		_ghosts.append(e)
		e.went_down.connect(func(_who: Enemy) -> void:
			if _all_down(_ghosts):
				Audio.play("shrine")
				for c in _stones:
					c.locked = false
				_tell(9.0))
		await _wait(0.18)
	_tell(6.0)


func _wake_ghosts() -> void:
	_lit = true
	_from = level.player.position
	if not broken.is_empty():      # you fell, but what is broken stays broken
		for c in _stones:
			c.locked = false
		_waves = 1
		_next_wave(_stones[broken.back()].position)
		return
	_wave([["hollow_wanderer", Vector2(560, 860)], ["hollow_wanderer", Vector2(900, 800)], ["lost_wisp", Vector2(480, 800)], ["lost_wisp", Vector2(980, 700)]])


func _chain_broke(c: ChainStone) -> void:
	broken.append(_stones.find(c))
	_next_wave(c.position)


## Every stone that breaks wakes a few more of them.
func _next_wave(at: Vector2) -> void:
	match broken.size():
		1:
			_wave([["lost_wisp", at + Vector2(-70, 40)], ["lost_wisp", at + Vector2(70, 40)], ["hollow_wanderer", Vector2(760, 860)]])
		2:
			_wave([["hollow_wanderer", at + Vector2(-60, 50)], ["hollow_wanderer", at + Vector2(60, 50)], ["lost_wisp", Vector2(760, 700)]])
		_:
			_wave([["spectral_guardian", Vector2(760, 820)], ["lost_wisp", Vector2(560, 720)], ["lost_wisp", Vector2(960, 720)]])


## When everything is done the ghosts keep coming back: somewhere to use the new weapons.
func _haunt() -> void:
	for g: Array in [["hollow_wanderer", Vector2(620, 860), GRAVE], ["lost_wisp", Vector2(900, 760), GRAVE], ["spectral_guardian", Vector2(860, 880), GRAVE], ["hollow_wanderer", Vector2(1900, 1340), Rect2(1600, 1216, 1000, 300)], ["lost_wisp", Vector2(2200, 1330), Rect2(1600, 1216, 1000, 300)], ["spectral_guardian", Vector2(2080, 1350), Rect2(1600, 1216, 1000, 300)], ["hollow_wanderer", Vector2(2150, 910), Rect2(1672, 760, 1020, 266)], ["lost_wisp", Vector2(1960, 900), Rect2(1672, 760, 1020, 266)]]:
		var e := _spawn(g[0], g[1], g[2])
		e.sight = 190.0
	level.goal.announce(words.grave_again, false, 7.0)


## Called by the chains when you take her down.
func free_her(h: HangingWife) -> void:
	_hold(true)
	level.look_at_spot = TREE + Vector2(0, -50)
	await _wait(0.7)
	await h.let_down()
	_marla = _person("npc_marla", "Marla", h.position)
	_marla._called = true
	h.queue_free()
	await _wait(0.5)
	var read := [false]
	level.talk(_marla, row().wake, func() -> void: read[0] = true)
	while not read[0]:
		await level.get_tree().process_frame
	Burst.spawn(level.world, _marla.position + Vector2(0, -26), Color("f3eaf8"), 20, 50.0, true)
	var t := create_tween()
	t.tween_property(_marla, "modulate:a", 0.0, 0.9)
	await t.finished
	_marla.queue_free()
	_marla = null
	_hold(false)
	Audio.play("fanfare", 0.0)
	go(Step.HOME)


# --- the gold cave ------------------------------------------------------------

func _lay_stone() -> void:
	var s := GoldenStone.new()
	s.name = "GoldenStone"
	s.position = STONE
	s.errands = self
	level.world.add_child(s)


func stone_is_free() -> bool:
	return _foe != null and _foe.state == Enemy.State.DOWN and not _busy


func _meet_sentinel() -> void:
	_hold(true)
	Audio.music("")
	level.look_at_spot = STONE + Vector2(-40, -60)
	await _wait(0.9)
	var at := STONE + Vector2(-96, 14)
	if level.player.position.distance_to(at) < 60.0:
		at = STONE + Vector2(96, 14)
	var beam := LightBeam.new()
	beam.position = at
	level.world.add_child(beam)
	Audio.play("beam", 0.0)
	await _wait(0.8)
	_foe = _spawn("golden_sentinel", at, CAVE_FLOOR)
	_foe.passive = true
	_foe.visual.flip_h = level.player.position.x < at.x
	_foe.went_down.connect(_sentinel_down)
	_from = level.player.position
	Audio.play("slam")
	level.player.shake(8.0)
	Burst.spawn(level.world, at, Color("ffe9a8"), 50, 220.0)
	await _wait(0.9)
	_bars.title(row().title, row().sub)
	Audio.music("music_sentinel")
	await _wait(2.1)
	_hold(false)
	_foe.passive = false
	level.hud.boss = _foe
	_tell(5.0)


## He pulls the light around himself and calls the others. As long as they stand nothing gets through.
func _raise_shield() -> void:
	_phase += 1
	_foe.passive = true
	_foe._cancel_blasts()
	_foe.state = Enemy.State.IDLE
	_foe.remove_from_group("hittable")
	_bubble = SentinelShield.new()
	_bubble.position = Vector2(0, -52)
	_foe.add_child(_bubble)
	Audio.play("beam", 0.0)
	level.player.shake(7.0)
	_helpers.clear()
	for h: Array in ([["halo_simple", -150], ["halo_simple", 150]] if _phase == 2 else [["recruit_simple", -150], ["recruit_simple", 150], ["halo_simple", 60]]):
		var at := Vector2(clampf(_foe.position.x + h[1], CAVE_FLOOR.position.x + 40, CAVE_FLOOR.end.x - 40), clampf(_foe.position.y + randf_range(-20, 30), 660, 780))
		var beam := LightBeam.new()
		beam.position = at
		level.world.add_child(beam)
		_helpers.append(_spawn(h[0], at, CAVE_FLOOR))
	_tell(6.0)


func _drop_shield() -> void:
	_bubble.queue_free()
	_bubble = null
	_foe.passive = false
	_foe.add_to_group("hittable")
	Audio.play("roar")
	level.player.shake(6.0)
	Burst.spawn(level.world, _foe.position + Vector2(0, -70), Color("ffe9a8"), 40, 190.0)
	if _phase == 3:      # now he is angry
		_foe.data = _foe.data.duplicate(true)
		_foe.data.speed *= 1.4
		for m: Dictionary in _foe.data.moves:
			m.cooldown *= 0.65
			m.windup *= 0.85
	_tell(5.0)


func _sentinel_down(_who: Enemy) -> void:
	for h in _helpers:
		if h.state != Enemy.State.DOWN:
			h.take_hit(9999.0)
	level.hud.boss = null
	Audio.music("")
	for n: Node in get_tree().get_nodes_in_group("projectiles"):
		n.queue_free()
	level.player.shake(6.0)
	await _wait(1.6)
	Audio.music(level.music)
	_tell(9.0)


func take_stone(s: Node2D) -> void:
	Burst.spawn(level.world, s.position + Vector2(0, -30), Color("ffd577"), 34, 110.0, true)
	s.queue_free()
	Audio.play("fanfare", 0.0)
	go(Step.FORGE)


# --- the forge ----------------------------------------------------------------

func _forge() -> void:
	var r := row()
	_hold(true)
	var anvil: Vector2 = level.get_node("World/Anvil").position
	var hesta := person("Hesta")
	var nyx := person("Nyx")
	await _speak(r.scene)
	# she comes over in a cloud of moths
	var home := nyx.position
	level.look_at_spot = home + Vector2(0, -30)
	await _wait(0.6)
	Burst.spawn(level.world, home + Vector2(0, -30), Color("f6e9b0"), 34, 90.0, true)
	nyx.hide()
	await _wait(0.7)
	nyx.position = anvil + Vector2(32, -36)
	level.look_at_spot = anvil + Vector2(0, -34)
	await _wait(0.7)
	Burst.spawn(level.world, nyx.position + Vector2(0, -30), Color("f6e9b0"), 34, 90.0, true)
	nyx.show()
	await _wait(0.4)
	await _speak(r.nyx)
	level.look_at_spot = anvil + Vector2(0, -40)
	Audio.music("")
	var f := ForgeScene.new()
	f.position = anvil
	level.add_child(f)
	hesta.visual.play("talk_side")
	await f.play(level)
	_bars.title(r.title, r.sub, 4.0)
	Audio.play("fanfare", 0.0)
	await _wait(4.2)
	await f.fly_to(level.player.position + Vector2(0, -34))
	f.queue_free()
	hesta.visual.play("idle_side")
	# it wakes, shows him something, and goes back to sleep: only the sword stays (the rest comes back on the third island)
	level.player.give_weapon("star_eater")
	await _wait(1.0)
	var vision := StarVision.new()
	level.add_child(vision)
	await vision.play(level)
	vision.queue_free()
	Audio.music(level.music)
	level.found_weapon("star_asleep")
	await _wait(0.8)
	await _speak(r.after)
	Burst.spawn(level.world, nyx.position + Vector2(0, -30), Color("f6e9b0"), 30, 90.0, true)
	nyx.position = home
	_hold(false)
	go(Step.DONE)
	await _wait(1.2)
	_thank()


## Nothing is left to do on this island: thank you, and the way to the Discord.
func _thank() -> void:
	level.player.controls_enabled = false
	var end := LevelComplete.new()
	level.get_node("Menus").add_child(end)
	end.chosen.connect(func(id: String) -> void:
		if id == "discord":
			OS.shell_open(Game.DISCORD)
			return
		end.queue_free()
		level.player.controls_enabled = true)
	end.open(words.thanks.title, words.thanks.text, [["discord", words.thanks.discord], ["stay", words.thanks.stay]], 460)
