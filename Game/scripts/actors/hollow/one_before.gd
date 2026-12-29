class_name OneBefore
extends Enemy
## The One Before You: the traveler who came here last, in the cloak of Death. He knows every move you know, because they are the same ones, and he holds the weapon that you hold.
## This node is what you hit and what the bar shows. While he fights his body is a ShadowYou; before and after it his own picture stands here, with the hood down.
## He holds every blow back first (light gathers on his weapon, like when you charge one). There is no jump in this game: run out of his reach, or behind him.

const DRINK := 1.25

var me: ShadowYou
var act := ""
var act_time := 0.0
var _plan: Array = []         # blows that still come: seconds he holds each of them
var _cool := {}
var _breath := 0.6
var _side := 1.0
var _potions := 2
var _line := 0
var _fired := {}
var _to := Vector2.ZERO
var _said := false
var _last := ""


func _ready() -> void:
	super()
	_play("idle")
	_say_nothing()


func _say_nothing() -> void:
	overlay.hide()


func speaker() -> String:
	return Game.npcs.one_before.name


func set_talking(_on: bool) -> void:
	pass


func prompt() -> String:
	return "Talk" if state == State.DOWN and me == null else ""


func interact(room: Node) -> void:
	var lines: Array = Game.npcs.one_before.after
	room.talk(self, [lines[_line % lines.size()]])
	_line += 1


func look_at_point(at: Vector2) -> void:
	_face((at - global_position).normalized())


func show_face(_on: bool) -> void:
	pass


func show_roar() -> void:
	Audio.play("souls")
	Burst.spawn(get_parent(), position + Vector2(0, -30), Color("2a2438"), 40, 150.0)


## The cloak closes, and from now on it is like looking in a mirror.
func hood_up() -> void:
	if me:
		return
	var body: Node = load("res://scenes/actors/player.tscn").instantiate()
	body.set_script(load("res://scripts/actors/hollow/shadow_you.gd"))
	me = body
	me.position = position
	get_parent().add_child(me)
	_copy_weapon()
	me.look(Vector2.DOWN)
	visual.hide()
	Audio.play("swing", 0.0)
	Burst.spawn(get_parent(), position + Vector2(0, -44), Color("0e0f16"), 26, 90.0)


func _copy_weapon() -> void:
	var you: Player = get_tree().get_first_node_in_group("player")
	if you and me and me.weapon_data().id != you.weapon_data().id:
		me.give_weapon(you.weapon_data().id)
		if act != "" or _said:
			Burst.spawn(get_parent(), me.position + Vector2(0, -26), Color("b070ee"), 18, 80.0, true)
			Audio.play("ui_move")
	_said = true


## After the fight he takes the hood off again and stands there.
func stand_up() -> void:
	if me:
		position = me.position
		me.queue_free()
		me = null
	visual.show()
	visual.play("idle_side")
	state = State.DOWN
	queue_redraw()


func lay_down() -> void:
	super()
	visual.play("idle_side")


func _physics_process(delta: float) -> void:
	if me == null:
		_time += delta
		_flash = maxf(0.0, _flash - delta * 7.0)
		visual.set_flash(_flash)
		if visual.animation != &"idle_side":
			visual.play("idle_side")
		return
	_time += delta
	act_time += delta
	_breath -= delta
	_flash = maxf(0.0, _flash - delta * 7.0)
	for k: String in _cool:
		_cool[k] = maxf(0.0, _cool[k] - delta)
	var you: Player = get_tree().get_first_node_in_group("player")
	me.wish = Vector2.ZERO
	me.runs = false
	if state != State.DOWN and not passive and you and you.state != Player.State.DOWN:
		state = State.CHASE
		if act == "":
			_copy_weapon()
			_think(you, delta)
		else:
			if call("_do_" + act, you, delta):
				act = ""
				_breath = randf_range(0.25, 0.55) * (0.7 if _angry() else 1.0)
				if me.state != Player.State.DOWN:
					me.lower_hand()
	me.position = me.position.clamp(arena.position, arena.end)
	position = me.position
	overlay.queue_redraw()


func _angry() -> bool:
	return health < max_health * 0.5


func _ready_for(what: String) -> bool:
	return _cool.get(what, 0.0) <= 0.0


func _start(what: String, cool: float) -> void:
	act = what
	act_time = 0.0
	_fired.clear()
	_cool[what] = cool
	_last = what


func _once(what: String) -> bool:
	if _fired.has(what):
		return false
	_fired[what] = true
	return true


func _reach() -> float:
	return float(me.weapon_data().reach)


func _shoots() -> bool:
	return me.weapon_data().has("shoot")


func _think(you: Player, delta: float) -> void:
	var to := you.global_position - me.global_position
	var dist := to.length()
	me.look(to)
	if _breath > 0.0:
		_walk_around(to, dist, delta)
		return
	if health < max_health * 0.42 and _potions > 0 and dist > 120.0 and _ready_for("drink"):
		_start("drink", 12.0)
		return
	var options: Array[String] = []
	if _shoots():
		options = ["arrows", "arrows"]
		if dist < 90.0:
			options = ["back"]
	else:
		if dist < _reach() + 34.0:
			options.append_array(["one", "three", "three"])
		elif dist < 330.0 and _ready_for("dash"):
			options.append_array(["dash", "dash"])
	if _ready_for("skill") and dist > 70.0:
		options.append("skill")
	if _angry() and _ready_for("cloak") and dist < 300.0:
		options.append_array(["cloak", "cloak"])
	if _angry() and _ready_for("echo") and dist < 260.0:
		options.append("echo")
	options = options.filter(func(o: String) -> bool: return o != _last or o in ["three", "arrows"])
	if options.is_empty():
		me.wish = to.normalized()
		me.runs = dist > 170.0
		return
	var pick: String = options.pick_random()
	_plan = {"one": [0.72], "three": [0.62, 0.34, 0.58] if not _angry() else [0.54, 0.30, 0.30, 0.62], "dash": [0.34], "cloak": [0.46]}.get(pick, [])
	_start(pick, {"dash": 3.6, "skill": 5.5, "cloak": 5.0, "echo": 9.0}.get(pick, 0.6))


func _walk_around(to: Vector2, dist: float, delta: float) -> void:
	if randf() < delta * 0.7:
		_side = -_side
	var want := to.normalized().orthogonal() * _side + to.normalized() * clampf((dist - (150.0 if _shoots() else 104.0)) / 40.0, -1.0, 1.0)
	me.wish = want.limit_length(1.0)


## Blow after blow. He turns to you between them, not during the last moment of one.
func _blows(you: Player) -> bool:
	if me.is_busy():
		if me._waited < me.hold_for - 0.24:
			me.look(you.global_position - me.global_position)
		return false
	if _plan.is_empty():
		return true
	me.look(you.global_position - me.global_position)
	me.blow(_plan.pop_front())
	return false


func _do_one(you: Player, _delta: float) -> bool:
	return _blows(you)


func _do_three(you: Player, _delta: float) -> bool:
	return _blows(you)


## He sprints at you, a little past you, and strikes from there.
func _do_dash(you: Player, _delta: float) -> bool:
	if act_time < 0.24:
		me.look(you.global_position - me.global_position)
		return false
	if _once("go"):
		Audio.play("swing", 0.1)
		_to = you.position + (you.position - me.position).normalized() * 26.0
	if not _fired.has("there"):
		var way := _to - me.position
		me.wish = way.normalized() * 1.75
		me.runs = true
		if int(act_time * 60.0) % 4 == 0:
			_ghost()
		if way.length() < 22.0 or act_time > 1.15:
			_fired["there"] = true
		return false
	return _blows(you)


func _ghost(strength := 0.5) -> void:
	var s := AfterImage.new()
	var v := me.visual
	s.texture = v.sprite_frames.get_frame_texture(v.animation, v.frame)
	s.centered = false
	s.offset = v.offset
	s.scale = v.scale
	s.flip_h = v.flip_h
	s.position = me.position
	s.modulate = Color(0.7, 0.5, 1.3, strength)
	get_parent().add_child(s)


func _do_arrows(you: Player, _delta: float) -> bool:
	if _plan.is_empty() and _once("plan"):
		_plan = [0.62, 0.26, 0.26] if not _angry() else [0.5, 0.2, 0.2, 0.2]
	return _blows(you)


func _do_back(you: Player, _delta: float) -> bool:
	me.look(you.global_position - me.global_position)
	me.wish = (me.global_position - you.global_position).normalized() * 1.3
	me.runs = true
	if int(act_time * 60.0) % 5 == 0:
		_ghost(0.35)
	return act_time > 0.7


## The mana skill of your own weapon. A sign on the floor shows where it will go.
func _do_skill(you: Player, _delta: float) -> bool:
	var kind := me.ability_id()
	if act_time < 0.5:
		me.look(you.global_position - me.global_position)
		me.raise_hand(0)
		if _once("sound"):
			Audio.play("charge", 0.05)
		return false
	me.raise_hand(1 if act_time < 0.9 else 2)
	if not _once("cast"):
		return act_time > 1.7
	var way := me.aim
	match kind:
		"black_hole":
			StarHole.open(get_parent(), (you.position + way * 10.0).clamp(arena.position, arena.end), 2.4, 220.0, 0.8)
		"spikes", "vines", "lava", "water":
			var colour: String = {"spikes": "stone", "vines": "light", "lava": "fire", "water": "soul"}[kind]
			for i in 7:
				_blasts.append(weakref(GroundBlast.spawn(get_parent(), me.position + way * (56.0 + i * 46.0), 27.0, 12.0, 0.55 + i * 0.08, colour, true)))
		_:
			var n := 5 if _angry() else 3
			for i in n:
				var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
				p.setup("fire" if kind == "fire" else "soul" if kind == "souls" else "shade", way.rotated((i - (n - 1) / 2.0) * 0.24), 205.0, 11.0, false)
				p.position = me.position + way * 14.0
				get_parent().add_child(p)
			Audio.play("shoot")
	return false


## Second half: he pulls the cloak around himself, is gone, and stands beside you with his weapon already up.
func _do_cloak(you: Player, _delta: float) -> bool:
	if act_time < 0.38:
		me.visual.modulate.a = 1.0 - act_time / 0.38
		me.modulate.a = me.visual.modulate.a
		return false
	if _once("gone"):
		Audio.play("souls", 0.1)
		Burst.spawn(get_parent(), me.position + Vector2(0, -26), Color("1a1628"), 30, 110.0)
		var from := Vector2.from_angle(randf() * TAU) * Vector2(66.0, 48.0)
		_to = (you.position + from).clamp(arena.position, arena.end)
	if act_time < 0.80:
		me.modulate.a = 0.0
		if int(act_time * 60.0) % 4 == 0:
			Burst.spawn(get_parent(), _to + Vector2(0, -20), Color("3a2c58"), 3, 40.0)
		return false
	if _once("there"):
		me.position = _to
		me.modulate.a = 1.0
		Audio.play("swing", 0.1)
		Burst.spawn(get_parent(), _to + Vector2(0, -26), Color("7c3cc4"), 20, 90.0, true)
	return _blows(you)


## Second half: three pictures of him go out from where he stands, one after the other, and each of them strikes. They show the way they will go.
func _do_echo(you: Player, _delta: float) -> bool:
	me.look(you.global_position - me.global_position)
	me.raise_hand(1)
	if _once("sound"):
		Audio.play("gather")
	for i in 3:
		if act_time > 0.35 + i * 0.42 and _once("e%d" % i):
			EchoRun.send(get_parent(), me, (you.position - me.position).normalized().rotated([0.0, 0.42, -0.42][i]), 0.62)
	return act_time > 2.2


## A potion, exactly like you do it. Hit him, and it falls out of his hand.
func _do_drink(_you: Player, _delta: float) -> bool:
	if _once("sound"):
		Audio.play("ready")
		Popup2D.spawn(get_parent(), me.position + Vector2(0, -64), "...", Color("e08a96"))
	me.raise_hand(0)
	if int(act_time * 60.0) % 12 == 0:
		Burst.spawn(get_parent(), me.position + Vector2(0, -30), Color("d8707e"), 3, 30.0, true)
	if act_time < DRINK:
		return false
	_potions -= 1
	health = minf(max_health, health + 70.0)
	Audio.play("heal", 0.0)
	Popup2D.spawn(get_parent(), me.position + Vector2(0, -60), "+70", Color("e08a96"))
	Burst.spawn(get_parent(), me.position + Vector2(0, -24), Color("d8707e"), 20, 50.0, true)
	return true


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if state == State.DOWN or me == null or passive or me.modulate.a < 0.5:
		return false
	if act == "drink":
		act = ""
		_potions -= 1
		_breath = 0.5
		me.lower_hand()
		Audio.play("deny")
		Popup2D.spawn(get_parent(), me.position + Vector2(0, -78), "He drops it", Color("e08a96"))
	health = maxf(0.0, health - amount)
	_flash = 1.0
	me._flash = 1.0
	me._knock = knock * (0.35 if me.is_busy() else 0.8)
	Popup2D.spawn(get_parent(), position + Vector2(0, -62), str(roundi(amount)), Color("fff2d8"))
	Burst.spawn(get_parent(), position + Vector2(0, -26), Color("2a2438"), 10, 90.0)
	if health <= 0.0:
		_incapacitate()
	return true


func hold_fast(seconds: float) -> void:
	_breath = maxf(_breath, seconds * 0.4)


func _incapacitate() -> void:
	state = State.DOWN
	_time = 0.0
	_cancel_blasts()
	collision_layer = 0
	remove_from_group("hittable")
	act = ""
	me.modulate.a = 1.0
	me.fall()
	Audio.play("incapacitated")
	went_down.emit(self)


func _update_visual() -> void:
	pass


func _draw() -> void:
	if me == null:
		super()
