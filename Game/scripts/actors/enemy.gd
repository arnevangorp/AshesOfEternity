class_name Enemy
extends CharacterBody2D
## One script for every enemy. Behaviour and numbers come from data/enemies.json, art from assets/characters/enemies/<id>.
## Enemies never die: at zero health they kneel, keep breathing and stop fighting (State.DOWN).

signal went_down(enemy: Enemy)

enum State { IDLE, CHASE, WINDUP, STRIKE, RECOVER, HURT, DOWN }

const SMALL_FONT := preload("res://assets/fonts/small_tiny5.ttf")
const GLOW := {"fire": Color("f07a3a"), "soul": Color("7cd0dc"), "light": Color("f8dc94"), "shade": Color("9a6cd0")}

@export var enemy_id := "ogre_raider"
## Passive enemies stand still (line-up view, AI switched off).
@export var passive := false
## Armor (data/outfits.json) that this one leaves behind for sure. Only for one certain enemy. See Drops.
@export var leaves_outfit := ""

var data: Dictionary = {}
var health := 1.0
var max_health := 1.0
var radius := 10.0
var state := State.IDLE
var facing := "side"
var arena := Rect2(-100000, -100000, 200000, 200000)

var _time := 0.0
var _move: Dictionary = {}
var _dir := Vector2.DOWN
var _next_attack := 0.8
var _knock := Vector2.ZERO
var _flash := 0.0
var _hit_player := false
var _stagger := 0.0
var _single_view := true
var _blasts: Array[WeakRef] = []
## Height above the ground while jumping.
var air := 0.0
## Seconds it is still held by vines: it cannot walk away, but it can hit what stands next to it.
var held := 0.0
## Held by the people in the black of the Staff of Shadows, not by vines: no vines are drawn.
var in_dark := false
## Asleep in the light of the Last Lantern (then held as well).
var asleep := false
## How far away the enemy notices the player. Levels use this, the test room leaves it wide open.
@export var sight := 100000.0

@onready var visual: ActorVisual = $Visual
@onready var weapon: Sprite2D = $Weapon
@onready var glow: Sprite2D = $Glow
@onready var overlay: Node2D = $Overlay
@onready var shape: CollisionShape2D = $Shape


func _ready() -> void:
	data = Game.enemies[enemy_id]
	max_health = data.hp
	health = max_health
	radius = data.radius
	var body: String = data.get("body", enemy_id)      # two enemies can share one body
	visual.setup("res://assets/characters/enemies/%s" % body, body)
	_single_view = visual.directions.size() == 1
	facing = "side" if _single_view else "down"
	var circle := CircleShape2D.new()
	circle.radius = minf(radius, 20.0) * 0.8
	shape.shape = circle
	glow.visible = data.has("glow")
	if glow.visible:
		glow.modulate = Color(GLOW[data.glow], 0.5)
		glow.position.y = -visual.body_size().y * 0.45 - float(visual.meta.hover)
		glow.scale = Vector2.ONE * maxf(1.0, visual.body_size().y / 56.0)
	weapon.visible = data.has("weapon")
	if weapon.visible:
		weapon.texture = load("res://assets/weapons/%s.png" % data.weapon)
		weapon.centered = false
		var grip: Array = Game.weapon_sprites[data.weapon].grip
		weapon.offset = -Vector2(grip[0], grip[1])
	overlay.draw.connect(_draw_overlay)
	add_to_group("enemies")
	add_to_group("hittable")
	_play("idle")
	visual.frame = randi() % 4
	Settings.glide(self)


func is_boss() -> bool:
	return data.role == "boss"


func _physics_process(delta: float) -> void:
	_time += delta
	_next_attack -= delta
	_flash = maxf(0.0, _flash - delta * 7.0)
	_stagger = maxf(0.0, _stagger - delta)
	_knock = _knock.move_toward(Vector2.ZERO, 600.0 * delta)
	velocity = Vector2.ZERO
	var player: Player = get_tree().get_first_node_in_group("player")
	if asleep and state != State.DOWN:
		state = State.IDLE
	match state:
		State.IDLE:
			_play("idle")
			if not passive and not asleep and _can_see(player):
				state = State.CHASE
		State.CHASE:
			if passive or not _can_see(player):
				state = State.IDLE
			else:
				_chase(player)
		State.WINDUP:
			_hold("attack", 0 if _time < _move.windup * 0.4 else 1)
			if _time >= _move.windup:
				_begin_strike(player)
		State.STRIKE:
			_strike(player)
		State.RECOVER:
			_hold("attack", 4)
			if _time > 0.28:
				state = State.CHASE
		State.HURT:
			_hold("hurt", 0)
			if _time > 0.18:
				state = State.CHASE
		State.DOWN:
			var f := 0 if _time < 0.16 else 1 if _time < 0.36 else 2 + int(fmod(_time, 2.0) > 1.0)
			_hold("down", f)
	held = maxf(0.0, held - delta)
	in_dark = in_dark and held > 0.0
	asleep = asleep and held > 0.0
	if held > 0.0:
		velocity = Vector2.ZERO
	velocity += _knock
	move_and_slide()
	if state != State.DOWN:
		position = position.clamp(arena.position, arena.end)
	_update_visual()


func _can_see(player: Player) -> bool:
	return player != null and player.state != Player.State.DOWN and arena.grow(12.0).has_point(player.global_position) and player.global_position.distance_to(global_position) < (sight if state == State.IDLE else sight * 1.6)


func _chase(player: Player) -> void:
	var to := player.global_position - global_position
	var dist := to.length()
	_dir = to.normalized()
	_face(_dir)
	if _next_attack <= 0.0:
		var options: Array = data.moves.filter(func(m: Dictionary) -> bool: return dist - radius * 0.5 <= m.range)
		if not options.is_empty():
			_move = options.pick_random()
			state = State.WINDUP
			_time = 0.0
			_windup_started(player)
			return
	var keep: float = data.get("keep", radius + 14.0)
	var step := 0.0
	if dist > keep + 6.0:
		step = 1.0
	elif data.has("keep") and dist < keep - 20.0:
		step = -0.8
	velocity = _dir * float(data.speed) * step + _separation()
	_play("walk" if absf(step) > 0.0 else "idle")


func _separation() -> Vector2:
	var push := Vector2.ZERO
	for other: Enemy in get_tree().get_nodes_in_group("enemies"):
		if other != self and other.state != State.DOWN:
			var d := position - other.position
			var gap := radius + other.radius
			if d.length() < gap and d.length() > 0.1:
				push += d.normalized() * (gap - d.length()) * 3.0
	return push


func _windup_started(player: Player) -> void:
	_blasts.clear()
	match _move.type:
		"slam":
			var at := position + _dir * radius * float(_move.forward) + _dir * 14.0
			_track(GroundBlast.spawn(get_parent(), at, _move.radius, _move.damage, _move.windup + 0.05, data.get("glow", "stone")))
		"pillars":
			for i in int(_move.count):
				var spot := player.position + (Vector2.ZERO if i == 0 else Vector2.from_angle(randf() * TAU) * randf_range(34.0, 90.0) * Vector2(1, 0.7))
				_track(GroundBlast.spawn(get_parent(), spot.clamp(arena.position, arena.end), _move.radius, _move.damage, _move.windup + 0.12 * i, _move.color, true))
		"charge":
			Audio.play("charge")


## Blasts that belong to this enemy disappear when it is incapacitated before they go off.
func _track(blast: GroundBlast) -> void:
	_blasts.append(weakref(blast))


func _cancel_blasts() -> void:
	for ref: WeakRef in _blasts:
		var blast: GroundBlast = ref.get_ref()
		if blast and not blast._done:
			blast.queue_free()
	_blasts.clear()


func _begin_strike(player: Player) -> void:
	state = State.STRIKE
	_time = 0.0
	_hit_player = false
	match _move.type:
		"melee":
			Audio.play("swing")
			if player == null:
				return
			var to := player.global_position - global_position
			if to.length() - 8.0 <= float(_move.range) + radius * 0.5 and absf(rad_to_deg(_dir.angle_to(to))) < float(_move.arc) * 0.5 + 15.0:
				player.take_hit(_move.damage, to.normalized() * 150.0)
		"shoot":
			Audio.play("shoot" if _move.projectile != "fire" else "fire")
			var n := int(_move.count)
			for i in n:
				var a := 0.0 if n == 1 else deg_to_rad(float(_move.spread) * (float(i) / (n - 1) - 0.5))
				_shoot(_dir.rotated(a))
		"ring":
			Audio.play("shoot")
			for i in int(_move.count):
				_shoot(Vector2.from_angle(TAU * i / int(_move.count)))


func _shoot(dir: Vector2) -> void:
	var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
	p.setup(_move.projectile, dir, _move.speed, _move.damage, false)
	p.position = position + dir * (radius + 4.0)
	get_parent().add_child(p)


func _strike(player: Player) -> void:
	_hold("attack", 2 if _time < 0.1 else 3)
	if _move.type == "charge":
		velocity = _dir * float(_move.speed)
		if player and not _hit_player and player.global_position.distance_to(global_position) < radius + 12.0:
			_hit_player = player.take_hit(_move.damage, _dir * 200.0)
		if _time < _move.time and not is_on_wall():
			return
	elif _time < 0.26:
		return
	state = State.RECOVER
	_time = 0.0
	_next_attack = float(_move.cooldown) * randf_range(0.85, 1.2)


# --- being hit ----------------------------------------------------------------

## Vines around the feet. Bosses tear themselves loose sooner.
func hold_fast(seconds: float) -> void:
	if state != State.DOWN:
		held = maxf(held, seconds * (0.4 if is_boss() else 1.0))


func take_hit(amount: float, knock := Vector2.ZERO) -> bool:
	if state == State.DOWN:
		return false
	health = maxf(0.0, health - amount)
	_flash = 1.0
	var heavy := radius > 20.0
	_knock = knock * (0.25 if heavy else 0.55 if radius > 13.0 else 1.0)
	Popup2D.spawn(get_parent(), position + Vector2(0, -minf(visual.body_size().y, 110.0) - 6.0), str(roundi(amount)), Color("fff2d8"))
	Burst.spawn(get_parent(), position + Vector2(0, -visual.body_size().y * 0.45), GLOW.get(data.get("glow", ""), Color("d8c8e0")), 8, 80.0)
	if health <= 0.0:
		_incapacitate()
	elif _stagger <= 0.0 and not is_boss() and not (heavy and state in [State.WINDUP, State.STRIKE]):
		# light enemies flinch, but not over and over
		_stagger = 0.9
		if state != State.STRIKE:
			state = State.HURT
			_time = 0.0
	return true


## Already on its knees when the level starts again. No sound, no signal.
func lay_down() -> void:
	state = State.DOWN
	health = 0.0
	_time = 10.0
	collision_layer = 0
	remove_from_group("hittable")
	weapon.visible = false


func _incapacitate() -> void:
	state = State.DOWN
	_time = 0.0
	velocity = Vector2.ZERO
	_cancel_blasts()
	collision_layer = 0
	remove_from_group("hittable")
	weapon.visible = false
	Audio.play("incapacitated")
	Drops.roll(self)
	went_down.emit(self)


# --- drawing --------------------------------------------------------------------

func _face(dir: Vector2) -> void:
	if _single_view:
		if absf(dir.x) > 0.15:
			visual.flip_h = dir.x < 0.0
		return
	if absf(dir.x) > absf(dir.y) * 0.95:
		facing = "right"
		visual.flip_h = dir.x < 0.0
	else:
		facing = "down" if dir.y > 0.0 else "up"
		visual.flip_h = false


func _play(action: String) -> void:
	var anim := "%s_%s" % [action, facing]
	if visual.animation != StringName(anim) or not visual.is_playing():
		visual.play(anim)


func _hold(action: String, index: int) -> void:
	visual.animation = "%s_%s" % [action, facing]
	visual.stop()
	visual.frame = index


func _update_visual() -> void:
	visual.set_flash(_flash)
	visual.position.y = -roundf(air)
	if glow.visible:
		var target := 0.08 if state == State.DOWN else 0.85 if state == State.WINDUP else 0.5
		glow.modulate.a = move_toward(glow.modulate.a, target + sin(_time * 5.0) * 0.04, 0.03)
	if weapon.visible:
		var h := visual.hand("R" if _single_view or facing != "right" else "N")
		if not h.is_empty():
			var side := -1.0 if visual.flip_h else 1.0
			weapon.position = h.pos
			weapon.flip_h = visual.flip_h
			var grip_x: float = Game.weapon_sprites[data.weapon].grip[0]
			weapon.offset.x = -(weapon.texture.get_width() - grip_x) if visual.flip_h else -grip_x
			# blade continues outward from the forearm, tipped up a little
			weapon.rotation = 0.0 if data.get("weapon_mode", "") == "upright" else deg_to_rad(side * (128.0 - absf(h.angle)))
			if state == State.STRIKE:
				weapon.rotation = deg_to_rad(side * 112.0)
	overlay.queue_redraw()


func _draw() -> void:
	var w := visual.body_size().x if visual else 20.0
	PixelShapes.shadow(self, Vector2(0, -1), clampf(w * 0.42, 8.0, 48.0) * (1.0 - clampf(air / 260.0, 0.0, 0.5)))


func _draw_overlay() -> void:
	if held > 0.0 and not in_dark and not asleep and state != State.DOWN:
		for i in 3:
			var at := Vector2((i - 1) * radius * 0.8, 6 if i == 1 else 2)
			overlay.draw_texture_rect_region(Vines.TEX, Rect2(at - Vector2(Vines.CELL.x / 2.0, Vines.CELL.y), Vines.CELL), Rect2((2 + int(_time * 5.0 + i) % 2) * Vines.CELL.x, 0, Vines.CELL.x, Vines.CELL.y))
	var top := -visual.body_size().y - float(visual.meta.hover) - 8.0
	if state == State.DOWN:
		# three slow motes circle the bowed head: out of the fight, still alive
		top = top * 0.62 - 6.0
		for i in 3:
			var a := _time * 1.7 + TAU * i / 3.0
			overlay.draw_rect(Rect2((Vector2(cos(a) * 12.0, top + 8.0 + sin(a) * 4.0)).round(), Vector2(2, 2)), Color("e8def2") if sin(a) > 0.0 else Color("8c7ba8"))
		var label := "INCAPACITATED"
		var tw := SMALL_FONT.get_string_size(label, HORIZONTAL_ALIGNMENT_LEFT, -1, 8).x
		for o in [Vector2(1, 1), Vector2(0, 1), Vector2(1, 0), Vector2(-1, 0), Vector2(0, -1)]:
			overlay.draw_string(SMALL_FONT, Vector2(-roundf(tw / 2.0), roundf(top)) + o, label, HORIZONTAL_ALIGNMENT_LEFT, -1, 8, Color("1b1628"))
		overlay.draw_string(SMALL_FONT, Vector2(-roundf(tw / 2.0), roundf(top)), label, HORIZONTAL_ALIGNMENT_LEFT, -1, 8, Color("cfc2e0"))
	elif health < max_health and not is_boss() and air < 1.0:
		var bw := roundf(clampf(visual.body_size().x * 0.6, 22.0, 46.0))
		overlay.draw_rect(Rect2(-roundf(bw / 2.0) - 1.0, roundf(top) - 1.0, bw + 2.0, 5.0), Color("1b1628"))
		overlay.draw_rect(Rect2(-roundf(bw / 2.0), roundf(top), roundf(bw * health / max_health), 3.0), Color("b05f70"))
		overlay.draw_rect(Rect2(-roundf(bw / 2.0), roundf(top), roundf(bw * health / max_health), 1.0), Color("d08592"))
