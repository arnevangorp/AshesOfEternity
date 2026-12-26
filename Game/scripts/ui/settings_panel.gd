extends Control
## Used by the main menu and the pause menu. Emits closed when the player goes back.

signal closed

var _first: Control
var _back: Button


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	set_anchors_preset(Control.PRESET_FULL_RECT)
	var center := CenterContainer.new()
	center.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(center)
	var panel := UiKit.panel()
	panel.custom_minimum_size = Vector2(300, 0)
	center.add_child(panel)
	var col := VBoxContainer.new()
	col.add_theme_constant_override("separation", 5)
	panel.add_child(col)
	var title := UiKit.label("Settings", UiKit.HEADING, 18, UiKit.ACCENT)
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	col.add_child(title)

	var mode := UiKit.button(_display_text())
	mode.pressed.connect(func() -> void:
		Settings.set_option("fullscreen", not Settings.fullscreen)
		Audio.play("ui_select"))
	Settings.changed.connect(func() -> void: mode.text = _display_text())
	_row(col, "Display", mode)
	_first = mode
	for v in [["Master volume", "master_volume"], ["Music", "music_volume"], ["Sound effects", "sfx_volume"], ["Weather", "weather_volume"]]:
		var option: String = v[1]
		_row(col, v[0], UiKit.slider(Settings.get(option), func(x: float) -> void:
			Settings.set_option(option, x)
			if option == "weather_volume":
				Audio.weather_sample()
			else:
				Audio.play("ui_move", 0.0)))
	for t in [["Screen shake", "screen_shake"], ["Damage numbers", "damage_numbers"]]:
		var option: String = t[1]
		var b := UiKit.button("On" if Settings.get(option) else "Off")
		b.pressed.connect(func() -> void:
			Settings.set_option(option, not Settings.get(option))
			b.text = "On" if Settings.get(option) else "Off"
			Audio.play("ui_select"))
		_row(col, t[0], b)
	_back = UiKit.button("Back")
	_back.alignment = HORIZONTAL_ALIGNMENT_CENTER
	_back.pressed.connect(close)
	col.add_child(_back)
	hide()


func _display_text() -> String:
	if Settings.web:
		return "Full screen on / off"
	return "%s   (F11)" % ("Full screen" if Settings.fullscreen else "Window")


func _row(col: Container, text: String, widget: Control) -> void:
	var row := HBoxContainer.new()
	var l := UiKit.label(text)
	l.custom_minimum_size = Vector2(120, 18)
	row.add_child(l)
	widget.size_flags_horizontal = Control.SIZE_EXPAND_FILL
	row.add_child(widget)
	col.add_child(row)


func open() -> void:
	show()
	_first.grab_focus()


func close() -> void:
	hide()
	Audio.play("ui_select")
	closed.emit()


func _unhandled_input(event: InputEvent) -> void:
	if visible and (event.is_action_pressed("ui_cancel") or event.is_action_pressed("pause")):
		get_viewport().set_input_as_handled()
		close()
