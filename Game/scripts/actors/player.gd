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
const CAST_TIMES := [0.10, 0.12, 0.10]
const INVULNERABLE_TIME := 0.8
## A press made just before the player is free to act still counts.
const BUFFER_TIME := 0.2
const BUTTONS := ["attack", "ability", "potion_health", "potion_mana", "next_weapon"]
## Direction the blade points on each attack frame (degrees, 0 = right, 90 = down). Left mirrors right.
const BLADE := {
	"right": [-128.0, -52.0, 24.0, 58.0],
	"down": [206.0, 150.0, 74.0, 28.0],
	"up": [8.0, -52.0, -112.0, -166.0],
}
## How a weapon is carried when nobody is hit: light ones ready in front, heavy ones over the shoulder ("stance" in weapons.json).
const STANCE := {
	"ready": {"right": -56.0, "down": -122.0, "up": -58.0},
	"pair": {"right": -16.0, "down": -122.0, "up": -58.0},
	"shoulder": {"right": -130.0, "down": -106.0, "up": -74.0},
	"haft": {"right": -148.0, "down": -106.0, "up": -74.0},
}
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

var _time := 0.0
var _step := 0
var _speed_scale := 1.0
var _invulnerable := 0.0
var _cooldown := 0.0
var _knock := Vector2.ZERO
var _shake := 0.0
var _blade := 0.0            # where the blade points now, before mirroring
var _blade_side := ""
var _far_arm := Node2D.new()     # the arm behind the body, only seen when it holds a second weapon
var _far_deg := 0.0
var _fist := Node2D.new()        # the hand around the grip, over a weapon that is held in front of the body
var _fist_at := Vector2.ZERO
var _flash := 0.0
var _queued := ""
var _sprinting := false
var _dust_time := 0.0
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
	_fist.draw.connect(_draw_fist)
	add_child(_fist)
	set_weapon(weapon_index)
	_play("idle")


func set_weapon(index: int) -> void:
	weapon_index = wrapi(index, 0, Game.weapons.size())
	_dress(weapon, Game.weapons[weapon_index].id)
	var second: String = Game.weapons[weapon_index].get("off_hand", "")
	off_hand.set_meta("used", second != "")
	if second != "":
		_dress(off_hand, second)
	stats_changed.emit()


func set_outfit(id: String) -> void:
	outfit = id
	var now := visual.animation
	var at := visual.frame
	visual.setup("res://assets/characters/%s" % Game.outfit(id).folder, "player")
	if visual.sprite_frames.has_animation(now):
		visual.play(now)
		visual.frame = at


func _dress(sprite: Sprite2D, id: String) -> void:
	var info: Dictionary = Game.weapon_sprites[id]
	sprite.texture = load("res://assets/weapons/%s.png" % id)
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


func _physics_process(delta: float) -> void:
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
	velocity += _knock
	move_and_slide()
	_update_visual(delta)


func _move_state(wish: Vector2) -> void:
	_sprinting = Input.is_action_pressed("sprint") and wish.length() > 0.2
	velocity = wish * (SPRINT_SPEED if _sprinting else SPEED)
	if wish.length() > 0.2:
		aim = wish.normalized()
		_face(aim)
		_play("run" if _sprinting else "walk")
		if _sprinting:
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
	_speed_scale = weapon_data().speed
	_time = ATTACK_TIMES[0] / _speed_scale
	_hold("attack", 0)


func _attack_state(delta: float) -> void:
	_time -= delta
	if _time > 0.0:
		return
	_step += 1
	if _step >= ATTACK_TIMES.size():
		state = State.MOVE
		_play("idle")
		return
	_time += ATTACK_TIMES[_step] / _speed_scale
	_hold("attack", _step)
	if _step == 1:
		Audio.play("swing" if _speed_scale > 0.8 else "charge", 0.1)
		_slash()
	elif _step == 2 or (_step == 3 and weapon_data().has("off_hand")):
		_strike()
		if weapon_data().has("quake"):
			Burst.spawn(get_parent(), position + facing_vector() * 34.0, Color("b8b0c4"), 14, 90.0)
			Audio.play("slam")
			shake(3.0)


func _slash() -> void:
	var fx := SlashEffect.new()
	fx.setup(facing_vector().angle(), deg_to_rad(weapon_data().arc), weapon_data().reach, 1.0 if facing == "right" else -1.0)
	fx.position = position + Vector2(0, -24) + facing_vector() * 4.0
	fx.z_index = -1 if facing == "up" else 1
	get_parent().add_child(fx)


func _strike() -> void:
	var data := weapon_data()
	var dir := facing_vector()
	var landed := false
	for target in get_tree().get_nodes_in_group("hittable"):
		var to: Vector2 = target.global_position - global_position
		var dist := maxf(0.0, to.length() - float(target.radius))
		if dist > data.reach:
			continue
		if to.length() > float(target.radius) + 8.0 and absf(rad_to_deg(dir.angle_to(to))) > data.arc * 0.5 + rad_to_deg(asin(clampf(target.radius / maxf(to.length(), 1.0), 0.0, 1.0))):
			continue
		if target.take_hit(data.damage, to.normalized() * float(data.knockback)):
			landed = true
	if landed:
		if data.has("mana_on_hit"):
			mana = minf(MAX_MANA, mana + float(data.mana_on_hit))
			stats_changed.emit()
		Audio.play("hit" if data.damage < 20 else "hit_heavy")
		shake(2.0)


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
	elif _step == 1 and ability_id() == "spikes":
		Audio.play("slam")
		shake(3.0)
		StoneSpikes.cast(get_parent(), position + aim * 10.0, aim, weapon_data().get("spikes", 5), weapon_data().get("spike_damage", 18.0), true)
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

func _update_visual(delta: float) -> void:
	_shake = maxf(0.0, _shake - delta * 18.0)
	camera.offset = Vector2(randf_range(-_shake, _shake), randf_range(-_shake, _shake)).round()
	visual.set_flash(_flash)
	visual.modulate.a = 0.45 if _invulnerable > 0.0 and state != State.DOWN and fmod(_invulnerable, 0.16) > 0.08 else 1.0
	var side := facing in ["left", "right"]
	var mirror := facing == "left"
	var hand := visual.hand("N" if side else ("L" if facing == "down" else "R"))
	weapon.visible = state != State.DOWN and (state != State.CAST or ability_id() in ["spikes", "vines", "souls"]) and not hand.is_empty()
	if weapon.visible:
		var key := "right" if side else facing
		var stance: String = weapon_data().get("stance", "ready")
		var rest: float = STANCE[stance][key]
		if _sprinting and state == State.MOVE and side:
			rest = -140.0 if stance in ["shoulder", "haft"] else 158.0      # light weapons trail behind, heavy ones stay on the shoulder
		if state == State.ATTACK:
			_blade = BLADE[key][_step]
		elif state == State.CAST:      # stone sword is driven into the ground
			_blade = 90.0 if _step > 0 else -90.0
		elif _blade_side != key or state == State.HURT:
			_blade = rest
		else:
			_blade = rad_to_deg(rotate_toward(deg_to_rad(_blade), deg_to_rad(rest), deg_to_rad(BLADE_RETURN) * delta))
		_blade_side = key
		var deg := _blade
		if mirror:
			deg = 180.0 - deg
		weapon.position = hand.pos
		weapon.rotation = deg_to_rad(deg + 90.0)
		weapon.flip_h = mirror
		weapon.offset.x = -(weapon.texture.get_width() - float(Game.weapon_sprites[weapon_data().id].grip[0])) if mirror else -float(Game.weapon_sprites[weapon_data().id].grip[0])
	var off := visual.hand("N" if side else ("R" if facing == "down" else "L"))
	off_hand.visible = weapon.visible and off_hand.get_meta("used", false) and (side or not off.is_empty())
	_far_arm.visible = off_hand.visible and side
	if off_hand.visible:
		var d2: float
		if side:
			# the second weapon has its own arm on the far side: further forward, a little darker, one beat later in a blow
			var lift := FAR_REST
			d2 = _blade - 60.0      # one axe low, one high
			if state == State.ATTACK:
				lift = FAR_ATTACK[_step]
				d2 = BLADE.right[maxi(_step - 1, 0)]
			elif _sprinting and state == State.MOVE:
				d2 = _blade
				lift = -float(hand.angle) * (-0.8 if mirror else 0.8)
			_far_deg = lift
			var reach := FAR_SHOULDER + Vector2(sin(deg_to_rad(lift)), cos(deg_to_rad(lift))) * FAR_LENGTH
			off_hand.position = (Vector2(-reach.x, reach.y) if mirror else reach) + _far_shift(mirror)
			_far_arm.position = _far_shift(mirror)
			_far_arm.scale.x = -1.0 if mirror else 1.0
			_far_arm.queue_redraw()
		else:
			d2 = BLADE[facing][clampi(_step - 1, 0, 3)] if state == State.ATTACK else _blade
			d2 = 180.0 - d2          # the second axe crosses from the other side
			off_hand.position = Vector2(off.pos)
		off_hand.modulate = FAR_SHADE if side else Color.WHITE
		off_hand.rotation = deg_to_rad((180.0 - d2 if mirror else d2) + 90.0)
		off_hand.flip_h = mirror
		off_hand.offset.x = -(off_hand.texture.get_width() - off_hand.get_meta("grip")) if mirror else -float(off_hand.get_meta("grip"))
	# from the side the weapon is in the hand on our side, so it is in front of the body; the fingers close over the grip
	_fist.visible = weapon.visible and side
	if _fist.visible:
		_fist_at = hand.pos
		_fist.queue_redraw()
	# back to front. Fixed places: moving things relative to each other made them change place every frame
	var order: Array = [off_hand, _far_arm, visual, weapon, _fist, gauntlet] if side else [weapon, _far_arm, visual, _fist, off_hand, gauntlet]
	for i in order.size():
		move_child(order[i], i)
	gauntlet.visible = has_gauntlet and ability_id() == "fire" and not off_hand.visible and not off.is_empty() and (state == State.CAST or not side) and state != State.DOWN
	if gauntlet.visible:
		gauntlet.position = off.pos
		gauntlet.rotation = deg_to_rad(180.0 - off.angle)
		gauntlet.flip_h = mirror


## The far arm goes along with the body: a pixel down while breathing and walking, back when he is hit.
func _far_shift(mirror: bool) -> Vector2:
	if state == State.HURT:
		return Vector2(6.0 if mirror else -6.0, 1)
	return Vector2(0, 1) if state == State.MOVE and visual.frame in [1, 2] and not _sprinting else Vector2.ZERO


## The same pixels of the body once more: only the hand.
func _draw_fist() -> void:
	var picture := visual.sprite_frames.get_frame_texture(visual.animation, visual.frame)
	var at := _fist_at.round() - Vector2(3, 3)
	for part: Rect2 in [Rect2(1, 0, 4, 6), Rect2(0, 1, 6, 4)]:
		_fist.draw_texture_rect_region(picture, Rect2(at + part.position, part.size), Rect2(at + visual.foot + part.position, part.size))


func _draw_far_arm() -> void:
	var way := Vector2(sin(deg_to_rad(_far_deg)), cos(deg_to_rad(_far_deg)))
	for i in int(FAR_LENGTH) + 2:
		var at := (FAR_SHOULDER + way * float(i)).round()
		var c := Color("a99a9c") if i < 6 else Color("4c3e4f") if i < 13 else Color("bd968d")
		_far_arm.draw_rect(Rect2(at - Vector2(1, 1), Vector2(3, 3)), c)


func _draw() -> void:
	PixelShapes.shadow(self, Vector2(0, -1), 11.0)
