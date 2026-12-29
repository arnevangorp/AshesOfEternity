class_name ReaderFight
extends QuestFight
## In the Room of Lost Letters. He sits and reads; come close and he puts the letter away. Afterwards he gives you the only one he never opened.

static var seen := false
var quest: LettersQuest
var _met := false


func begin(in_level: Level, p_quest: LettersQuest) -> void:
	quest = p_quest
	words = LettersQuest.words_().reader
	_prepare(in_level, "res://scenes/actors/quests/reader.tscn", in_level.world.get_node("BossSpot").position, Rect2(150, 190, in_level.level_size.x - 300, in_level.level_size.y - 300))
	if LettersQuest.step() >= LettersQuest.Step.BEATEN:
		_met = true
		_sits()
	else:
		foe.show_pose("read", true)
		foe._side_now = 1.0


func _physics_process(delta: float) -> void:
	super(delta)
	var p := level.player
	if not _met and p.state == Player.State.MOVE and p.controls_enabled and p.position.distance_to(foe.position) < 236.0:
		_met = true
		_meet()


func _meet() -> void:
	var p := level.player
	_film(true)
	level.look_at_spot = foe.position + Vector2(0, -84)
	Audio.music("")
	p.aim = (foe.position - p.position).normalized()
	p._face(p.aim)
	foe.look_at_point(p.global_position)
	await _wait(0.9)
	await _say(quest.voice(words.title, foe.position), words.again if seen else words.meet)
	foe.show_pose("greet")
	foe._since = 0.0 if not seen else 1.2
	await _until("greet", "slam")
	Audio.play("slam")
	Audio.play("roar", 0.0)
	p.shake(10.0)
	Burst.spawn(foe.get_parent(), foe.position + Vector2(foe._side_now * 110.0, 0), PaperFx.WAX, 40, 220.0, true)
	for i in 3:
		PaperFx.Whirl.spin(foe.get_parent(), foe.position, 120.0 + i * 50.0, 1.0)
	_bars.title(words.title, words.sub)
	Audio.music("music_reader")
	seen = true
	while foe._since < foe._long("greet"):
		await get_tree().physics_frame
	_go()


func _half() -> void:
	_stop()
	var p := level.player
	p.shake(5.0)
	await _wait(0.6)
	if p.state == Player.State.DOWN:
		return
	_film(true)
	level.look_at_spot = foe.position + Vector2(0, -84)
	_zoom(1.3, 1.0)
	await _wait(1.2)
	await _say(quest.voice(words.title, foe.position), words.half)
	_zoom(1.0, 0.4)
	foe.show_pose("storm_in")
	Audio.play("gather", 0.0)
	await _wait(foe._long("storm_in"))
	foe.show_pose("storm", true)
	Audio.play("roar", 0.0)
	p.shake(10.0)
	for i in 6:
		PaperFx.Whirl.spin(foe.get_parent(), foe.position, 90.0 + i * 45.0, 1.0 if i % 2 else -1.0)
	_bars.title(words.title, words.sub2)
	Audio.music("music_reader")
	await _wait(1.3)
	foe.rise()
	p.potions_health = maxi(p.potions_health, 2)
	p.potions_mana = maxi(p.potions_mana, 1)
	_go()


func _won() -> void:
	_stop()
	LettersQuest.reach(level, LettersQuest.Step.BEATEN)
	level.player.shake(6.0)
	await _wait(1.8)
	if level.player.state != Player.State.DOWN:
		_film(true)
		level.look_at_spot = foe.position + Vector2(0, -70)
		await _wait(0.8)
		foe.state = Enemy.State.IDLE
		foe.passive = true
		foe.show_pose("sitread", true)
		Audio.music("music_orla")
		await _say(quest.voice(words.title, foe.position), words.beaten)
		await _ask()
		_film(false)
		level.look_at_spot = Vector2.INF
	_sits()


func _ask() -> void:
	var ask := LevelComplete.new()
	level.get_node("Menus").add_child(ask)
	ask.open(words.choose, words.choose_note, [["keep", words.keep], ["share", words.share]], 400)
	var id: String = await ask.chosen
	ask.queue_free()
	Game.progress.reader = id
	level.save_state()
	foe.show_pose("give", true)
	await _say(quest.voice(words.title, foe.position), words.keep_say if id == "keep" else words.share_say)


## He stays here. The letter first, then what stands beside him.
func _sits() -> void:
	foe.state = Enemy.State.IDLE
	foe.passive = true
	foe.collision_layer = 0
	foe.remove_from_group("hittable")
	foe.remove_from_group("enemies")
	foe._side_now = -1.0
	foe._face(Vector2.LEFT)
	foe.show_pose("give" if LettersQuest.step() < LettersQuest.Step.READ else "sitread", true)
	if "post_stamp" not in Game.progress.weapons:
		WeaponDrop.spawn(level.world, foe.position + Vector2(104, 30), "post_stamp")
	StorySpot.put(level.world, foe.position + Vector2(-34, 24), 84.0, _label, _act)


func _label() -> String:
	return words.read_prompt if LettersQuest.step() < LettersQuest.Step.READ else "Talk"


func _act() -> void:
	if LettersQuest.step() < LettersQuest.Step.READ:
		LetterPaper.open(level, LettersQuest.words_().last).closed.connect(func() -> void:
			LettersQuest.reach(level, LettersQuest.Step.READ)
			Audio.play("pickup")
			foe.show_pose("sitread", true)
			level.goal.announce(words.go, false, 10.0))
		return
	level.talk(quest.voice(words.title, foe.position), words["later_" + ("share" if Game.progress.reader == "share" else "keep")])
