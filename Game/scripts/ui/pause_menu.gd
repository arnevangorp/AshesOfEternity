extends Control
## Esc menu. Each room says which entries it wants: setup([["resume", "Resume"], ...]).

signal action(id: String)

@onready var settings_panel: Control = $SettingsPanel
var _panel: PanelContainer
var _list: VBoxContainer
var _controls: Control
var _first: Button


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	var shade := ColorRect.new()
	shade.color = Color(0.06, 0.05, 0.1, 0.6)
	shade.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(shade)
	move_child(shade, 0)
	var center := CenterContainer.new()
	center.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(center)
	move_child(center, 1)
	_panel = UiKit.panel()
	_panel.custom_minimum_size = Vector2(200, 0)
	_panel.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	# menu and quest list stand in one row, so they can never lie on top of each other
	var row := HBoxContainer.new()
	row.add_theme_constant_override("separation", 8)
	center.add_child(row)
	_quest_panel = UiKit.panel()
	_quest_panel.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	_quest_panel.hide()
	row.add_child(_quest_panel)
	_quests = UiKit.label("", UiKit.BODY, 16, Color("e8d9c4"))
	_quests.custom_minimum_size = Vector2(210, 0)
	_quests.autowrap_mode = TextServer.AUTOWRAP_WORD
	_quest_panel.add_child(_quests)
	row.add_child(_panel)
	_list = VBoxContainer.new()
	_panel.add_child(_list)
	var t := UiKit.label("Paused", UiKit.HEADING, 18, UiKit.ACCENT)
	t.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_list.add_child(t)
	_controls = preload("res://scripts/ui/controls_help.gd").new()
	_controls.short_list = true
	_controls.position = Vector2(202, 106)
	_controls.hide()
	add_child(_controls)
	settings_panel.closed.connect(_back)
	hide()


func setup(items: Array) -> void:
	for def: Array in items:
		var b := UiKit.button(def[1])
		b.pressed.connect(_pressed.bind(def[0]))
		_list.add_child(b)
		_first = _first if _first else b


## A line under the title, used for the goal of a level.
var _note: Label


func set_note(text: String) -> void:
	if _note:
		_note.text = text
		return
	var l := UiKit.label(text, UiKit.BODY, 16)
	l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	l.custom_minimum_size = Vector2(240, 0)      # a long goal goes to the next line, the menu keeps its width
	l.autowrap_mode = TextServer.AUTOWRAP_WORD
	_note = l
	_list.add_child(l)
	_list.move_child(l, 1)


func _back() -> void:
	_controls.hide()
	_panel.show()
	_quest_panel.visible = _quests.text != "" and get_tree().current_scene is Level
	_first.grab_focus()


## The long quests: who a letter is for, and what comes next. Beside the menu, wherever you are.
var _quests: Label
var _quest_panel: PanelContainer


func _show_quests() -> void:
	var text := "" if Game.is_beta() else "\n\n".join([LettersQuest.note(), HouseQuest.note()].filter(func(t: String) -> bool: return t != ""))
	_quests.text = text


func open() -> void:
	show()
	_show_quests()
	get_tree().paused = true
	_back()


func close() -> void:
	hide()
	get_tree().paused = false


func _pressed(id: String) -> void:
	Audio.play("ui_select")
	_quest_panel.hide()
	if id == "settings":
		_panel.hide()
		settings_panel.open()
		return
	if id == "controls":
		_panel.hide()
		_controls.show()
		return
	close()
	action.emit(id)


func _unhandled_input(event: InputEvent) -> void:
	if not visible or settings_panel.visible:
		return
	if _controls.visible:
		if event.is_action_pressed("pause") or event.is_action_pressed("ui_accept") or event.is_action_pressed("interact"):
			get_viewport().set_input_as_handled()
			_back()
	elif event.is_action_pressed("pause"):
		get_viewport().set_input_as_handled()
		close()
