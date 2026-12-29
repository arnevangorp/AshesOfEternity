extends Node
## Player options, stored in user://settings.cfg. Every option here has a real effect.
## F11 or Alt+Enter switches between full screen and a window at any moment; maximizing the window does the same.

signal changed

const PATH := "user://settings.cfg"
const GAME_SIZE := Vector2i(640, 360)
const WINDOW_SIZE := Vector2i(1280, 720)

var fullscreen := true
var web := OS.has_feature("web")      # there the page around the game is in charge of the size
var master_volume := 0.8
var music_volume := 0.6
var sfx_volume := 0.8
var weather_volume := 0.7
var screen_shake := true
var damage_numbers := true


func _ready() -> void:
	get_tree().root.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF      # only who asks for it: the player, the enemies, what flies (glide)
	for bus_name in ["Music", "SFX", "Weather"]:
		if AudioServer.get_bus_index(bus_name) == -1:
			AudioServer.add_bus()
			AudioServer.set_bus_name(AudioServer.bus_count - 1, bus_name)
	# rain sounds dull through walls, see Audio.muffle()
	var wall := AudioEffectLowPassFilter.new()
	wall.cutoff_hz = 650.0
	var bus := AudioServer.get_bus_index("Weather")
	AudioServer.add_bus_effect(bus, wall)
	AudioServer.set_bus_effect_enabled(bus, 0, false)
	process_mode = Node.PROCESS_MODE_ALWAYS
	load_file()
	apply()
	get_window().size_changed.connect(_window_changed)


func _input(event: InputEvent) -> void:
	if event is InputEventKey and event.pressed and not event.echo and not web and (event.keycode == KEY_F11 or (event.keycode == KEY_ENTER and event.alt_pressed)):
		get_viewport().set_input_as_handled()
		set_option("fullscreen", not fullscreen)


## Moves this one smoothly between two steps of the physics, so that it is even on every screen. Its children keep their place on it.
static func glide(n: Node2D) -> void:
	for c in n.get_children():
		c.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_OFF
	n.physics_interpolation_mode = Node.PHYSICS_INTERPOLATION_MODE_ON


## The maximize button of the window means: fill my screen.
func _window_changed() -> void:
	if get_window().mode == Window.MODE_MAXIMIZED and not fullscreen:
		set_option.call_deferred("fullscreen", true)
	_fit()


## Whole steps (2x, 3x) keep every pixel equally big. In full screen on a screen where that leaves a wide border, fill it anyway.
func _fit() -> void:
	var w := get_window()
	w.content_scale_stretch = whole_steps(w.size, fullscreen or web)


static func whole_steps(size: Vector2i, full: bool) -> Window.ContentScaleStretch:
	var room := minf(float(size.x) / GAME_SIZE.x, float(size.y) / GAME_SIZE.y)
	if full and floorf(room) < room * 0.97:
		return Window.CONTENT_SCALE_STRETCH_FRACTIONAL
	return Window.CONTENT_SCALE_STRETCH_INTEGER


func load_file() -> void:
	var cfg := ConfigFile.new()
	if cfg.load(PATH) != OK:
		return
	fullscreen = cfg.get_value("video", "fullscreen", fullscreen)
	master_volume = cfg.get_value("audio", "master", master_volume)
	music_volume = cfg.get_value("audio", "music", music_volume)
	sfx_volume = cfg.get_value("audio", "sfx", sfx_volume)
	weather_volume = cfg.get_value("audio", "weather", weather_volume)
	screen_shake = cfg.get_value("game", "screen_shake", screen_shake)
	damage_numbers = cfg.get_value("game", "damage_numbers", damage_numbers)


func save_file() -> void:
	var cfg := ConfigFile.new()
	cfg.set_value("video", "fullscreen", fullscreen)
	cfg.set_value("audio", "master", master_volume)
	cfg.set_value("audio", "music", music_volume)
	cfg.set_value("audio", "sfx", sfx_volume)
	cfg.set_value("audio", "weather", weather_volume)
	cfg.set_value("game", "screen_shake", screen_shake)
	cfg.set_value("game", "damage_numbers", damage_numbers)
	cfg.save(PATH)


func set_option(option: String, value: Variant) -> void:
	if web and option == "fullscreen":
		JavaScriptBridge.eval("window.gameFullscreen && window.gameFullscreen()", true)
		return
	set(option, value)
	apply(option == "fullscreen")
	save_file()
	changed.emit()


func apply(video := true) -> void:
	_set_bus("Master", master_volume)
	_set_bus("Music", music_volume)
	_set_bus("SFX", sfx_volume)
	_set_bus("Weather", weather_volume)
	if web:
		_fit()
	if not video or web or DisplayServer.get_name() == "headless":
		return
	if fullscreen:
		DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_FULLSCREEN)
	else:
		if DisplayServer.window_get_mode() != DisplayServer.WINDOW_MODE_WINDOWED:
			DisplayServer.window_set_mode(DisplayServer.WINDOW_MODE_WINDOWED)
		DisplayServer.window_set_size(WINDOW_SIZE)
		var area := DisplayServer.screen_get_usable_rect(DisplayServer.window_get_current_screen())
		DisplayServer.window_set_position(area.position + Vector2i(maxi(0, (area.size.x - WINDOW_SIZE.x) / 2), maxi(28, (area.size.y - WINDOW_SIZE.y) / 2)))
	_fit()


func _set_bus(bus_name: String, linear: float) -> void:
	var i := AudioServer.get_bus_index(bus_name)
	AudioServer.set_bus_volume_db(i, linear_to_db(maxf(linear, 0.0001)))
	AudioServer.set_bus_mute(i, linear <= 0.001)
