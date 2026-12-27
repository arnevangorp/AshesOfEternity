class_name LevelComplete
extends Control
## Shown when a level is finished: go on to the next level, or save the game and stop.
## An option without an id is shown grey and cannot be chosen.

signal chosen(id: String)

var _buttons: Array[Button] = []


func _init() -> void:
	size = Vector2(640, 360)
	process_mode = Node.PROCESS_MODE_ALWAYS


## No other menu may open on top of this one.
func _input(event: InputEvent) -> void:
	for a in ["pause", "full_map", "inventory"]:
		if InputMap.has_action(a) and event.is_action(a) and not event.is_action("ui_accept"):
			get_viewport().set_input_as_handled()
			return


func open(title: String, note: String, options: Array, wide := 300) -> void:
	var shade := ColorRect.new()
	shade.color = Color(0.07, 0.05, 0.12, 0.62)
	shade.size = size
	add_child(shade)
	var box := VBoxContainer.new()
	box.position = Vector2((640 - wide) / 2.0, 84)
	box.size = Vector2(wide, 190)
	box.add_theme_constant_override("separation", 8)
	add_child(box)
	for row: Array in [[title, UiKit.HEADING, 32, UiKit.ACCENT], [note, UiKit.BODY, 16, Color("f1e6d6")]]:
		var l := Label.new()
		l.text = row[0]
		l.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
		l.autowrap_mode = TextServer.AUTOWRAP_WORD
		l.custom_minimum_size.x = wide
		UiKit.style(l, row[1], row[2], row[3])
		box.add_child(l)
	for o: Array in options:
		var b := UiKit.button(o[1], UiKit.HEADING, 18)
		b.pressed.connect(func() -> void:
			Audio.play("ui_select")
			chosen.emit(o[0]))
		box.add_child(b)
		b.alignment = HORIZONTAL_ALIGNMENT_CENTER
		if o[0] == "":
			b.disabled = true
			b.focus_mode = Control.FOCUS_NONE
		else:
			_buttons.append(b)
	modulate.a = 0.0
	create_tween().tween_property(self, "modulate:a", 1.0, 0.4)
	_buttons[0].grab_focus()
