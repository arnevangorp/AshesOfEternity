class_name SwordSlab
extends StaticBody2D
## The slab in the wall of the long road, with a place for a sword in it. The Sleeping Star fits (mission of the first island). Then it opens: behind it lies the room with the star.
## Without the sword it only says what is missing.

const SWORDS := ["star_asleep", "star_eater"]
const FOUND := "sword_slab"
const ROOM := "res://scenes/world/hollow_star.tscn"
const GLOW := preload("res://assets/effects/fx_glow.png")

var reach := 62.0
var is_open := false
var _busy := false
var _t := 0.0
var _shine := Sprite2D.new()
@onready var sprite: Sprite2D = $Sprite
@onready var door: CollisionShape2D = $Door


func _ready() -> void:
	add_to_group("interactable")
	_shine.texture = GLOW
	var m := CanvasItemMaterial.new()
	m.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_shine.material = m
	_shine.position = Vector2(0, -130)
	_shine.scale = Vector2(4.4, 5.6)
	_shine.modulate = Color(0.62, 0.4, 1.0, 0.3)
	add_child(_shine)
	(func() -> void:
		var level := get_tree().current_scene as Level
		if level and FOUND in level.found_things or Game.is_done("hollow_secret"):
			_set_open()).call_deferred()


func _set_open() -> void:
	is_open = true
	sprite.frame = 2
	door.set_deferred("disabled", true)


func _owns() -> bool:
	var level := get_tree().current_scene as Level
	return level != null and level.player.owned.any(func(i: int) -> bool: return Game.weapons[i].id in SWORDS)


func prompt() -> String:
	if is_open or _busy:
		return ""
	return "Put the Sleeping Star into the stone" if _owns() else "Look at the slab"


func interact(room: Node) -> void:
	var level := room as Level
	if not _owns():
		level.show_dialogue("", "A place for a sword, cut into the stone. A long one, for two hands. On the bottom of it lies violet dust, and it is still warm. On the first island there was a stone of gold that kept a sword like that.")
		return
	_busy = true
	var p := level.player
	p.controls_enabled = false
	p.velocity = Vector2.ZERO
	level.hud.set_quiet(true)
	for i: int in p.owned:
		if Game.weapons[i].id in SWORDS:
			p.set_weapon(i)
	p._face(Vector2.UP)
	p.aim = Vector2.UP
	level.look_at_spot = global_position + Vector2(0, -110)
	await _wait(0.8)
	p.weapon.modulate.a = 0.0
	sprite.frame = 1
	Audio.play("slam")
	Audio.play("charge")
	p.shake(5.0)
	Burst.spawn(get_parent(), position + Vector2(0, -130), Color("d48cff"), 50, 170.0, true)
	create_tween().tween_property(_shine, "modulate:a", 0.9, 1.4)
	await _wait(1.5)
	for i in 14:
		p.shake(0.6 + i * 0.3)
		if i % 3 == 0:
			Audio.play("dig", 0.2)
		Burst.spawn(get_parent(), position + Vector2(randf_range(-70, 70), -4), Color("9a94bc"), 5, 60.0)
		await _wait(0.12)
	Audio.play("slam")
	Audio.play("shrine")
	Burst.spawn(get_parent(), position + Vector2(0, -110), Color("f4dcff"), 70, 240.0, true)
	_set_open()
	p.weapon.modulate.a = 1.0      # the stone gives it back
	Burst.spawn(get_parent(), p.position + Vector2(0, -30), Color("d48cff"), 24, 90.0, true)
	level.found_things[FOUND] = true
	level.save_state()
	await _wait(1.1)
	level.look_at_spot = Vector2.INF
	level.hud.set_quiet(false)
	p.controls_enabled = true
	_busy = false
	level.goal.announce("The stone gave the sword back. It is warm now. Behind the slab something glows.", true, 9.0)


func _wait(seconds: float) -> void:
	await get_tree().create_timer(seconds, false).timeout


func _process(delta: float) -> void:
	_t += delta
	if not _busy:
		_shine.modulate.a = (0.42 if is_open else 0.26) + 0.08 * sin(_t * 1.7)
	var level := get_tree().current_scene as Level
	if not is_open or _busy or level == null or level.inside or not level.player.controls_enabled:
		return
	var d := level.player.position - position
	if absf(d.x) < 50.0 and d.y < 2.0 and d.y > -60.0 and Input.is_action_pressed("move_up"):
		_busy = true
		level.travel(ROOM)
