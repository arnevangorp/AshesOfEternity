class_name Player
extends CharacterBody2D
## The traveler. Four-direction sprite, eight-direction movement. Weapons are separate sprites placed in the hand.

signal stats_changed
signal message(text: String)
signal incapacitated

enum State { MOVE, ATTACK, CAST, HURT, DOWN }

const SPEED := 122.0
const SPRINT_SPEED := 205.0
const MAX_HEALTH := 100.0
const MAX_MANA := 100.0
const MAX_POTIONS := 5
const HEAL_AMOUNT := 40.0
const MANA_AMOUNT := 50.0
const ATTACK_TIMES := [0.10, 0.06, 0.09, 0.11]   # seconds per attack frame at speed 1
const SHOOT_TIMES := [0.08, 0.20, 0.07, 0.15]      # reach, pull, let go, lower
const CAST_TIMES := [0.10, 0.12, 0.10]
const INVULNERABLE_TIME := 0.8
## A press made just before the player is free to act still counts.
const BUFFER_TIME := 0.2
## Lava is a wall on a layer of its own. With the Ashbound Armor and its helmet you walk through it, up to your knees.
const LAVA_LAYER := 8
const LAVA_SPEED := 0.72
const LAVA_DEEP := 15.0
const BUTTONS := ["attack", "ability", "potion_health", "potion_mana", "next_weapon"]
## Direction the blade points on each attack frame (degrees, 0 = right, 90 = down). Left mirrors right.
const BLADE := {
	"right": [-128.0, -52.0, 24.0, 58.0],
	"down": [206.0, 150.0, 74.0, 28.0],
	"up": [8.0, -52.0, -112.0, -166.0],
}
## Every kind of blow ("blow" in weapons.json): the body does "heavy" or "light" (drawn by Tools/art_pipeline, see SIDE in rigs.py), the arms bring
## the weapon where these lists say. Five moments: wind-up, over the top, hit, follow through, back.
## Per side: where the weapon points (degrees, always turning the same way round; FLOOR = as low as the ground allows) and where the upper hand is,
## from the shoulder (from the front and the back: from between the shoulders). The sixth hand and angle: fully charged.
const FLOOR := 999.0
const BLOWS := {
	"slam": {"right": [[-118.0, -84.0, FLOOR, FLOOR, -28.0, -144.0], [Vector2(-6, -11), Vector2(2, -14), Vector2(15, 5), Vector2(14, 8), Vector2(12, 8), Vector2(-8, -9)]],
		"down": [[-128.0, -158.0, -270.0, -277.0, -236.0, -146.0], [Vector2(-7, -1), Vector2(-6, -7), Vector2(-1, 13), Vector2(0, 15), Vector2(0, 12), Vector2(-9, 1)]],
		"up": [[-34.0, -22.0, -88.0, -96.0, -66.0, 6.0], [Vector2(7, 1), Vector2(6, -6), Vector2(1, -7), Vector2(0, -5), Vector2(2, 2), Vector2(9, 3)]]},
	"chop": {"right": [[-120.0, -84.0, FLOOR, FLOOR, -28.0, -146.0], [Vector2(-6, -10), Vector2(3, -13), Vector2(15, 5), Vector2(13, 9), Vector2(11, 9), Vector2(-8, -8)]],
		"down": [[-128.0, -160.0, -270.0, -292.0, -250.0, -146.0], [Vector2(-7, 0), Vector2(-7, -5), Vector2(-1, 13), Vector2(3, 14), Vector2(2, 12), Vector2(-9, 2)]],
		"up": [[-34.0, -22.0, -92.0, -112.0, -76.0, 6.0], [Vector2(7, 1), Vector2(6, -5), Vector2(1, -6), Vector2(-3, -3), Vector2(0, 3), Vector2(9, 3)]]},
	"sweep": {"right": [[-152.0, -84.0, 18.0, FLOOR, -20.0, -172.0], [Vector2(-6, 0), Vector2(5, -7), Vector2(13, 4), Vector2(9, 9), Vector2(9, 8), Vector2(-9, 1)]],
		"down": [[-150.0, -186.0, -286.0, -322.0, -290.0, -140.0], [Vector2(-9, 3), Vector2(-8, 6), Vector2(0, 14), Vector2(6, 12), Vector2(4, 12), Vector2(-10, 3)]],
		"up": [[4.0, -36.0, -112.0, -150.0, -110.0, 20.0], [Vector2(9, 4), Vector2(8, -2), Vector2(-1, -5), Vector2(-7, 1), Vector2(-3, 4), Vector2(10, 5)]]},
	"slash": {"right": [[-132.0, -72.0, 32.0, 60.0, 4.0, -164.0], [Vector2(-5, -4), Vector2(7, -8), Vector2(15, 3), Vector2(11, 10), Vector2(10, 10), Vector2(-9, -3)]],
		"down": [[-150.0, -190.0, -286.0, -322.0, -290.0, -136.0], [Vector2(-9, 3), Vector2(-9, 7), Vector2(0, 14), Vector2(5, 12), Vector2(3, 12), Vector2(-10, 2)]],
		"up": [[4.0, -40.0, -112.0, -150.0, -110.0, 20.0], [Vector2(9, 5), Vector2(8, -2), Vector2(0, -6), Vector2(-5, 0), Vector2(-1, 4), Vector2(10, 4)]]},
	"thrust": {"right": [[-8.0, -5.0, 0.0, 0.0, -20.0, -6.0], [Vector2(-9, 4), Vector2(-2, 3), Vector2(15, 1), Vector2(14, 2), Vector2(8, 7), Vector2(-12, 4)]],
		"down": [[-262.0, -266.0, -270.0, -270.0, -255.0, -262.0], [Vector2(-6, 0), Vector2(-5, 5), Vector2(-2, 16), Vector2(-3, 14), Vector2(-4, 12), Vector2(-7, -2)]],
		"up": [[-84.0, -87.0, -90.0, -90.0, -78.0, -84.0], [Vector2(6, 12), Vector2(5, 5), Vector2(2, -8), Vector2(3, -6), Vector2(4, 3), Vector2(7, 14)]]},
}
const LIGHT := ["slash", "thrust"]
## Which picture of "heavy" and "light" belongs to each moment. Picture 1 is for charging.
const PICTURE := [0, 2, 3, 4, 5]
## Seconds per moment at speed 1: a clear wind-up, a very fast blow, a long hold. The last one stops as soon as you want something else.
const HEAVY_TIMES := [0.13, 0.045, 0.04, 0.16, 0.07]
const LIGHT_TIMES := [0.09, 0.04, 0.04, 0.12, 0.06]
## His shoulders turn along: near one forward, far one back.
const TWIST := [-2.0, 0.0, 2.0, 3.0, 1.0]
## One step along with the blow, pixels per second.
const LUNGE := {"slash": 80.0, "chop": 80.0, "slam": 110.0, "sweep": 70.0, "thrust": 150.0}
## Hold the button: he keeps the weapon up and gathers strength, at most this long (seconds). A little longer and he strikes by himself.
const CHARGE_TIME := 0.95
const CHARGE_KEEP := 0.9
const CHARGE_FROM := 0.18      # shorter than this is a normal blow
const CHARGE_MORE := 1.2       # extra damage when full: 1.2 = 2.2 times
## A greatsword while sprinting: on his right shoulder, both hands on the grip.
const CARRY := {
	"right": [Vector2(6, 5), -151.0],
	"down": [Vector2(-6, 6), -115.0],
	"up": [Vector2(6, 6), -65.0],
}
const LIFT := 460.0            # and back up to the stance, it is heavy
## How a weapon is carried when nobody is hit: light ones ready in front, heavy ones over the shoulder ("stance" in weapons.json).
const STANCE := {
	"ready": {"right": -56.0, "down": -122.0, "up": -58.0},
	"pair": {"right": -16.0, "down": -122.0, "up": -58.0},
	"shoulder": {"right": -130.0, "down": -106.0, "up": -74.0},
	"haft": {"right": -148.0, "down": -106.0, "up": -74.0},
	"bow": {"right": -72.0, "down": -58.0, "up": -122.0},
}
## Weapons in both hands, and every weapon while sprinting sideways: where the upper hand is (from the shoulder, from the front and the back from
## between the shoulders) and where the blade points. Lists: one row for each picture of the movement.
const HOLD := {
	"right": {"idle": [Vector2(9, 9), -64.0], "walk": [Vector2(10, 8), -58.0], "run": [Vector2(12, 6), -40.0], "hurt": [Vector2(8, 8), -76.0],
		"attack": [Vector2(-3, -9), Vector2(9, -7), Vector2(15, 3), Vector2(14, 8)], "cast": [Vector2(7, -5), Vector2(12, 7), Vector2(12, 6)]},
	"down": {"idle": [Vector2(-1, 12), -130.0], "walk": [Vector2(-1, 12), -128.0], "run": [Vector2(-1, 10), -122.0], "hurt": [Vector2(-2, 10), -140.0],
		"attack": [Vector2(-8, 4), Vector2(-9, 9), Vector2(-1, 14), Vector2(5, 13)], "cast": [Vector2(0, 2), Vector2(0, 11), Vector2(0, 11)]},
	"up": {"idle": [Vector2(2, 10), -52.0], "walk": [Vector2(2, 10), -53.0], "run": [Vector2(2, 9), -58.0], "hurt": [Vector2(3, 9), -42.0],
		"attack": [Vector2(9, 5), Vector2(8, -3), Vector2(-1, -5), Vector2(-7, 2)], "cast": [Vector2(0, -4), Vector2(0, 0), Vector2(0, 0)]},
}
## Pictures with the blade or the heavy head on the left.
const EDGE_LEFT := ["battle_axe", "hand_axe_a", "war_hammer"]
const ARM := 8.6               # length of the upper arm, and of the lower one
## Degrees per second from the end of a blow back to the stance.
const BLADE_RETURN := 1100.0
## Side view with two weapons: shoulder of the far arm, its length, and how far it is lifted (degrees, 0 = down) on each attack frame.
const FAR_SHOULDER := Vector2(3, -35)
const FAR_LENGTH := 15.0
const FAR_REST := 72.0
const FAR_ATTACK := [55.0, 128.0, 84.0, 46.0]
const FAR_SHADE := Color(0.74, 0.70, 0.84)

var health := MAX_HEALTH
var mana := MAX_MANA
var potions_health := 3
var potions_mana := 3
var weapon_index := 0
## Index into Game.weapons for everything the player carries.
var owned: Array[int] = [0]
## The fire gauntlet belongs to the volcano chapter. The test room switches it on.
var has_gauntlet := false
## Seconds you cannot be hit again, and what a red potion gives. The last fight is kinder than the rest.
var safe_time := INVULNERABLE_TIME
var heal_amount := HEAL_AMOUNT
## Clothes: only looks.
var outfits: Array[String] = ["traveler"]
var outfit := "traveler"
var facing := "down"
var aim := Vector2.DOWN
var state := State.MOVE
var controls_enabled := true
var in_lava := false
var sunk := 0.0                    # how deep he stands in the lava now, in pixels

var _time := 0.0
var _step := 0
var _speed_scale := 1.0
var _invulnerable := 0.0
var _cooldown := 0.0
var _knock := Vector2.ZERO
var _shake := 0.0
var _step_from := Vector2.INF     # where he was before the last step of the physics
var _blade := 0.0            # where the blade points now, before mirroring
var _blade_side := ""
var _far_arm := Node2D.new()     # the arm behind the body, only seen when it holds a second weapon
var _far_deg := 0.0
var _near_arm := Node2D.new()    # the arms before the body, under the weapon: only the fingers come over it
var _fist := Node2D.new()        # the hand around the grip, over a weapon that is held in front of the body
var _fist_at := Vector2.ZERO
var _flash := 0.0
var _with_arms: SpriteFrames
var _no_arms: SpriteFrames         # the same movements without arms: they are drawn to the handle
var _shoulders: Dictionary = {}
var _arm: Image
var _free := false
var _grip := Vector2.ZERO          # upper hand, where it is now
var _back_arms: Array = []         # [from, to, elbow side, shade] behind the body
var _front_arms: Array = []
var _far_fingers: Array = []       # from the side: where the hand of the far arm closes over the handle
var _extra := Node2D.new()        # belongs to the weapon: the string of a bow, the ring around the Star Eater
var _clock := 0.0
var _queued := ""
var _sprinting := false
var _dust_time := 0.0
var _to_break := 0.0               # a blow that still has to reach the ground, and how hard
var _last_blade := 0.0
var _held := 0.0                   # seconds the button is held in this attack
var _charging := false
var _blows := 0                    # until he has charged once: after a few blows one line tells about it
var _charge := 0.0                 # 0 to 1, stays until the blow is over
var _seen_step := -1
var _turn := 0.0                   # how fast the weapon turns in this moment
var _trail: SwingTrail
var _shine := Sprite2D.new()       # the weapon once more, as light
var _gather := Node2D.new()        # what comes to him while he charges
var _queued_time := 0.0

@onready var visual: ActorVisual = $Visual
@onready var weapon: Sprite2D = $Weapon
@onready var gauntlet: Sprite2D = $Gauntlet
@onready var off_hand: Sprite2D = $OffHand
@onready var camera: Camera2D = $Camera


func _ready() -> void:
	add_to_group("player")
	set_outfit(outfit)
	gauntlet.texture = load("res://assets/weapons/fire_gauntlet_hand.png")
	_far_arm.draw.connect(_draw_far_arm)
	add_child(_far_arm)
	_extra.draw.connect(_draw_extra)
	weapon.add_child(_extra)
	var light := CanvasItemMaterial.new()
	light.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_shine.material = light
	_shine.centered = false
	_shine.hide()
	weapon.add_child(_shine)
	_gather.z_index = 2
	_gather.draw.connect(_draw_gather)
	add_child(_gather)
	_fist.draw.connect(_draw_fist)
	add_child(_fist)
	_near_arm.draw.connect(_draw_near_arm)
	add_child(_near_arm)
	set_weapon(weapon_index)
	_play("idle")
	Settings.glide(self)


func set_weapon(index: int) -> void:
	weapon_index = wrapi(index, 0, Game.weapons.size())
	_dress(weapon, Game.weapons[weapon_index].id)
	var second: String = Game.weapons[weapon_index].get("off_hand", "")
	off_hand.set_meta("used", second != "")
	if second != "":
		_dress(off_hand, second)
	stats_changed.emit()


func is_lava_proof() -> bool:
	return outfit == "ashbound" and Game.progress.get("ash_helm", false)


## In a place with lava: only the right armor goes through it.
func mind_lava() -> void:
	set_collision_mask_value(LAVA_LAYER, not is_lava_proof())
	set_meta("lava", true)


## Is he in it at this moment? He sinks in, and comes out dripping.
func _feel_lava(delta: float) -> void:
	if not has_meta("lava") or collision_mask == 0:
		return
	var was := in_lava
	in_lava = false
	if is_lava_proof():
		var q := PhysicsPointQueryParameters2D.new()
		q.position = global_position + Vector2(0, -3)
		q.collision_mask = 1 << (LAVA_LAYER - 1)
		in_lava = not get_world_2d().direct_space_state.intersect_point(q, 1).is_empty()
	if sunk > 0.0 or in_lava:
		queue_redraw()
	if was != in_lava:
		Audio.play("fire_hit", 0.1)
		Burst.spawn(get_parent(), position, Color("ffb04a"), 14, 70.0, true)
	sunk = move_toward(sunk, LAVA_DEEP if in_lava else 0.0, 90.0 * delta)
	if in_lava and velocity.length() > 30.0:
		_dust_time -= delta
		if _dust_time <= 0.0:
			_dust_time = 0.2
			Burst.spawn(get_parent(), position + Vector2(0, 2), Color("ffb04a"), 4, 40.0, true)


func set_outfit(id: String) -> void:
	outfit = id
	if has_meta("lava"):
		mind_lava()
	var now := visual.animation
	var at := visual.frame
	var folder := "res://assets/characters/%s/" % Game.outfit(id).folder
	visual.setup(folder.trim_suffix("/"), "player")
	(visual.material as ShaderMaterial).set_shader_parameter("stars", float(id == "cosmic"))
	_with_arms = visual.sprite_frames
	_no_arms = load(folder + "free_frames.tres")
	_arm = (load(folder + "arm.png") as Texture2D).get_image()
	_free = false
	if _shoulders.is_empty():
		_shoulders = Game.read_json("res://assets/characters/player/shoulders.json")
	if visual.sprite_frames.has_animation(now):
		visual.play(now)
		visual.frame = at


func _dress(sprite: Sprite2D, id: String) -> void:
	var info: Dictionary = Game.weapon_sprites[id]
	sprite.texture = load("res://assets/weapons/%s.png" % info.get("in_hand", id))
	sprite.centered = false
	sprite.offset = -Vector2(info.grip[0], info.grip[1])
	sprite.set_meta("grip", float(info.grip[0]))


func next_weapon() -> void:
	owned.sort()
	set_weapon(owned[(owned.find(weapon_index) + 1) % owned.size()])


func give_weapon(id: String, equip := true) -> void:
	for i in Game.weapons.size():
		if Game.weapons[i].id == id:
			if i not in owned:
				owned.append(i)
			if equip:
				set_weapon(i)


## The mana skill of the weapon in your hand. Only one at a time: the gauntlet works with weapons that have no skill of their own.
func ability_id() -> String:
	return weapon_data().get("ability", "fire" if has_gauntlet else "")


func ability_cost() -> float:
	return float(weapon_data().get("ability_mana", Game.ability.mana))


func weapon_data() -> Dictionary:
	return Game.weapons[weapon_index]


## Where he is drawn at this moment, between two steps.
func smooth_position() -> Vector2:
	if _step_from == Vector2.INF or _step_from.distance_to(global_position) > 40.0:
		return global_position
	return _step_from.lerp(global_position, Engine.get_physics_interpolation_fraction())


func _physics_process(delta: float) -> void:
	_step_from = global_position
	_invulnerable = maxf(0.0, _invulnerable - delta)
	_cooldown = maxf(0.0, _cooldown - delta)
	_queued_time -= delta
	if _queued_time <= 0.0:
		_queued = ""
	_flash = maxf(0.0, _flash - delta * 6.0)
	_knock = _knock.move_toward(Vector2.ZERO, 700.0 * delta)
	var wish := Vector2.ZERO
	if controls_enabled:
		wish = Input.get_vector("move_left", "move_right", "move_up", "move_down")
	match state:
		State.MOVE:
			_move_state(wish)
		State.ATTACK:
			velocity = wish * SPEED * (1.1 if _sprinting and _step < 2 else 0.35)
			if _blow() != "" and _step >= 3:
				velocity = Vector2.ZERO
			elif _step in [1, 2]:
				velocity += facing_vector() * float(LUNGE.get(_blow(), 0.0)) * (1.0 + 0.9 * _charge)
			elif _charging:
				velocity = wish * SPEED * 0.28
				if wish.length() > 0.2:
					aim = wish.normalized()
					_face(aim)
				_aim_with_mouse(MOUSE_BUTTON_LEFT)
			_attack_state(delta)
		State.CAST:
			velocity = Vector2.ZERO
			_cast_state(delta)
		State.HURT:
			velocity = Vector2.ZERO
			_time -= delta
			if _time <= 0.0:
				state = State.MOVE
		State.DOWN:
			velocity = Vector2.ZERO
			_time += delta
			visual.frame = 0 if _time < 0.14 else 1 if _time < 0.3 else 2 + int(fmod(_time, 1.6) > 0.8)
	if in_lava:
		velocity *= LAVA_SPEED
	velocity += _knock
	move_and_slide()
	_feel_lava(delta)
	_update_visual(delta)


func _move_state(wish: Vector2) -> void:
	_sprinting = Input.is_action_pressed("sprint") and wish.length() > 0.2
	velocity = wish * (SPRINT_SPEED if _sprinting else SPEED)
	if wish.length() > 0.2:
		aim = wish.normalized()
		_face(aim)
		_play("run" if _sprinting else "walk")
		if _sprinting and not in_lava:
			_dust_time -= get_physics_process_delta_time()
			if _dust_time <= 0.0:
				_dust_time = 0.17
				Burst.spawn(get_parent(), position + Vector2(0, -1), Color("8d84a0"), 3, 22.0)
	else:
		_play("idle")
	if not controls_enabled:
		return
	var action := _queued
	_queued = ""
	match action:
		"attack":
			_aim_with_mouse(MOUSE_BUTTON_LEFT)
			_start_attack()
		"ability":
			_aim_with_mouse(MOUSE_BUTTON_RIGHT)
			_start_cast()
		"potion_health":
			drink("health")
		"potion_mana":
			drink("mana")
		"next_weapon":
			if owned.size() < 2:
				return
			next_weapon()
			Audio.play("ui_move")
			message.emit(weapon_data().name)


func _unhandled_input(event: InputEvent) -> void:
	for action: String in BUTTONS:
		if event.is_action_pressed(action):
			_queued = action
			_queued_time = BUFFER_TIME
			get_viewport().set_input_as_handled()
			return


func _aim_with_mouse(button: MouseButton) -> void:
	if Input.is_mouse_button_pressed(button):
		var to_mouse := get_global_mouse_position() - (global_position + Vector2(0, -26))
		if to_mouse.length() > 4.0:
			aim = to_mouse.normalized()
	_face(aim)


func _face(dir: Vector2) -> void:
	# a small bias keeps diagonals from flickering between two sprites
	if absf(dir.x) > absf(dir.y) * 0.95:
		facing = "right" if dir.x > 0.0 else "left"
	else:
		facing = "down" if dir.y > 0.0 else "up"


func facing_vector() -> Vector2:
	return {"right": Vector2.RIGHT, "left": Vector2.LEFT, "down": Vector2.DOWN, "up": Vector2.UP}[facing]


func _play(action: String) -> void:
	var anim := "%s_%s" % [action, facing]
	if visual.animation != StringName(anim) or not visual.is_playing():
		var keep := visual.frame if String(visual.animation).begins_with(action) else 0
		visual.play(anim)
		visual.frame = keep


func _hold(action: String, index: int) -> void:
	var anim := "%s_%s" % [action, facing]
	if visual.animation != StringName(anim):
		visual.animation = anim
	visual.stop()
	visual.frame = index


# --- sword ------------------------------------------------------------------

func _start_attack() -> void:
	state = State.ATTACK
	_step = 0
	_seen_step = -1
	_to_break = 0.0
	_held = 0.0
	_charge = 0.0
	_blows += 1
	if _blows == 7:
		message.emit("Hold %s or the mouse button to charge a blow" % Game.key_name("attack"))
	_charging = false
	_speed_scale = weapon_data().speed
	_time = _attack_times()[0] / _speed_scale
	_show_blow()


func _show_blow() -> void:
	if weapon_data().has("shoot"):
		_hold("cast", 1)
	elif _blow() == "":
		_hold("attack", mini(_step, 3))
	else:
		_hold("light" if _blow() in LIGHT else "heavy", 1 if _charging and _charge > 0.3 else PICTURE[mini(_step, 4)])


func _attack_state(delta: float) -> void:
	_time -= delta
	if _blow() != "" and _step == 4 and (_queued != "" or Input.get_vector("move_left", "move_right", "move_up", "move_down").length() > 0.2):
		_time = 0.0      # on his way back he listens again
	if _time > 0.0:
		return
	if _step == (1 if weapon_data().has("shoot") else 0) and _hold_on(delta):
		return
	_charging = false
	_step += 1
	if _step >= _attack_times().size():
		state = State.MOVE
		_play("idle")
		return
	_time += _attack_times()[_step] / _speed_scale
	_show_blow()
	if weapon_data().has("shoot"):
		if _step == 2:
			_shoot()
		return
	if _step == 1:
		Audio.play("swing" if _speed_scale > 0.8 else "charge", 0.1)
		_to_break = float(weapon_data().get("breaks", 0.0)) + 0.45 * _charge
		if _blow() in ["thrust", ""]:
			_to_break = 0.0
		if weapon_data().has("pull"):
			ChainThrow.spawn(self, float(weapon_data().reach) + 10.0 * _charge, deg_to_rad(weapon_data().arc), 1.0 if facing == "right" else -1.0)
		elif _blow() == "":
			_slash()
		elif _blow() != "thrust":
			_trail = SwingTrail.new()
			_trail.colors = SlashEffect.COLORS.get(weapon_data().get("look", "steel"), SlashEffect.COLORS.steel)
			_trail.width = 0.42 + 0.16 * _charge + (0.08 if _blow() not in LIGHT else 0.0)
			_trail.z_index = -1 if facing == "up" else 1
			get_parent().add_child(_trail)
	elif _step == 2 or (_step == 3 and weapon_data().has("off_hand")):
		if _step == 3:      # the second axe comes from the other side
			_slash(-1.0)
		elif _blow() == "thrust":
			_slash()
		elif _blow() != "" and (weapon_data().has("spark") or _charge > 0.5):
			WeaponSpark.spawn(get_parent(), position + _tip() * 0.8, _spark(), facing_vector().rotated(0.6) * (46.0 + 60.0 * _charge), 7 + roundi(10 * _charge), 16.0)
		_strike()


## The button is still down: he waits with the blow and gets stronger. False = strike now.
func _hold_on(delta: float) -> bool:
	if not controls_enabled or not Input.is_action_pressed("attack") or _held > CHARGE_TIME + CHARGE_KEEP:
		_charge = clampf((_held - CHARGE_FROM) / (CHARGE_TIME - CHARGE_FROM), 0.0, 1.0)
		return false
	var before := _held
	_held += delta
	_time = 0.0
	_charging = true
	if before < CHARGE_FROM and _held >= CHARGE_FROM:
		Audio.play("gather", 0.03)
		_blows = 99
	if before < CHARGE_TIME and _held >= CHARGE_TIME:
		Audio.play("ready", 0.0)
		shake(1.5)
		WeaponSpark.spawn(get_parent(), position + _tip() * 0.75, _spark(), Vector2(0, -30), 12, 12.0)
	_charge = clampf((_held - CHARGE_FROM) / (CHARGE_TIME - CHARGE_FROM), 0.0, 1.0)
	_show_blow()
	return true


## A full blow goes through the guard of the big ogres, with every weapon.
func is_full_blow() -> bool:
	return state == State.ATTACK and _charge >= 1.0


func _power() -> float:
	return 1.0 + CHARGE_MORE * _charge


func _spark() -> String:
	return weapon_data().get("spark", "spark")


## "" = the arms of the picture do the blow (a pair of axes, a bow).
func _blow() -> String:
	return weapon_data().get("blow", "")


func _twist() -> float:
	return TWIST[mini(_step, 4)] - (2.0 * _charge if _charging else 0.0) if state == State.ATTACK and _blow() != "" else 0.0


## The end of the weapon, from his feet.
func _tip() -> Vector2:
	var grip: Array = Game.weapon_sprites[weapon_data().id].grip
	return weapon.position + Vector2.UP.rotated(weapon.rotation) * float(grip[1])


## The weapon reaches the floor: pieces of it fly up.
func _hit_ground() -> void:
	var hard := _to_break
	_to_break = 0.0
	var tip := _tip()
	var at := Vector2(tip.x - signf(tip.x) * 4.0, 3.0)
	if facing == "down":
		at = Vector2(tip.x * 0.6, clampf(tip.y - 4.0, 16.0, 40.0))
	elif facing == "up":
		at = Vector2(tip.x * 0.6, clampf(tip.y * 0.7, -68.0, -48.0))
	var g := GroundBreak.hit(get_parent(), position + at, facing_vector(), hard)
	if hard >= 0.8:
		Audio.play("slam", 0.12)
		shake(2.0 + 1.6 * hard)
	elif g.kind != "water":
		Audio.play("dig", 0.2)
	if weapon_data().has("spark"):
		WeaponSpark.spawn(get_parent(), position + at + Vector2(0, -6), weapon_data().spark, Vector2(0, -46), roundi(8 * hard), 14.0)


func _attack_times() -> Array:
	return SHOOT_TIMES if weapon_data().has("shoot") else ATTACK_TIMES if _blow() == "" else LIGHT_TIMES if _blow() in LIGHT else HEAVY_TIMES


## An arrow where you look. Without a mouse it finds the enemy who is about in that direction.
func _shoot() -> void:
	var w := weapon_data()
	if not Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT):
		var best := 0.5
		var dir := aim
		for t: Node2D in get_tree().get_nodes_in_group("hittable"):
			var to := t.global_position - global_position
			var off := absf(aim.angle_to(to))
			if to.length() < 420.0 and off < best:
				best = off
				dir = to.normalized()
		aim = dir
		_face(aim)
	Audio.play("shoot", 0.12)
	var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
	p.setup(w.shoot, aim, float(w.shoot_speed), roundf(float(w.damage) * _power()), true)
	p.velocity *= 1.0 + 0.5 * _charge
	p.through = _charge >= 1.0
	p.position = position + aim * 14.0
	get_parent().add_child(p)
	Burst.spawn(get_parent(), position + Vector2(0, -24) + aim * 16.0, Color("cfc4d6"), 6, 34.0)
	_knock = -aim * 46.0


func _slash(turn := 1.0) -> void:
	var w := weapon_data()
	var fx := SlashEffect.new()
	fx.setup(facing_vector().angle(), deg_to_rad(w.arc), float(w.reach) + 10.0 * _charge, (1.0 if facing == "right" else -1.0) * turn, w.get("look", "steel"))
	fx.thick = float(w.get("thick", 7.0)) + 5.0 * _charge
	fx.thrust = _blow() == "thrust"
	fx.life = SlashEffect.LIFE * (1.0 if _speed_scale > 0.75 else 1.35) * (1.0 + 0.4 * _charge)
	fx.position = position + Vector2(0, -32 if fx.thrust and facing in ["left", "right"] else -24) + facing_vector() * 4.0
	fx.z_index = -1 if facing == "up" else 1
	get_parent().add_child(fx)
	if w.has("spark") or _charge > 0.5:
		WeaponSpark.spawn(get_parent(), fx.position + facing_vector() * float(w.reach) * 0.6, _spark(), facing_vector().rotated(0.6 * turn) * (46.0 + 60.0 * _charge), 7 + roundi(10 * _charge), 16.0)


func _strike() -> void:
	var data := weapon_data()
	var dir := facing_vector()
	var landed := false
	for target in get_tree().get_nodes_in_group("hittable"):
		var to: Vector2 = target.global_position - global_position
		var dist := maxf(0.0, to.length() - float(target.radius))
		if dist > float(data.reach) + 10.0 * _charge:
			continue
		if to.length() > float(target.radius) + 8.0 and absf(rad_to_deg(dir.angle_to(to))) > data.arc * 0.5 + rad_to_deg(asin(clampf(target.radius / maxf(to.length(), 1.0), 0.0, 1.0))):
			continue
		var push := to.normalized() * float(data.knockback) * (1.0 + 0.6 * _charge)
		if data.has("pull") and target is Enemy and target.radius < 18.0:      # the hook brings the small ones to you
			push = -to.normalized() * sqrt(1200.0 * clampf(to.length() - 36.0, 0.0, 70.0))
		if target.take_hit(roundf(float(data.damage) * _power()), push):
			landed = true
			WeaponSpark.spawn(get_parent(), target.position - to.normalized() * float(target.radius) * 0.6 + Vector2(0, -20), "spark", to.normalized() * 95.0, 5 + int(data.damage) / 6, 4.0)
	if landed:
		if data.has("mana_on_hit"):
			mana = minf(MAX_MANA, mana + float(data.mana_on_hit))
			stats_changed.emit()
		Audio.play("hit" if data.damage < 20 else "hit_heavy")
		shake(2.0 + 2.0 * _charge)
		if float(data.damage) * _power() >= 20.0:      # a heavy weapon sticks for a moment
			_time += 0.035


# --- fire gauntlet ----------------------------------------------------------

func _start_cast() -> void:
	if _cooldown > 0.0:
		return
	if ability_id() == "":
		return
	if mana < ability_cost():
		Audio.play("deny")
		message.emit("Not enough mana")
		return
	mana -= ability_cost()
	stats_changed.emit()
	state = State.CAST
	_step = 0
	if ability_id() in ["open_ground", "seal", "lily_light"]:      # 60 mana: nobody knocks it out of your hands
		_invulnerable = maxf(_invulnerable, 0.8)
	_time = CAST_TIMES[0]
	_hold("cast", 0)


func _cast_state(delta: float) -> void:
	_time -= delta
	if _time > 0.0:
		return
	_step += 1
	if _step >= CAST_TIMES.size():
		state = State.MOVE
		_cooldown = weapon_data().get("ability_wait", Game.ability.cooldown)
		_play("idle")
		return
	_time += CAST_TIMES[_step]
	_hold("cast", _step)
	if _step == 1 and ability_id() == "vines":
		var w := weapon_data()
		Audio.play("slam")
		shake(5.0)
		Vines.splash(get_parent(), position + aim * 34.0, aim, w.vine_reach, w.vine_damage, true)
	elif _step == 1 and ability_id() == "black_hole":
		shake(3.0)
		BlackHole.throw(get_parent(), position + aim * 18.0, aim, weapon_data())
	elif _step == 1 and ability_id() == "open_ground":
		shake(6.0)
		OpenGround.open(get_parent(), position, weapon_data())
	elif _step == 1 and ability_id() == "seal":
		shake(8.0)
		WaxSeal.press(get_parent(), position + Vector2(aim.x * 30.0, aim.y * 22.0), weapon_data())
	elif _step == 1 and ability_id() == "lily_light":
		shake(2.0)
		LilyLight.shine(get_parent(), position, weapon_data())
	elif _step == 1 and ability_id() == "spikes":
		Audio.play("slam")
		shake(3.0)
		StoneSpikes.cast(get_parent(), position + aim * 10.0, aim, weapon_data().get("spikes", 5), weapon_data().get("spike_damage", 18.0), true)
	elif _step == 1 and ability_id() == "lava":
		Audio.play("slam")
		shake(3.0)
		LavaStream.cast(get_parent(), position + aim * 26.0, aim, weapon_data().stream_reach, weapon_data().stream_damage, true)
	elif _step == 1 and ability_id() == "water":
		Audio.play("slam", 0.1)
		shake(3.0)
		LavaStream.water(get_parent(), position + aim * 26.0, aim, weapon_data().stream_reach, weapon_data().stream_damage)
	elif _step == 1 and ability_id() == "souls":
		Audio.play("souls")
		shake(2.0)
		LostSoul.call_up(get_parent(), position, int(weapon_data().soul_count), float(weapon_data().soul_damage))
	elif _step == 1:
		Audio.play("fire")
		var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
		p.setup("fire", aim, Game.ability.speed, Game.ability.damage, true)
		p.position = position + aim * 12.0
		get_parent().add_child(p)


# --- damage, potions --------------------------------------------------------

func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if state == State.DOWN or _invulnerable > 0.0:
		return false
	if weapon_data().get("shield", false) and state == State.MOVE and velocity.length() < 8.0 and knock.length() > 1.0 and knock.normalized().dot(facing_vector()) < -0.35:
		_block(knock)      # he stands still and looks at it: the shield stops it
		return true
	health = maxf(0.0, health - amount)
	_invulnerable = safe_time
	_flash = 1.0
	_knock = knock
	shake(4.0)
	Popup2D.spawn(get_parent(), position + Vector2(0, -60), str(roundi(amount)), Color("ff8a8a"))
	if health <= 0.0:
		state = State.DOWN
		_time = 0.0
		_hold("down", 0)
		Audio.play("incapacitated")
		incapacitated.emit()
	else:
		state = State.HURT
		_time = 0.22
		_hold("hurt", 0)
		Audio.play("hurt")
	stats_changed.emit()
	return true


func _block(knock: Vector2) -> void:
	_invulnerable = safe_time * 0.7
	_knock = knock * 0.35
	shake(2.0)
	Audio.play("hit_heavy", 0.12)
	WeaponSpark.spawn(get_parent(), position + facing_vector() * 14.0 + Vector2(0, -24), "spark", facing_vector() * 60.0, 12, 8.0)
	Popup2D.spawn(get_parent(), position + Vector2(0, -60), "Blocked", Color("d8e2f2"))


func drink(kind: String) -> void:
	var is_health := kind == "health"
	var count := potions_health if is_health else potions_mana
	if count <= 0:
		Audio.play("deny")
		message.emit("No %s potions left" % ("healing" if is_health else "mana"))
		return
	if (health >= MAX_HEALTH) if is_health else (mana >= MAX_MANA):
		Audio.play("deny")
		message.emit("%s is already full" % ("Health" if is_health else "Mana"))
		return
	if is_health:
		potions_health -= 1
		health = minf(MAX_HEALTH, health + heal_amount)
	else:
		potions_mana -= 1
		mana = minf(MAX_MANA, mana + MANA_AMOUNT)
	Audio.play("heal" if is_health else "mana", 0.0)
	Popup2D.spawn(get_parent(), position + Vector2(0, -60), "+%d" % (heal_amount if is_health else MANA_AMOUNT), Color("e08a96") if is_health else Color("8fd0dc"))
	Burst.spawn(get_parent(), position + Vector2(0, -24), Color("d8707e") if is_health else Color("7cc0d0"), 14, 40.0, true)
	stats_changed.emit()


func restore_all() -> void:
	health = MAX_HEALTH
	mana = MAX_MANA
	potions_health = maxi(potions_health, 3)
	potions_mana = maxi(potions_mana, 3)
	stats_changed.emit()


func rise() -> void:
	restore_all()
	state = State.MOVE
	_invulnerable = 1.0
	_knock = Vector2.ZERO
	_play("idle")


func shake(strength: float) -> void:
	if Settings.screen_shake:
		_shake = maxf(_shake, strength)


# --- drawing ----------------------------------------------------------------

## Greatswords are always in both hands. The heavy ones with a long shaft too, as soon as he sprints.
func _two_hands() -> bool:
	if int(weapon_data().get("hands", 1)) == 2:
		return true
	return weapon_data().get("stance", "") == "haft" and ((_sprinting and state == State.MOVE) or state == State.ATTACK)


## A greatsword goes on the shoulder when he runs.
func _carries() -> bool:
	return int(weapon_data().get("hands", 1)) == 2 and _sprinting and state == State.MOVE


## The arms hold on to the weapon instead of swinging along with the body.
func _arms_on_weapon() -> bool:
	if state == State.DOWN or not weapon.visible:
		return false
	return _two_hands() or (state == State.ATTACK and _blow() != "") or (_sprinting and state == State.MOVE and facing in ["left", "right"])


func _change_sheet(free: bool) -> void:
	if free == _free:
		return
	_free = free
	var now := visual.animation
	var at := visual.frame
	var part := visual.frame_progress
	var runs := visual.is_playing()
	visual.sprite_frames = _no_arms if free else _with_arms
	if runs:
		visual.play(now)
	else:
		visual.animation = now
	visual.set_frame_and_progress(at, part)


func _update_visual(delta: float) -> void:
	_shake = maxf(0.0, _shake - delta * 18.0)
	camera.offset = Vector2(randf_range(-_shake, _shake), randf_range(-_shake, _shake)).round()
	visual.set_flash(_flash)
	(visual.material as ShaderMaterial).set_shader_parameter("sunk", sunk)
	visual.modulate.a = 0.45 if _invulnerable > 0.0 and state != State.DOWN and fmod(_invulnerable, 0.16) > 0.08 else 1.0
	var side := facing in ["left", "right"]
	var mirror := facing == "left"
	var hand := visual.hand("N" if side else ("L" if facing == "down" else "R"))
	weapon.visible = state != State.DOWN and (state != State.CAST or ability_id() in ["spikes", "vines", "souls", "black_hole", "lava", "water"]) and not hand.is_empty()
	_change_sheet(_arms_on_weapon())
	_back_arms.clear()
	_front_arms.clear()
	_far_fingers.clear()
	if weapon.visible:
		var key := "right" if side else facing
		var stance: String = weapon_data().get("stance", "ready")
		var rest: float = STANCE[stance][key]
		if _free:
			var row: Array = CARRY[key] if _carries() else HOLD[key].get({State.MOVE: "run" if _sprinting else "walk" if velocity.length() > 20.0 else "idle"}.get(state, "hurt"), HOLD[key].idle)
			rest = row[1]
			if _carries():
				rest += [0.0, 3.0, 5.0, 2.0, 0.0, 3.0, 5.0, 2.0][visual.frame % 8] * (-1.0 if key == "down" else 1.0)
			elif _sprinting and state == State.MOVE and stance == "bow":
				rest = -72.0
			elif _sprinting and state == State.MOVE:
				rest += [0.0, 2.0, 3.0, 1.0, 0.0, 2.0, 3.0, 1.0][visual.frame % 8]
		if state == State.ATTACK:
			if _free:
				var goal: float = _goal(key)
				if _blade_side != key or _step == 0:
					_blade = goal + wrapf(_blade - goal, -180.0, 180.0)
				_blade = move_toward(_blade, goal, maxf(500.0, _turn) * delta)
				if _step == 0:
					_turn = 700.0
				if _to_break > 0.0 and _step >= 2 and absf(_blade - goal) < 8.0:
					_hit_ground.call_deferred()
			else:
				_blade = BLADE[key][mini(_step, 3)]
		elif state == State.CAST and ability_id() == "black_hole":      # the point says where it flies
			_blade = {"right": 6.0, "down": 82.0, "up": -82.0}[key] if _step > 0 else rest
		elif state == State.CAST:      # stone sword is driven into the ground
			_blade = 90.0 if _step > 0 else -90.0
		elif _blade_side != key or state == State.HURT:
			_blade = rest
		else:
			_blade = _turn_blade(rest, (LIFT if _free and _two_hands() else BLADE_RETURN) * delta, side)
		_blade_side = key
		var deg := _blade
		if mirror:
			deg = 180.0 - deg
		weapon.position = hand.pos
		weapon.rotation = deg_to_rad(deg + 90.0)
		if _free:
			_take_hold(key, mirror, delta)
		if state == State.ATTACK and weapon_data().has("shoot"):
			weapon.rotation = aim.angle() + (PI if mirror else 0.0)
			_blade = rest
		_extra.queue_redraw()
		_glow()
		_turn_edge(weapon, weapon_data().id, float(Game.weapon_sprites[weapon_data().id].grip[0]), mirror if side else not weapon_data().has("shoot"))
	var off := visual.hand("N" if side else ("R" if facing == "down" else "L"))
	off_hand.visible = weapon.visible and off_hand.get_meta("used", false) and (side or not off.is_empty())
	_far_arm.visible = (off_hand.visible and side) or _free
	_far_arm.position = Vector2.ZERO
	if _free:
		_far_arm.scale.x = 1.0
		_far_arm.queue_redraw()
	if off_hand.visible:
		var d2: float
		if side:
			# the second weapon has its own arm on the far side: further forward, a little darker, one beat later in a blow
			var lift := FAR_REST
			d2 = _blade - 60.0      # one axe low, one high
			if state == State.ATTACK:
				lift = FAR_ATTACK[mini(_step, 3)]
				d2 = BLADE.right[clampi(_step - 1, 0, 3)]
			elif _sprinting and state == State.MOVE:
				d2 = _blade
				lift = -float(hand.angle) * (-0.8 if mirror else 0.8)
			_far_deg = lift
			var reach := FAR_SHOULDER + Vector2(sin(deg_to_rad(lift)), cos(deg_to_rad(lift))) * FAR_LENGTH
			off_hand.position = (Vector2(-reach.x, reach.y) if mirror else reach) + _far_shift(mirror)
			if _free:
				var from := _far_shoulder(mirror)
				off_hand.position = from + Vector2(-14 if mirror else 14, 9)
				d2 = -22.0
				_back_arms.append([from, off_hand.position, -1.0 if mirror else 1.0, true])
			else:
				_far_arm.position = _far_shift(mirror)
				_far_arm.scale.x = -1.0 if mirror else 1.0
			_far_arm.queue_redraw()
		else:
			d2 = BLADE[facing][clampi(_step - 1, 0, 3)] if state == State.ATTACK else _blade
			d2 = 180.0 - d2          # the second axe crosses from the other side
			off_hand.position = off.pos
		off_hand.modulate = FAR_SHADE if side else Color.WHITE
		off_hand.rotation = deg_to_rad((180.0 - d2 if mirror else d2) + 90.0)
		_turn_edge(off_hand, weapon_data().off_hand, off_hand.get_meta("grip"), side and mirror)
		if weapon_data().has("shield"):
			off_hand.rotation = 0.0
	# from the side the weapon is in the hand on our side, so it is in front of the body; the fingers close over the grip
	_fist.visible = weapon.visible and (side or _free)
	_near_arm.visible = _fist.visible and _free
	_near_arm.queue_redraw()
	if _fist.visible:
		_fist_at = hand.pos if side else Vector2.ZERO
		_fist.queue_redraw()
	# back to front. Fixed places: moving things relative to each other made them change place every frame
	var order: Array = [off_hand, _far_arm, visual, _near_arm, weapon, _fist, gauntlet] if side else [weapon, _far_arm, visual, _near_arm, _fist, off_hand, gauntlet]
	if _free and facing == "down":      # both hands in front of the body
		order = [_far_arm, visual, _near_arm, weapon, _fist, off_hand, gauntlet]
	for i in order.size():
		move_child(order[i], i)
	# fully charged it is hard to keep it up there
	var tremble := signf(sin(_held * 60.0)) * 0.5 + 0.5 if _charging and _charge >= 1.0 else 0.0
	visual.position.x = tremble
	_fist.position.x = tremble
	_near_arm.position.x = tremble
	for n: Node2D in [weapon, _far_arm, off_hand]:
		n.position.x += tremble
	if _trail != null and is_instance_valid(_trail) and state == State.ATTACK and _step in [1, 2, 3] and _blade != _last_blade:
		_trail.add(position + weapon.position, weapon.rotation - PI / 2.0, float(Game.weapon_sprites[weapon_data().id].grip[1]) * (1.0 + 0.12 * _charge))
	_last_blade = _blade
	gauntlet.visible = has_gauntlet and ability_id() == "fire" and not off_hand.visible and not off.is_empty() and (state == State.CAST or not side) and state != State.DOWN
	if gauntlet.visible:
		gauntlet.position = off.pos
		gauntlet.rotation = deg_to_rad(180.0 - off.angle)
		gauntlet.flip_h = mirror
	for part: Node2D in [weapon, off_hand, gauntlet]:      # whole pixels, or they shake against his hand while he runs
		part.position = part.position.round()
	if sunk > 22.0:      # he goes under
		for part: Node2D in [weapon, off_hand, gauntlet, _far_arm, _near_arm, _fist]:
			part.hide()


## While he charges the weapon lights up, and small things come to it.
func _glow() -> void:
	_gather.visible = _charging and _charge > 0.0
	_gather.queue_redraw()
	_shine.visible = _charge > 0.0 and state == State.ATTACK
	if _shine.visible:
		_shine.texture = weapon.texture
		_shine.flip_h = weapon.flip_h
		_shine.offset = weapon.offset
		var c: Color = SlashEffect.COLORS.get(weapon_data().get("look", "steel"), SlashEffect.COLORS.steel)[1]
		var strong := 0.55 * _charge
		if _charge >= 1.0 and _charging:
			strong = 0.62 + 0.3 * sin(_held * 24.0)
			strong = maxf(strong, 1.6 - (_held - CHARGE_TIME) * 8.0)      # one flash: now it is full
		_shine.modulate = Color(c.r * strong, c.g * strong, c.b * strong)


func _draw_gather() -> void:
	var cs: Array = SlashEffect.COLORS.get(weapon_data().get("look", "steel"), SlashEffect.COLORS.steel)
	var to := _tip().lerp(weapon.position, 0.35)
	for i in 14:
		var t := fmod(_held * 1.7 + i * 0.137, 1.0)
		var a := i * 2.4 + floorf(_held * 1.7 + i * 0.137) * 1.3
		var far := (1.0 - t * t) * (30.0 + 9.0 * (i % 3))
		var p := (to + Vector2(cos(a), sin(a) * 0.8) * far).round()
		_gather.draw_rect(Rect2(p, Vector2.ONE * (2.0 if i % 3 == 0 and t > 0.4 else 1.0)), Color(cs[0] if i % 2 else cs[1], minf(1.0, t * 1.6) * minf(1.0, _charge * 3.0)))
	# the ground feels it: a ring closes around his feet, dust goes up
	var r := lerpf(26.0, 12.0, _charge) + (sin(_held * 20.0) if _charge >= 1.0 else 0.0)
	PixelShapes.ring(_gather, Vector2(0, -1), r, Color(cs[1], 0.25 + 0.45 * _charge))
	for i in roundi(6 * _charge):
		var t := fmod(_held * 1.4 + i * 0.21, 1.0)
		_gather.draw_rect(Rect2(Vector2(sin(i * 2.1) * 16.0, -t * 16.0 + cos(i * 1.7) * 4.0).round(), Vector2.ONE), Color(0.8, 0.75, 0.84, 0.8 * (1.0 - t)))


## Where the weapon points in this moment of the blow. On a new moment it also gets the speed to be there in time.
func _goal(key: String) -> float:
	var row: Array = BLOWS[_blow()][key][0]
	var goal: float = row[mini(_step, 4)]
	if _charging:
		goal = lerpf(row[0], row[5], smoothstep(0.0, 1.0, _charge))
	elif goal == FLOOR:
		var long := float(Game.weapon_sprites[weapon_data().id].grip[1])
		goal = rad_to_deg(asin(clampf((3.0 - weapon.position.y) / long, -0.2, 0.92)))
	if _step != _seen_step:
		_seen_step = _step
		_turn = absf(goal - _blade) / maxf(0.02, float(_attack_times()[mini(_step, 4)]) / _speed_scale * (0.85 if _step in [1, 2] else 0.6))
	return goal


## From the side it always goes over his head, never through the ground.
func _turn_blade(goal: float, step: float, side: bool) -> float:
	if side:
		return move_toward(wrapf(_blade, -180.0, 180.0), goal, step)
	return rad_to_deg(rotate_toward(deg_to_rad(_blade), deg_to_rad(goal), deg_to_rad(step)))


## The sharp side goes first in a blow. `flip` is for a picture with the edge on its right; EDGE_LEFT lists the others.
func _turn_edge(sprite: Sprite2D, id: String, grip: float, flip: bool) -> void:
	sprite.flip_h = flip != (id in EDGE_LEFT)
	sprite.offset.x = -(sprite.texture.get_width() - grip) if sprite.flip_h else -grip


## The far arm goes along with the body: a pixel down while breathing and walking, back when he is hit.
func _far_shift(mirror: bool) -> Vector2:
	if state == State.HURT:
		return Vector2(6.0 if mirror else -6.0, 1)
	return Vector2(0, 1) if state == State.MOVE and visual.frame in [1, 2] and not _sprinting else Vector2.ZERO


## The same pixels of the body once more: only the hand.
func _draw_fist() -> void:
	if _free:
		for at: Vector2 in _far_fingers:
			_draw_fingers(at, FAR_SHADE.lightened(0.45))
		for a: Array in _front_arms:
			_draw_fingers(a[1], Color.WHITE)
		return
	var picture := visual.sprite_frames.get_frame_texture(visual.animation, visual.frame)
	var at := _fist_at.round() - Vector2(3, 3)
	for part: Rect2 in [Rect2(1, 0, 4, 6), Rect2(0, 1, 6, 4)]:
		_fist.draw_texture_rect_region(picture, Rect2(at + part.position, part.size), Rect2(at + visual.foot + part.position, part.size))


func _draw_near_arm() -> void:
	if _free:
		for a: Array in _front_arms:
			_draw_arm(_near_arm, a)


## Four fingers closed around the handle.
func _draw_fingers(at: Vector2, shade: Color) -> void:
	var p := at.round() - Vector2(1, 1)
	for y in 3:
		for x in 4:
			if (x == 0 or x == 3) and y == 0:
				continue
			_fist.draw_rect(Rect2(p + Vector2(x - 1, y), Vector2.ONE), _arm.get_pixel(18, [1, 3, 5][y] if x % 2 else [0, 2, 4][y]) * shade)


## In the space of the weapon: the hand is at 0, 0.
func _draw_extra() -> void:
	var w := weapon_data()
	var flip := -1.0 if weapon.flip_h else 1.0
	if w.has("shoot"):
		var pull := 0.0
		if state == State.ATTACK:
			pull = [0.0, 1.0, 0.0, 0.0][mini(_step, 3)] * clampf(1.0 - (_time - 0.05) / 0.15, 0.15, 1.0)
		var a := Vector2(-4.5 * flip, -19)
		var b := Vector2(-4.5 * flip, 18)
		var m := Vector2((-4.5 - 9.0 * pull) * flip, 0)
		_extra.draw_line(a, m, Color("d9cfe6"), 1.0)
		_extra.draw_line(m, b, Color("d9cfe6"), 1.0)
		if pull > 0.0:
			_extra.draw_rect(Rect2(m + Vector2(0 if flip > 0.0 else -20, -1), Vector2(20, 1)), Color("c6886b"))
			_extra.draw_rect(Rect2(m + Vector2(19 if flip > 0.0 else -22, -2), Vector2(3, 3)), Color("f3e9ea"))
			_extra.draw_rect(Rect2(m - Vector2(2, 2), Vector2(4, 4)), Color("dcb4a0"))
	elif w.has("orbit"):
		_clock += 1.0 / 60.0
		var c := Vector2(0, -30)
		for i in 20:
			var t := _clock * 2.6 - i * 0.16
			var p := c + Vector2(cos(t) * 13.0, sin(t) * 3.0 - cos(t) * 5.0)
			if sin(t) < 0.0 and absf(cos(t)) < 0.6:      # behind the blade
				continue
			_extra.draw_rect(Rect2(p.round(), Vector2(2, 2) if i == 0 else Vector2.ONE), Color(0.86, 0.7, 1.0, 1.0 - i * 0.045))
		for i in 3:
			var t := -_clock * (0.7 + i * 0.2) + i * 2.1
			_extra.draw_rect(Rect2((c + Vector2(cos(t) * (12.0 + i), sin(t) * 14.0 + 4.0)).round(), Vector2(2, 2) if i else Vector2(3, 3)), Color(0.45, 0.3, 0.7))


func _far_shoulder(mirror: bool) -> Vector2:
	var s: Array = _shoulders[String(visual.animation)][visual.frame].Ns
	return Vector2(s[0] + (-4.0 if mirror else 4.0), s[1] + 1.0) - Vector2(_twist() * (-0.7 if mirror else 0.7), 0)


## Puts the weapon where the hands are, and tells the arms where to go.
func _take_hold(key: String, mirror: bool, delta: float) -> void:
	var here: Dictionary = _shoulders[String(visual.animation)][visual.frame]
	var side := key == "right"
	var way := -1.0 if mirror else 1.0
	var base := Vector2(here.Ns[0], here.Ns[1]) + Vector2(_twist() * way, 0) if side else (Vector2(here.Ls[0], here.Ls[1]) + Vector2(here.Rs[0], here.Rs[1])) / 2.0
	var want: Vector2
	match state:
		State.ATTACK:
			var hands: Array = BLOWS[_blow()][key][1]
			want = hands[mini(_step, 4)]
			if _charging:
				want = (hands[0] as Vector2).lerp(hands[5], smoothstep(0.0, 1.0, _charge))
		State.CAST:
			want = HOLD[key].cast[mini(_step, 2)]
		State.HURT:
			want = HOLD[key].hurt[0]
		_:
			want = CARRY[key][0] if _carries() else HOLD[key]["run" if _sprinting else "walk" if velocity.length() > 20.0 else "idle"][0]
			if velocity.length() > 20.0:
				want.y += [0.0, 1.0, 1.0, 0.0][visual.frame % 4]
	want = Vector2(want.x * way, want.y)
	_grip = want if state not in [State.MOVE, State.ATTACK] or _grip.distance_to(want) > 40.0 else _grip.move_toward(want, (620.0 if state == State.ATTACK else 90.0) * delta)
	var upper := base + _grip
	var info: Dictionary = Game.weapon_sprites[weapon_data().id]
	var g: float = info.grip[1]
	var hands: Array = info.get("hands", [g - 5.0, g + 5.0] if _two_hands() else [g, g])
	var down_the_handle := Vector2.DOWN.rotated(weapon.rotation)
	weapon.position = upper - down_the_handle * (float(hands[0]) - g)
	var lower := upper + down_the_handle * (float(hands[1]) - float(hands[0]))
	if side:
		var up := _grip.y < -8.0      # the elbow hangs down and to the back, only with the weapon over his head it points forward
		_front_arms.append([base, upper, way if up or _grip.x * way > 0.0 else -way, false])
		if _two_hands():
			_back_arms.append([_far_shoulder(mirror), lower, way, true])
			_far_fingers.append(lower)
		elif not off_hand.get_meta("used", false) and state == State.ATTACK:      # the empty hand keeps the balance
			var free_hand: Vector2 = [Vector2(7, 8), Vector2(2, 11), Vector2(-7, 9), Vector2(-8, 8), Vector2(-2, 11)][mini(_step, 4)]
			_back_arms.append([_far_shoulder(mirror), _far_shoulder(mirror) + Vector2(free_hand.x * way, free_hand.y), way, true])
		return
	var l := Vector2(here.Ls[0], here.Ls[1])
	var r := Vector2(here.Rs[0], here.Rs[1])
	if l.x > r.x:
		var swap := l
		l = r
		r = swap
	var arms := [[l, upper if upper.x <= lower.x else lower, 1.0, false], [r, lower if upper.x <= lower.x else upper, -1.0, false]]
	if not _two_hands():      # his right hand holds it: on the left when you see his face
		var beat := sin(visual.frame % 8 / 8.0 * TAU) * 3.0 if state == State.MOVE else 0.0
		if key == "down":
			arms = [[l, upper, 1.0, false], [r, r + Vector2(4, 12.0 + beat), -1.0, false]]
		else:
			arms = [[l, l + Vector2(-4, 12.0 + beat), 1.0, false], [r, upper, -1.0, false]]
	if key == "up":      # from behind you only see the elbows
		_back_arms = arms
	else:
		_front_arms = arms


## Shoulder, elbow, hand: a round sleeve that gets narrower, a bracer, a fist. Pixel by pixel, so it never warps however he holds it;
## the light comes from above. The colours are those of the small picture arm.png of his clothes.
func _draw_arm(on: Node2D, a: Array) -> void:
	var from := (a[0] as Vector2).round()
	var to := (a[1] as Vector2).round()
	var d := to - from
	var part := maxf(ARM, d.length() / 2.0 + 0.05)
	var bend := sqrt(maxf(0.0, part * part - d.length_squared() / 4.0))
	var elbow := (from + d / 2.0 + d.normalized().orthogonal() * bend * float(a[2]) * -1.0).round()
	var box := Rect2(from, Vector2.ZERO).expand(elbow).expand(to).grow(3.0)
	var upper := elbow - from
	var lower := to - elbow
	var front := -1.0 if facing == "left" else 1.0
	var wrist := 1.0 - 3.2 / maxf(4.0, lower.length())
	for y in range(int(box.position.y), int(box.end.y) + 1):
		for x in range(int(box.position.x), int(box.end.x) + 1):
			var p := Vector2(x, y)
			var t := clampf((p - from).dot(upper) / maxf(1.0, upper.length_squared()), 0.0, 1.0)
			var off := p - from - upper * t
			var wide := lerpf(2.75, 2.3, t)
			var u := clampf((p - elbow).dot(lower) / maxf(1.0, lower.length_squared()), 0.0, 1.0)
			var off2 := p - elbow - lower * u
			var wide2 := 1.95 if u > wrist else lerpf(2.25, 1.75, u)
			var in_lower := off2.length() <= wide2
			if off.length() > wide and not in_lower:
				continue
			var column := t * 9.99
			if in_lower and (off.length() > wide or u > 0.22):      # the forearm lies over the sleeve
				off = off2
				wide = wide2
				column = 17.0 + (u - wrist) / (1.0 - wrist) * 2.99 if u > wrist else 10.0 + u / wrist * 6.99
			var high := (off.y * 0.8 - off.x * 0.55 * front) / wide      # light from above and before him
			var c := _arm.get_pixel(int(column), clampi(int((high * 0.5 + 0.5) * 7.0), 0, 6))
			on.draw_rect(Rect2(p, Vector2.ONE), Color(c * FAR_SHADE if a[3] else c, 1.0))


func _draw_far_arm() -> void:
	if _free:
		for a: Array in _back_arms:
			_draw_arm(_far_arm, a)
		return
	var way := Vector2(sin(deg_to_rad(_far_deg)), cos(deg_to_rad(_far_deg)))
	for i in int(FAR_LENGTH) + 2:
		var at := (FAR_SHOULDER + way * float(i)).round()
		var c := Color(_arm.get_pixel(5 if i < 6 else 13 if i < 13 else 18, 3) * FAR_SHADE, 1.0)
		_far_arm.draw_rect(Rect2(at - Vector2(1, 1), Vector2(3, 3)), c)


func _draw() -> void:
	if sunk > 2.0:      # rings around his knees
		for i in 3:
			var k := fmod(Time.get_ticks_msec() / 900.0 + i / 3.0, 1.0)
			PixelShapes.ring(self, Vector2(0, -minf(sunk, LAVA_DEEP)), 9.0 + k * 13.0, Color(1.0, 0.9, 0.5, (1.0 - k) * 0.8), 2.0)
		PixelShapes.disc(self, Vector2(0, -minf(sunk, LAVA_DEEP)), 11.0, Color(1.0, 0.72, 0.3, 0.85))
		return
	if sunk < 8.0:
		PixelShapes.shadow(self, Vector2(0, -1), 11.0)
