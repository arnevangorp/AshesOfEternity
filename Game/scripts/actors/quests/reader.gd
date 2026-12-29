class_name Reader
extends QuestBoss
## The Reader: the ogre who signed for every letter at the big gate and kept them. Boss of The Last Letters.
## First half: his stamp (wax stays on the floor), the sack around himself, a storm of letters in rows with a gap, and he reads out loud.
## Second half: two or three stamps, rows from two sides, more lines. After four or five attacks the sack tears and he goes down on his knees to pick them up: hit him then.

const COOL := {"stamp": 3.0, "bag": 4.0, "storm": 8.0, "read": 8.0}
const HAND := 118.0
const BAG := 152.0
const LINES := ["I waited for you at the bridge.", "The house is so quiet now.", "Please come home.", "Your mother asks about you.", "It snowed today. You would have liked it.", "I kept your chair.",
	"Are you warm enough?", "I am not angry any more.", "The dog still sits at the door.", "Write back. Just one word."]

var _gap := 0.0
var _said := 0
var _up := false


func _think(player: Player, dist: float, delta: float) -> void:
	var options: Array[String] = ["storm", "read"]
	options.append_array(["bag", "stamp", "stamp"] if dist < 190.0 else ["stamp", "stamp", "read", "storm"])
	if choose(options, COOL, 5 if second else 4):
		return
	var side := signf(position.x - player.position.x)
	go_to(player.position + Vector2((side if side != 0.0 else 1.0) * 112.0, -2) - position, 26.0, delta)


func _physics_process(delta: float) -> void:
	super(delta)
	if act == "" and visual.animation == &"walk_side" and int(_time * 1.8) != int((_time - delta) * 1.8):      # he is heavy
		Audio.play("step", 0.0)


func dust_(n: int, wide: float) -> void:
	for i in n:
		Burst.spawn(get_parent(), position + Vector2(randf_range(-wide, wide), randf_range(-6, 10)), Color("a8909a"), 2, 70.0, true)


## He lifts it, you see where, it comes down. The wax stays.
func _move_stamp(player: Player, delta: float) -> bool:
	act_time += delta * (_pace() - 1.0)
	var anim := "stamp" if _step == 0 else "stamp2"
	var hit := _mark(anim, "hit")
	_show(anim, act_time)
	var lock := maxf(0.03, hit - 0.62)
	if act_time < lock:
		_turn(player)
	if _now("ready", 0.05):
		Audio.play("charge", 0.05)
	if _now("mark", lock):
		_to = position + Vector2(_side_now * HAND, 8)
		if player:      # a little toward you, as far as his arm goes
			_to += ((player.position - _to) * Vector2(0.55, 0.8)).limit_length(54.0)
		PaperFx.Wax.press(get_parent(), _to.clamp(arena.position - Vector2(60, 20), arena.end + Vector2(60, 40)), (hit - act_time) / _pace(), 6.0 if second else 4.5)
	if _now("boom", hit):
		Audio.play("slam")
		Audio.play("fire", 0.1)
		dust_(12, 90.0)
		Burst.spawn(get_parent(), _to, PaperFx.WAX, 26, 150.0, true)
		if player:
			player.shake(7.0)
	if _step < (2 if second else 0) and act_time > hit + 0.22:
		_step += 1
		act_time = 0.0
		_fired.clear()
		return false
	return act_time > _long(anim)


## The sack, all the way around him.
func _move_bag(player: Player, delta: float) -> bool:
	act_time += delta * (_pace() - 1.0)
	_show("bag", act_time)
	if act_time < _mark("bag", "lock"):
		_turn(player)
	if _now("ready", 0.1):
		Audio.play("charge", 0.05)
	if _now("hit", _mark("bag", "hit")):
		Audio.play("swing", 0.0)
		Audio.play("hit_heavy", 0.1)
		PaperFx.Whirl.spin(get_parent(), position, BAG, _side_now)
		dust_(14, 130.0)
		if player:
			player.shake(4.0)
			if in_flat(player.global_position, global_position) < BAG:
				player.take_hit(21.0, (player.global_position - global_position).normalized() * 280.0)
	return act_time > _long("bag")


## All the letters go up, and come down through the room in rows.
func _move_storm(player: Player, _delta: float) -> bool:
	var into := _long("storm_in")
	var n := 5 if second else 4
	var beat := 0.95 if second else 1.15
	var stay := n * beat + 0.5
	if act_time < into:
		_turn(player)
		_show("storm_in", act_time)
		if _now("ready", 0.1):
			Audio.play("gather", 0.0)
		return false
	if act_time < into + stay:
		_loop("storm", act_time - into)
		for i in n:
			if _now("row%d" % i, into + i * beat):
				_row(player, i)
		return false
	_show("storm_out", act_time - into - stay)
	return act_time > into + stay + _long("storm_out")


func _row(player: Player, i: int) -> void:
	Audio.play("swing", 0.15)
	var room := arena.grow_individual(70, 40, 70, 60)
	var mid := room.get_center()
	var across := second and i % 2 == 1
	# the next gap is never further away than you can run
	var you := (player.position - mid) if player else Vector2.ZERO
	if across:
		var from_left := you.x > 0.0
		var g := clampf(you.y + (70.0 if randf() < 0.5 else -70.0), -room.size.y * 0.5 + 60.0, room.size.y * 0.5 - 60.0)
		PaperFx.LetterRow.send(get_parent(), Vector2(room.position.x if from_left else room.end.x, mid.y), Vector2.RIGHT if from_left else Vector2.LEFT, -g if from_left else g, room.size.y * 0.5, room.size.x, 175.0, 52.0)
	else:
		if i == 0:      # they always start on the other side of the room
			_up = you.y < -20.0
		_gap = clampf(you.x + randf_range(50.0, 110.0) * (1.0 if randf() < 0.5 else -1.0), -room.size.x * 0.5 + 80.0, room.size.x * 0.5 - 80.0)
		PaperFx.LetterRow.send(get_parent(), Vector2(mid.x, room.end.y if _up else room.position.y), Vector2.UP if _up else Vector2.DOWN, -_gap if _up else _gap, room.size.x * 0.5, room.size.y, 128.0 if second else 116.0, 60.0)


## He reads to you. The words come over the floor.
func _move_read(player: Player, _delta: float) -> bool:
	var into := _long("read_in")
	var n := 6 if second else 5
	var beat := 0.80 if second else 0.90
	var stay := n * beat + 1.2
	if act_time < into:
		_turn(player)
		_show("read_in", act_time)
		return false
	if act_time < into + stay:
		_loop("read", act_time - into)
		for i in n:
			if _now("line%d" % i, into + i * beat) and player:
				var room := arena.grow_individual(90, 30, 90, 60)
				var right := i % 2 == 0
				var y := player.position.y if i % 2 == 0 else player.position.y + (74.0 if randf() < 0.5 else -74.0)
				PaperFx.Line.say(get_parent(), Vector2(room.position.x if right else room.end.x, clampf(y, room.position.y, room.end.y)), LINES[_said % LINES.size()], right, 360.0 if second else 290.0, room.size.x, 0.75)
				_said += 1
				Audio.play("alert", 0.3)
		return false
	_show("read_out", act_time - into - stay)
	return act_time > into + stay + _long("read_out")


func _tired_now() -> void:
	super()
	Audio.play("dig", 0.0)
	for i in 3:
		PaperFx.Whirl.spin(get_parent(), position + Vector2(randf_range(-30, 30), 0), 40.0 + i * 24.0, -_side_now)


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(-_side_now * 8.0, -6), 78.0, 0.42)
	if state == State.DOWN or broken or not pose.is_empty():
		return
	if act == "bag" and act_time > 0.1 and act_time < _mark("bag", "hit"):
		var sure := act_time > _mark("bag", "lock")
		PixelShapes.ring(self, Vector2.ZERO, BAG, Color(PaperFx.HOT if sure else PaperFx.WAX, 0.95 if sure else 0.7), 4.0 if sure else 2.0)
