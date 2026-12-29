class_name LetterPaper
extends Control
## A letter, held in front of you. Everything waits until you fold it up.

signal closed

const SEAL := preload("res://assets/effects/seal_icon.png")
var _t := 0.0
var _hint := Label.new()
var _done := false


static func open(level: Level, lines: Array, seal := true) -> LetterPaper:
	var p := LetterPaper.new()
	p.size = Vector2(640, 360)
	level.get_node("Menus").add_child(p)
	level.player.controls_enabled = false
	level.player.velocity = Vector2.ZERO
	level.hud.set_quiet(true)
	p._write(lines, seal)
	Audio.play("ui_select")
	p.closed.connect(func() -> void:
		level.hud.set_quiet(false)
		level.player.controls_enabled = true)
	return p


func _write(lines: Array, seal: bool) -> void:
	var shade := ColorRect.new()
	shade.color = Color(0.05, 0.03, 0.1, 0.72)
	shade.size = size
	add_child(shade)
	var text := Label.new()
	text.text = "\n\n".join(lines)
	text.autowrap_mode = TextServer.AUTOWRAP_WORD
	UiKit.style(text, UiKit.BODY, 16, Color("46303f"))
	text.add_theme_constant_override("line_spacing", 0)
	text.size = Vector2(392, 10)
	var high := UiKit.BODY.get_multiline_string_size(text.text, HORIZONTAL_ALIGNMENT_LEFT, 392, 16).y
	high = minf(high, 296.0)
	var paper := Paper.new()
	paper.size = Vector2(436, high + 40.0)
	paper.position = Vector2(102, roundf((346.0 - paper.size.y) * 0.5))
	add_child(paper)
	text.position = Vector2(22, 18)
	paper.add_child(text)
	if seal:
		var s := TextureRect.new()
		s.texture = SEAL
		s.position = paper.size - Vector2(40, 36)
		paper.add_child(s)
	_hint.text = LettersQuest.words_().closing % Game.key_name("interact")
	UiKit.style(_hint, UiKit.BODY, 16, Color("e8d9c4"))
	_hint.position = Vector2(102, minf(paper.position.y + paper.size.y + 1.0, 340.0))
	_hint.size.x = 436
	_hint.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	_hint.modulate.a = 0.0
	add_child(_hint)
	modulate.a = 0.0
	create_tween().tween_property(self, "modulate:a", 1.0, 0.35)


func _process(delta: float) -> void:
	_t += delta
	_hint.modulate.a = clampf(_t - 1.2, 0.0, 1.0)


func _input(event: InputEvent) -> void:
	if _done:
		return
	var fold := event.is_action_pressed("interact") or event.is_action_pressed("attack") or event.is_action_pressed("pause")
	if event is InputEventKey or event is InputEventMouseButton or event is InputEventJoypadButton or event is InputEventAction:
		get_viewport().set_input_as_handled()
	if fold and _t > 0.6:
		_done = true
		Audio.play("ui_select")
		var go := create_tween()
		go.tween_property(self, "modulate:a", 0.0, 0.2)
		go.tween_callback(func() -> void:
			closed.emit()
			queue_free())


class Paper extends Control:
	func _draw() -> void:
		draw_rect(Rect2(4, 5, size.x, size.y), Color(0, 0, 0, 0.35))
		draw_rect(Rect2(Vector2.ZERO, size), Color("d6c2b4"))
		draw_rect(Rect2(2, 2, size.x - 4, size.y - 4), Color("efe2c8"))
		draw_rect(Rect2(2, 2, size.x - 4, 2), Color("fffaea"))
		for y: float in [size.y / 3.0, size.y * 2.0 / 3.0]:      # it was folded for a very long time
			draw_rect(Rect2(2, roundf(y), size.x - 4, 2), Color("e2d2ba"))
