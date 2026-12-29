extends Control
## Home screen: New Game, Continue, Map, Test Room, Settings, Quit.
## Continue goes straight into the next level. The map is for going back to places you know.

@onready var items: VBoxContainer = $Items
@onready var settings_panel: Control = $SettingsPanel
@onready var hint: Label = $Hint
@onready var fade: ColorRect = $Fade

var _buttons: Dictionary = {}
var _sure := false
var map: WorldMap


func _ready() -> void:
	Audio.music("music_menu")
	var has_save := Game.has_save()
	Game.load_progress()
	for def in [["new_game", "New Game"], ["continue", "Continue"], ["map", "Map"], ["test_room", "Test Room"], ["settings", "Settings"], ["discord", "Discord"], ["quit", "Quit"]]:
		var b := UiKit.button(String(def[1]).to_upper(), UiKit.HEADING, 18)
		for s in ["hover", "pressed", "focus", "hover_pressed"]:
			b.add_theme_stylebox_override(s, b.get_theme_stylebox("normal"))
		b.add_theme_color_override("font_focus_color", Color("fff6e4"))
		b.pressed.connect(_on_pressed.bind(def[0]))
		b.focus_entered.connect(_on_focus.bind(def[0]))
		items.add_child(b)
		_buttons[def[0]] = b
	if not has_save:
		for id in ["continue", "map"]:
			_buttons[id].disabled = true
			_buttons[id].focus_mode = Control.FOCUS_NONE
			_buttons[id].add_theme_color_override("font_disabled_color", Color("83779c"))
	if Game.is_release():
		_buttons["test_room"].hide()
	if OS.has_feature("web"):
		_buttons["quit"].hide()
	UiKit.style(hint, UiKit.BODY, 16, Color("d8cde6"))
	hint.add_theme_constant_override("outline_size", 4)
	if Game.is_beta():      # so everybody who finds a mistake can say in which version
		var mark := Label.new()
		mark.text = "Beta %s" % ".".join(String(ProjectSettings.get_setting("application/config/version")).split(".").slice(0, 2))
		UiKit.style(mark, UiKit.BODY, 16, Color("a99bbf"))
		mark.add_theme_constant_override("outline_size", 4)
		mark.position = Vector2(8, 340)
		add_child(mark)
		move_child(mark, fade.get_index())
	settings_panel.closed.connect(func() -> void:
		items.show()
		$Title.show()
		_buttons["settings"].grab_focus())
	map = WorldMap.new()
	add_child(map)
	move_child(map, fade.get_index())
	map.closed.connect(func() -> void: Audio.music("music_menu"); _buttons[_map_from].grab_focus())
	map.chosen.connect(func(row: Dictionary) -> void:
		map.close()
		_leave(func() -> void: Game.change_scene(row.scene)))
	(_buttons["continue"] if has_save else _buttons["new_game"]).grab_focus()
	fade.color.a = 1.0
	create_tween().tween_property(fade, "color:a", 0.0, 0.7)


## The button that opened the map gets the focus back.
var _map_from := "map"


func _open_map(from: String, note := "") -> void:
	_map_from = from
	Audio.music("music_map")
	map.open("", note)


## What Continue will do, in words.
func _continue_hint() -> String:
	if Game.quest_place() != "":
		return "Go back to where you stopped"
	var next := Game.next_level()
	if Game.is_beta() and next.scene == "":
		return Game.beta.done
	if next.is_empty():
		return "You finished the story. Choose a level on the map"
	return "Go on with %s" % Game.level_title(next) if next.scene != "" else ((Errands.words.end_note if Errands.step() == Errands.Step.CHIEF else Errands.words.map_hint) if Errands.is_on() and not Errands.row().is_empty() and Errands.step() < Errands.Step.DONE else "You finished this island. Choose any place on the map")


func _on_focus(id: String) -> void:
	_sure = false
	hint.text = {
		"new_game": "See how it began, then start in the village",
		"continue": _continue_hint(),
		"map": "Look at the world and go back to any place you know",
		"test_room": "Try every enemy and weapon. Does not touch your save",
		"settings": "Display, sound and gameplay options",
		"discord": "Talk about the game. Opens your browser",
		"quit": "Close the game",
	}[id]


func _on_pressed(id: String) -> void:
	Audio.play("ui_select", 0.0)
	match id:
		"new_game":
			if Game.has_save() and not _sure:
				_sure = true
				hint.text = "This erases your save. Press again to start over"
				Audio.play("deny")
				return
			_leave(Game.new_game)
		"test_room":
			_leave(func() -> void: Game.change_scene(Game.TEST_ROOM_SCENE))
		"continue":
			if Game.quest_place() != "" or Game.can_play(Game.next_level()):
				_leave(Game.continue_game)
			else:
				_open_map("continue", Game.beta.map if Game.is_beta() else "The other islands come later. Every place here is open to you")
		"map":
			_open_map("map")
		"settings":
			items.hide()
			$Title.hide()
			settings_panel.open()
		"discord":
			OS.shell_open(Game.DISCORD)
		"quit":
			get_tree().quit()


func _leave(then: Callable) -> void:
	items.process_mode = Node.PROCESS_MODE_DISABLED
	var t := create_tween()
	t.tween_property(fade, "color:a", 1.0, 0.45)
	t.tween_callback(then)
