class_name Warden
extends Ogre
## Vargun, Warden of the Ironfang: the first boss. Second only to King Gorath, and the only ogre in the keep who talks.
## Wide cut, shoulder charge, sword slam that sends vines over the floor. Below half health he calls vines under your feet.

## Row in data/npcs.json with his words.
var talk_row := "warden"

const BLADE := 2.0
## How the sword is held per movement: frame -> degrees, 0 = blade up, clockwise. One table per view.
const FRONT := {
	"idle": {0: 26}, "walk": {0: 26}, "hurt": {0: 50}, "roar": {0: 26, 4: 58, 13: 26},
	"cut": {0: 26, 2: 60, 4: 100, 6: 165, 7: 225, 8: 240, 11: 180, 12: 100, 13: 26},
	"slam": {0: 26, 2: 12, 4: 0, 7: 90, 8: 178, 13: 110, 14: 26},
}
const BACK := {
	"idle": {0: 26}, "walk": {0: 26}, "hurt": {0: 50}, "roar": {0: 26, 4: 58, 13: 26},
	"cut": {0: 26, 2: 60, 4: 100, 6: 60, 7: 10, 8: -34, 11: -10, 12: 10, 13: 26},
	"slam": {0: 26, 4: 40, 7: 14, 8: 0, 13: 14, 14: 26},
}
const SIDE := {
	"idle": {0: -28}, "walk": {0: -28}, "hurt": {0: -50}, "roar": {0: -28, 4: -60, 13: -28},
	"cut": {0: -28, 2: -70, 4: -112, 6: 10, 7: 78, 8: 104, 11: 116, 12: 40, 13: -28},
	"slam": {0: -28, 3: -46, 7: 70, 8: 142, 13: 40, 14: -28},
}

var enraged := false
var _last := ""
var _word := 0


func _ready() -> void:
	super()
	weapon.scale = Vector2(BLADE, BLADE)


# --- he can talk ------------------------------------------------------------

func speaker() -> String:
	return Game.npcs[talk_row].name


func set_talking(_on: bool) -> void:
	pass


func prompt() -> String:
	return "Talk"


func interact(room: Node) -> void:
	var lines: Array = Game.npcs[talk_row]["king" if Game.is_king_beaten() else "after"]
	room.talk(self, [lines[_word % lines.size()]])
	_word += 1


## Turns toward somebody while he stands and talks.
func look_at_point(at: Vector2) -> void:
	_dir = (at - global_position).normalized()
	_face(_dir)


## Part of the scene before the fight: raises his head and roars, nobody is hurt.
func show_roar() -> void:
	start("greet", 0.0)


func _move_greet(_player: Player, _delta: float) -> bool:
	const FPS := 9.0
	if at_frame("roar", 5, FPS):
		Audio.play("roar")
		Shockwave.spawn(get_parent(), position, 120.0, 0.0, 240.0)._hit = true
	return play_move("roar", FPS)


# --- the fight ----------------------------------------------------------------

func _think(_player: Player, dist: float, _delta: float) -> void:
	if not enraged and health < max_health * 0.5:
		enraged = true
		_anim_speed = 1.15
		start("bloom", 9.0)
		return
	var options: Array[String] = []
	if dist < radius + 74.0 and ready_for("cut"):
		options.append("cut")
	if dist > 40.0 and dist < 260.0 and ready_for("slam"):
		options.append("slam")
	if dist > 130.0 and ready_for("charge"):
		options.append("charge")
	if enraged and dist > 60.0 and ready_for("bloom"):
		options.append("bloom")
	if options.size() > 1:
		options.erase(_last)
	if not options.is_empty() and ready_for("breath"):
		_last = options.pick_random()
		start(_last, {"cut": 1.8, "slam": 4.2, "charge": 5.5, "bloom": 9.0}[_last])
	elif dist > radius + 30.0:
		walk_toward(_dir, 1.2 if enraged else 1.0)
	else:
		walk_toward(_dir, 0.0)


## After every move he needs a breath: your moment.
func _finish() -> void:
	super()
	_cool["breath"] = 0.55 if enraged else 0.9


func _move_cut(player: Player, _delta: float) -> bool:
	const FPS := 11.0
	var f := act_time * FPS * _anim_speed
	if f < 5.0:
		track(player)
	elif f < 7.5:
		velocity = _dir * 120.0
	if at_frame("hit", 7, FPS):
		dust(8, 90.0)
		if strike(player, radius + 66.0, 150.0, 16.0, 230.0):
			player.shake(4.0)
	return play_move("cut", FPS)


func _move_slam(player: Player, _delta: float) -> bool:
	const FPS := 11.0
	if act_time * FPS * _anim_speed < 6.0:
		track(player)
	if at_frame("quake", 8, FPS):
		Audio.play("slam")
		dust(14, 110.0)
		if player:
			player.shake(5.0)
		var tip := position + _dir * (radius + 26.0)
		Vines.splash(get_parent(), tip, _dir, 34.0, 14.0, false)
		var n := 5 if enraged else 3
		for i in n:
			Vines.row(get_parent(), tip, _dir.rotated(deg_to_rad(25.0) * (i - (n - 1) / 2.0)), 9, 13.0, 0.12)
	return play_move("slam", FPS)


func _move_charge(player: Player, _delta: float) -> bool:
	if act_time < 0.75:
		track(player)
		_hold("cut", mini(4, int(act_time * 9.0)))
		if at_frame("stamp", 0, 1.0):
			Audio.play("charge")
			dust(12, 80.0)
		return false
	if act_time < 1.55:
		velocity = _dir * (290.0 if enraged else 250.0)
		loop_move("walk", 22.0)
		if at_frame("dust%d" % int(act_time * 12.0), 0, 1.0):
			dust(4, 50.0)
		if player and not _fired.has("bump") and player.global_position.distance_to(global_position) < radius + 20.0:
			if player.take_hit(15.0, _dir * 330.0):
				_fired["bump"] = true
				player.shake(5.0)
		return false
	_hold("hurt", 1)      # out of breath
	return act_time > 2.35


func _move_bloom(player: Player, _delta: float) -> bool:
	const FPS := 9.0
	if at_frame("roar", 5, FPS):
		Audio.play("roar")
		Shockwave.spawn(get_parent(), position, 90.0, 0.0, 240.0)._hit = true
	var f := act_time * FPS * _anim_speed
	if f > 5.0 and f < 13.0 and player:
		player.shake(2.0)
	for i in 5:
		if player and at_frame("trap%d" % i, 5 + i * 2, FPS):
			var spot := player.global_position + player.velocity * 0.25
			Vines.trap(get_parent(), spot.clamp(arena.position, arena.end), 15.0, 0.75)
	return play_move("roar", FPS)


# --- the sword in his hand ------------------------------------------------------

func _update_visual() -> void:
	super()
	if not weapon.visible:
		return
	var parts := String(visual.animation).rsplit("_", true, 1)
	var h := visual.hand("N" if facing == "right" else "R")
	if h.is_empty():
		return
	var table: Dictionary = {"right": SIDE, "up": BACK}.get(facing, FRONT)
	var turns: Dictionary = table.get(parts[0], table.idle)
	var deg := 0.0
	for k: int in turns:
		if visual.frame >= k:
			deg = turns[k]
	var side := -1.0 if visual.flip_h else 1.0
	var grip: Array = Game.weapon_sprites[data.weapon].grip
	weapon.position = h.pos
	weapon.flip_h = side < 0.0
	weapon.offset = Vector2(-(weapon.texture.get_width() - float(grip[0])) if side < 0.0 else -float(grip[0]), -float(grip[1]))
	weapon.rotation = deg_to_rad(deg * side)
	var behind := facing == "up" or (facing == "down" and parts[0] in ["idle", "walk"])
	var want := visual.get_index() if behind else visual.get_index() + 1
	if behind != (weapon.get_index() < visual.get_index()):
		move_child(weapon, want)
