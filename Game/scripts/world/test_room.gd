class_name TestRoom
extends GameRoom
## Proving ground from the start menu: every enemy, every weapon, all test keys. Nothing here touches the saved game.

const ENEMY := preload("res://scenes/actors/enemy.tscn")
const ARENA := Rect2(392, 150, 664, 516)
const SPAWN_POINT := Vector2(760, 400)
const PLAYER_START := Vector2(200, 420)

var last_enemy := "ogre_raider"
var ai_enabled := true
var weather: Weather

@onready var enemy_menu: Control = $Menus/EnemyMenu


func _room_ready() -> void:
	Audio.music("music_room")
	player.has_gauntlet = true
	player.owned.assign(range(Game.weapons.size()))
	player.outfits.assign(Game.outfits.map(func(o: Dictionary) -> String: return o.id))
	enemy_menu.spawn_requested.connect(func(id: String) -> void: spawn(id))
	enemy_menu.lineup_requested.connect(line_up)
	spawn(last_enemy)
	weather = Weather.start(self, "sun")


func pause_items() -> Array:
	return [["resume", "Resume"], ["retry", "Reset room"], ["settings", "Settings"], ["menu", "Return to the start screen"]]


func can_always_reset() -> bool:
	return true


func clear_enemies() -> void:
	for group in ["enemies", "projectiles"]:
		for n in get_tree().get_nodes_in_group(group):
			n.remove_from_group(group)
			n.remove_from_group("hittable")
			n.queue_free()
	hud.boss = null


func spawn(id: String, at := SPAWN_POINT, keep_others := false, passive := false) -> Enemy:
	if not keep_others:
		clear_enemies()
		last_enemy = id
	var row: Dictionary = Game.enemies[id]
	var e: Enemy = (load(row.scene) if row.has("scene") else ENEMY).instantiate()
	e.enemy_id = id
	e.position = at
	e.arena = ARENA
	e.passive = passive or not ai_enabled
	world.add_child(e)
	e.went_down.connect(_on_enemy_down)
	if not keep_others:
		if e.is_boss():
			hud.boss = e
			hud.message("")
		else:
			hud.message(e.data.name)
	return e


func line_up(region: String) -> void:
	clear_enemies()
	var ids := Game.enemy_order.filter(func(id: String) -> bool: return Game.enemies[id].region == region)
	var x := ARENA.position.x + 20.0
	var y := 300.0
	for id: String in ids:
		var w: float = Game.read_json("res://assets/characters/enemies/%s/%s.json" % [Game.enemies[id].get("body", id), Game.enemies[id].get("body", id)]).body[0]
		if x + w > ARENA.end.x:
			x = ARENA.position.x + 20.0
			y += 170.0
		spawn(id, Vector2(x + w / 2.0, y), true, true)
		x += w + 14.0
	hud.message("Line-up: they stand still and can be hit", 3.0)


func retry() -> void:
	down_panel.hide()
	_close_dialogue()
	player.rise()
	player.position = PLAYER_START
	player.potions_health = 3
	player.potions_mana = 3
	player.camera.reset_smoothing()
	spawn(last_enemy)
	hud.message("Room reset")


func _on_enemy_down(e: Enemy) -> void:
	hud.message("%s is incapacitated" % e.data.name, 2.4)


func _process(delta: float) -> void:
	super(delta)
	help.in_arena = player.position.x > ARENA.position.x - 20.0


func _room_input(event: InputEvent) -> bool:
	if event.is_action_pressed("enemy_menu"):
		_close_dialogue()
		enemy_menu.open()
	elif event.is_action_pressed("toggle_help"):
		help.toggle()
	elif event.is_action_pressed("next_enemy"):
		spawn(Game.enemy_order[(Game.enemy_order.find(last_enemy) + 1) % Game.enemy_order.size()])
	elif event.is_action_pressed("toggle_ai"):
		ai_enabled = not ai_enabled
		for e: Enemy in get_tree().get_nodes_in_group("enemies"):
			e.passive = not ai_enabled
		hud.message("Enemies fight back" if ai_enabled else "Enemies stand still")
	elif event.is_action_pressed("lineup"):
		line_up(Game.enemies[last_enemy].region)
	elif event.is_action_pressed("hurt_self"):
		player.take_hit(10.0)
	elif event.is_action_pressed("refill"):
		if player.state != Player.State.DOWN:
			player.restore_all()
			Audio.play("heal")
			hud.message("Health, mana and potions refilled")
	elif event.is_action_pressed("next_weather"):
		weather.change(Weather.KINDS[(Weather.KINDS.find(weather.kind) + 1) % 3])
		hud.message({"sun": "Sun", "rain": "Rain", "storm": "Thunderstorm"}[weather.kind])
	elif event.is_action_pressed("next_hud"):
		hud.set_tier(hud.tier + 1)
		Audio.play("ui_move")
		hud.message("HUD design %s" % Hud.TIER_NAMES[hud.tier])
	else:
		return false
	return true
