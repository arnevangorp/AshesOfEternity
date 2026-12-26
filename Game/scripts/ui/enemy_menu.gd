extends Control
## Enemy selection for the test room. The game is paused while it is open.

signal spawn_requested(id: String)
signal lineup_requested(region: String)
signal closed

var region_index := 0
var _list: VBoxContainer
var _title: Label
var _tabs: HBoxContainer


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	set_anchors_preset(Control.PRESET_FULL_RECT)
	var shade := ColorRect.new()
	shade.color = Color(0.06, 0.05, 0.1, 0.55)
	shade.set_anchors_preset(Control.PRESET_FULL_RECT)
	add_child(shade)
	var panel := UiKit.panel()
	panel.position = Vector2(330, 14)
	panel.custom_minimum_size = Vector2(298, 332)
	add_child(panel)
	var col := VBoxContainer.new()
	col.add_theme_constant_override("separation", 2)
	panel.add_child(col)
	_title = UiKit.label("", UiKit.HEADING, 18, UiKit.ACCENT)
	_title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	col.add_child(_title)
	_tabs = HBoxContainer.new()
	_tabs.alignment = BoxContainer.ALIGNMENT_CENTER
	col.add_child(_tabs)
	for i in Game.regions.size():
		var b := UiKit.button(str(i + 1))
		b.alignment = HORIZONTAL_ALIGNMENT_CENTER
		b.custom_minimum_size = Vector2(26, 18)
		b.focus_mode = Control.FOCUS_NONE
		b.pressed.connect(func() -> void: _show_region(i))
		_tabs.add_child(b)
	_list = VBoxContainer.new()
	_list.add_theme_constant_override("separation", 0)
	_list.size_flags_vertical = Control.SIZE_EXPAND_FILL
	col.add_child(_list)
	var foot := UiKit.label("Left / Right: chapter     Enter: spawn     Esc: close", UiKit.SMALL, 8, UiKit.MUTED)
	foot.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	col.add_child(foot)
	hide()


func open() -> void:
	show()
	get_tree().paused = true
	_show_region(region_index)


func close() -> void:
	hide()
	get_tree().paused = false
	closed.emit()


func _show_region(index: int) -> void:
	region_index = wrapi(index, 0, Game.regions.size())
	var region: Dictionary = Game.regions[region_index]
	_title.text = region.name
	_title.add_theme_color_override("font_color", Color(region.color))
	for i in _tabs.get_child_count():
		_tabs.get_child(i).add_theme_color_override("font_color", UiKit.ACCENT if i == region_index else UiKit.DIM)
	for c in _list.get_children():
		_list.remove_child(c)
		c.queue_free()
	if region.has("note"):
		var l := UiKit.label(region.note, UiKit.BODY, 16, UiKit.MUTED)
		l.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
		_list.add_child(l)
		return
	var first: Button = null
	for id in Game.enemy_order:
		var row: Dictionary = Game.enemies[id]
		if row.region != region.id:
			continue
		var b := UiKit.button(row.name)
		if row.role == "boss":
			b.add_theme_color_override("font_color", UiKit.ACCENT)
		var tag := UiKit.label("%s  %d" % [row.role, int(row.hp)], UiKit.SMALL, 8, UiKit.MUTED)
		b.tooltip_text = row.get("about", "")
		tag.set_anchors_preset(Control.PRESET_FULL_RECT)
		tag.offset_right = -6
		tag.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
		tag.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
		b.add_child(tag)
		b.pressed.connect(func() -> void:
			Audio.play("ui_select")
			close()
			spawn_requested.emit(id))
		_list.add_child(b)
		first = first if first else b
	var all := UiKit.button("Line up all of them (standing still)")
	all.add_theme_color_override("font_color", UiKit.MUTED)
	all.pressed.connect(func() -> void:
		Audio.play("ui_select")
		close()
		lineup_requested.emit(region.id))
	_list.add_child(all)
	first.grab_focus()


func _input(event: InputEvent) -> void:
	if not visible:
		return
	if event.is_action_pressed("ui_cancel") or event.is_action_pressed("enemy_menu"):
		get_viewport().set_input_as_handled()
		close()
	elif event.is_action_pressed("ui_left"):
		get_viewport().set_input_as_handled()
		_show_region(region_index - 1)
	elif event.is_action_pressed("ui_right"):
		get_viewport().set_input_as_handled()
		_show_region(region_index + 1)
