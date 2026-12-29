class_name ShadowYou
extends Player
## The body of the one before you: the same body, the same moves, the same weapon as the traveler. Nobody presses keys for him: OneBefore tells him what to do.
## Everything that would hurt an enemy hurts the traveler here.

var wish := Vector2.ZERO
var runs := false
## How long he still holds the blow back. As long as he does, his weapon gathers light: that is the sign to get away.
var hold_for := 0.0
var strong := 1.0
var landed := false
var _waited := 0.0


func _ready() -> void:
	outfit = "blackcloak"
	super()
	remove_from_group("player")
	collision_layer = 0
	collision_mask = 1      # walls only: what you hit is OneBefore, who stands on the same spot
	controls_enabled = false
	camera.enabled = false
	camera.queue_free()
	camera = Camera2D.new()      # the script of the traveler shakes one; this one shows nothing
	camera.enabled = false
	add_child(camera)


func _unhandled_input(_event: InputEvent) -> void:
	pass


func _physics_process(delta: float) -> void:
	_flash = maxf(0.0, _flash - delta * 6.0)
	_knock = _knock.move_toward(Vector2.ZERO, 700.0 * delta)
	match state:
		State.MOVE:
			velocity = wish * (SPRINT_SPEED if runs else SPEED)
			_sprinting = runs and wish.length() > 0.2
			if wish.length() > 0.1:
				_play("run" if runs else "walk")
			else:
				_play("idle")
		State.ATTACK:
			velocity = Vector2.ZERO
			if _step in [1, 2]:
				velocity = facing_vector() * (float(LUNGE.get(_blow(), 40.0)) + 60.0)
			_attack_state(delta)
		State.CAST:
			velocity = Vector2.ZERO
		State.DOWN:
			velocity = Vector2.ZERO
			_time += delta
			visual.frame = 0 if _time < 0.14 else 1 if _time < 0.3 else 2 + int(fmod(_time, 1.6) > 0.8)
	velocity += _knock
	move_and_slide()
	_update_visual(delta)


## Holds the blow for hold_for seconds.
func _hold_on(delta: float) -> bool:
	if _waited >= hold_for:
		_charge = clampf(hold_for / 0.9, 0.0, 1.0)
		return false
	_waited += delta
	_time = 0.0
	_charging = true
	if _waited - delta <= 0.0:
		Audio.play("gather", 0.05)
	_charge = clampf(_waited / 0.9, 0.0, 1.0)
	_show_blow()
	return true


func blow(seconds: float) -> void:
	hold_for = seconds
	_waited = 0.0
	landed = false
	_start_attack()
	_blows = 0


func is_busy() -> bool:
	return state == State.ATTACK


## The same reach as your own weapon, but it hits you.
func _strike() -> void:
	var you: Player = get_tree().get_first_node_in_group("player")
	if you == null or landed:
		return
	var data := weapon_data()
	var to := you.global_position - global_position
	var far := float(data.reach) + 10.0 * _charge + 8.0
	if to.length() > far or (to.length() > 14.0 and absf(rad_to_deg(facing_vector().angle_to(to))) > float(data.arc) * 0.5 + 8.0):
		return
	landed = you.take_hit(roundf((9.0 + float(data.damage) * 0.22) * (1.0 + 0.45 * _charge) * strong), to.normalized() * 210.0)
	if landed:
		Audio.play("hit_heavy")
		you.shake(4.0)


func _shoot() -> void:
	Audio.play("shoot", 0.12)
	var p: Projectile = preload("res://scenes/actors/projectile.tscn").instantiate()
	p.setup("shade", aim, 330.0, 13.0, false)
	p.position = position + aim * 14.0
	get_parent().add_child(p)
	Burst.spawn(get_parent(), position + Vector2(0, -24) + aim * 16.0, Color("cfc4d6"), 6, 34.0)


func look(way: Vector2) -> void:
	if way.length() > 0.1:
		aim = way.normalized()
		_face(aim)


func raise_hand(index: int) -> void:
	state = State.CAST
	_hold("cast", index)


func lower_hand() -> void:
	state = State.MOVE
	_play("idle")


func fall() -> void:
	state = State.DOWN
	_time = 0.0
	_hold("down", 0)


func shake(_strength: float) -> void:
	pass
