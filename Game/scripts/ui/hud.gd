class_name Hud
extends CanvasLayer
## Health and mana plate (four story designs), potion slots, weapon slots, boss bar, messages.

const KeyCaps := preload("res://scripts/ui/controls_help.gd")
const TIER_NAMES := ["1 - Bandaged wood", "2 - Iron shield", "3 - Skull and silver", "4 - Death's mantle"]

var tier := 0
var player: Player
var boss: Enemy
var _weapons: Dictionary = {}

var _shown_health := 1.0
var _shown_mana := 1.0
var _trail_health := 1.0
var _message_time := 0.0
var _drain_pulse := 0.0
var _plates: Array[Texture2D] = []
var _fills: Array[Dictionary] = []
var _icons: Dictionary = {}

@onready var canvas: Control = $Canvas


func _ready() -> void:
	for i in range(1, 5):
		_plates.append(load("res://assets/ui/hud/hud_t%d.png" % i))
		_fills.append({"health": load("res://assets/ui/hud/hud_t%d_health.png" % i), "mana": load("res://assets/ui/hud/hud_t%d_mana.png" % i)})
	_icons = {
		"health": load("res://assets/items/potion_health.png"), "mana": load("res://assets/items/potion_mana.png"),
		"gauntlet": load("res://assets/weapons/fire_gauntlet_icon.png"), "spikes": _spike_icon(), "vines": load("res://assets/effects/vine_icon.png"), "souls": load("res://assets/effects/soul_icon.png"), "black_hole": load("res://assets/effects/hole_icon.png"), "lava": load("res://assets/effects/lava_icon.png"), "water": load("res://assets/effects/water_icon.png"), "open_ground": load("res://assets/effects/shadow_icon.png"), "seal": load("res://assets/effects/seal_icon.png"), "lily_light": load("res://assets/effects/lily_icon.png"),
	}
	canvas.draw.connect(_draw_hud)


func bind(p: Player) -> void:
	player = p
	_shown_health = p.health / Player.MAX_HEALTH
	_shown_mana = p.mana / Player.MAX_MANA
	_trail_health = _shown_health


func set_tier(index: int) -> void:
	tier = wrapi(index, 0, _plates.size())


## No bars and slots during a scene.
func set_quiet(on: bool) -> void:
	canvas.visible = not on


func message(text: String, seconds := 1.8) -> void:
	$Message.text = text
	_message_time = seconds


func _process(delta: float) -> void:
	if player:
		var h := player.health / Player.MAX_HEALTH
		if h < _shown_health:
			_drain_pulse = 1.0
		_shown_health = move_toward(_shown_health, h, delta * (6.0 if h < _shown_health else 1.4))
		_trail_health = maxf(_shown_health, move_toward(_trail_health, _shown_health, delta * 0.45))
		_shown_mana = move_toward(_shown_mana, player.mana / Player.MAX_MANA, delta * 1.6)
	_drain_pulse = maxf(0.0, _drain_pulse - delta * 3.0)
	_message_time = maxf(0.0, _message_time - delta)
	$Message.modulate.a = clampf(_message_time * 3.0, 0.0, 1.0)
	if boss != null and not is_instance_valid(boss):
		boss = null
	canvas.queue_redraw()


func _draw_hud() -> void:
	if player == null:
		return
	var at := Vector2(8, 6)
	var plate: Dictionary = Game.hud_plates[tier]
	canvas.draw_texture(_plates[tier], at)
	_bar(at, plate.health, _fills[tier].health, _trail_health, Color(1.5, 1.35, 1.2, 0.5))
	_bar(at, plate.health, _fills[tier].health, _shown_health, Color.WHITE.lerp(Color(1.7, 1.7, 1.7), _drain_pulse * 0.6))
	_bar(at, plate.mana, _fills[tier].mana, _shown_mana, Color.WHITE)
	_number(at, plate.health, player.health, Player.MAX_HEALTH)
	_number(at, plate.mana, player.mana, Player.MAX_MANA)
	_slot(Vector2(8, 314), _icons.health, player.potions_health, Game.key_name("potion_health"))
	_slot(Vector2(44, 314), _icons.mana, player.potions_mana, Game.key_name("potion_mana"))
	var id: String = player.weapon_data().id
	if id not in _weapons:      # kept, or the picture is gone before it is on screen
		_weapons[id] = load("res://assets/weapons/%s.png" % id)
	var w: Texture2D = _weapons[id]
	_slot(Vector2(88, 314), w, -1, Game.key_name("attack"))
	if player.ability_id() != "":
		var icon: Texture2D = _icons[{"fire": "gauntlet"}.get(player.ability_id(), player.ability_id())]
		_slot(Vector2(124, 314), icon, -1, Game.key_name("ability"), player.mana < player.ability_cost())
	if boss:
		_boss_bar()


func _bar(at: Vector2, rect: Array, tex: Texture2D, value: float, tint: Color) -> void:
	var w := roundf((float(rect[2]) - float(rect[0])) * clampf(value, 0.0, 1.0))
	if value > 0.0:
		w = maxf(w, 1.0)
	var src := Rect2(rect[0], rect[1], w, float(rect[3]) - float(rect[1]))
	canvas.draw_texture_rect_region(tex, Rect2(at + src.position, src.size), src, tint)


func _number(at: Vector2, rect: Array, value: float, top: float) -> void:
	var text := "%d/%d" % [ceili(value), int(top)]
	var w := UiKit.SMALL.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, 8).x
	var pos := at + Vector2(roundf((float(rect[0]) + float(rect[2]) - w) / 2.0), float(rect[3]))
	canvas.draw_string(UiKit.SMALL, pos + Vector2(1, 1), text, HORIZONTAL_ALIGNMENT_LEFT, -1, 8, Color(0.08, 0.06, 0.12, 0.9))
	canvas.draw_string(UiKit.SMALL, pos, text, HORIZONTAL_ALIGNMENT_LEFT, -1, 8, Color("f6eef6"))


func _slot(at: Vector2, icon: Texture2D, count: int, key: String, dim := false) -> void:
	canvas.draw_rect(Rect2(at, Vector2(32, 40)), Color("6f6189"))
	canvas.draw_rect(Rect2(at + Vector2.ONE, Vector2(30, 38)), Color(0.14, 0.115, 0.2, 0.96))
	var size := icon.get_size()
	var src := Rect2(Vector2.ZERO, size)
	if size.y > 36.0:       # long weapons show their upper part
		src.size.y = 36.0
	if src.size.x > 28.0:
		src.position.x = floorf((src.size.x - 28.0) / 2.0)
		src.size.x = 28.0
	var empty := count == 0 or dim
	canvas.draw_texture_rect_region(icon, Rect2(at + ((Vector2(32, 40) - src.size) / 2.0).floor(), src.size), src, Color(0.45, 0.42, 0.55, 0.8) if empty else Color.WHITE)
	KeyCaps.draw_key(canvas, at + Vector2(0, -8), key)
	if count >= 0:
		var text := str(count)
		var w := UiKit.BODY.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x
		for o in [Vector2(1, 1), Vector2(-1, 0), Vector2(1, 0), Vector2(0, -1), Vector2(0, 1)]:
			canvas.draw_string(UiKit.BODY, at + Vector2(29 - w, 37) + o, text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color("1b1628"))
		canvas.draw_string(UiKit.BODY, at + Vector2(29 - w, 37), text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, UiKit.INK if count > 0 else UiKit.DIM)


func _boss_bar() -> void:
	var w := 260.0
	var at := Vector2(roundf((640.0 - w) / 2.0) + 20.0, 342)
	var down := boss.state == Enemy.State.DOWN
	var title: String = boss.data.name + ("  -  incapacitated" if down else "")
	var tw := UiKit.HEADING.get_string_size(title, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x
	for o in [Vector2(1, 1), Vector2(-1, 0), Vector2(1, 0), Vector2(0, -1), Vector2(0, 1)]:
		canvas.draw_string(UiKit.HEADING, at + Vector2(roundf((w - tw) / 2.0), -5) + o, title, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color("1b1628"))
	canvas.draw_string(UiKit.HEADING, at + Vector2(roundf((w - tw) / 2.0), -5), title, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, UiKit.MUTED if down else UiKit.INK)
	canvas.draw_rect(Rect2(at - Vector2(2, 2), Vector2(w + 4, 10)), Color("8d7ea6"))
	canvas.draw_rect(Rect2(at - Vector2.ONE, Vector2(w + 2, 8)), Color("2a2239"))
	var fill := roundf(w * boss.health / boss.max_health)
	canvas.draw_rect(Rect2(at, Vector2(fill, 6)), Color("9c5164"))
	canvas.draw_rect(Rect2(at, Vector2(fill, 2)), Color("c97a88"))


func _spike_icon() -> AtlasTexture:
	var a := AtlasTexture.new()
	a.atlas = load("res://assets/effects/fx_spike_green.png")
	a.region = Rect2(60, 0, 30, 32)
	return a
