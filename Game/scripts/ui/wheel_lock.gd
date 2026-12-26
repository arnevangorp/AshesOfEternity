class_name WheelLock
extends Control
## The lock on the wanderer's wardrobe: four wheels with little pictures. Left and right choose a wheel, up and down turn it.

signal opened
signal closed

const TEX := preload("res://assets/environment/missions/wheels.png")
const NAMES := ["well", "bee", "bell", "star", "fish", "moth", "anvil", "lily"]
const RIGHT := [0, 1, 2, 3]
const CELL := 18
const AT := Vector2(188, 112)      # first wheel
const STEP := 68.0
const WHEEL := Vector2(60, 108)
static var wheels: Array = [4, 6, 7, 5]      # stays as you left it
var _on := 0
var _t := 0.0
var _turn := [0.0, 0.0, 0.0, 0.0]
var _wrong := 0.0
var _open := 0.0
var _done := false


func _init() -> void:
	size = Vector2(640, 360)


func _input(event: InputEvent) -> void:
	if _done:
		return
	var used := true
	if event is InputEventMouseButton and event.pressed and event.button_index == MOUSE_BUTTON_LEFT:
		var p := get_global_transform_with_canvas().affine_inverse() * (event as InputEventMouseButton).position
		for i in 4:
			var r := Rect2(AT + Vector2(i * STEP, 0), WHEEL)
			if r.grow_individual(2, 16, 2, 16).has_point(p):
				_on = i
				_spin(-1 if p.y < r.get_center().y else 1)
		if Rect2(256, 262, 128, 24).has_point(p):
			_try()
	elif event.is_action_pressed("move_left") or event.is_action_pressed("ui_left"):
		_on = posmod(_on - 1, 4)
		Audio.play("ui_move", 0.0)
	elif event.is_action_pressed("move_right") or event.is_action_pressed("ui_right"):
		_on = posmod(_on + 1, 4)
		Audio.play("ui_move", 0.0)
	elif event.is_action_pressed("move_up") or event.is_action_pressed("ui_up"):
		_spin(-1)
	elif event.is_action_pressed("move_down") or event.is_action_pressed("ui_down"):
		_spin(1)
	elif event.is_action_pressed("interact") or event.is_action_pressed("ui_accept"):
		_try()
	elif event.is_action_pressed("pause"):
		_done = true
		closed.emit()
		queue_free()
	else:
		used = event is InputEventKey or event is InputEventMouseButton
	if used:
		get_viewport().set_input_as_handled()


func _spin(by: int) -> void:
	wheels[_on] = posmod(wheels[_on] + by, NAMES.size())
	_turn[_on] = float(by)
	Audio.play("chain", 0.1)


func _try() -> void:
	if wheels != RIGHT:
		_wrong = 0.6
		Audio.play("deny")
		return
	_done = true
	Audio.play("unlock", 0.0)
	await get_tree().create_timer(1.0).timeout
	opened.emit()
	queue_free()


func _process(delta: float) -> void:
	_t += delta
	_wrong = maxf(0.0, _wrong - delta)
	if _done:
		_open += delta
	for i in 4:
		_turn[i] = move_toward(_turn[i], 0.0, delta * 7.0)
	queue_redraw()


func _draw() -> void:
	draw_rect(Rect2(0, 0, 640, 360), Color(0.07, 0.055, 0.11, 0.72))
	var x := roundf(sin(_t * 60.0) * 3.0) if _wrong > 0.3 else 0.0
	var board := Rect2(164 + x, 84, 312, 164)
	draw_rect(board.grow(4), Color("2a1c28"))
	draw_rect(board, Color("6e4c40"))
	draw_rect(Rect2(board.position, Vector2(board.size.x, 3)), Color("a87a58"))
	for i in 5:
		draw_rect(Rect2(board.position + Vector2(0, 30 + i * 28), Vector2(board.size.x, 1)), Color("55382f"))
	for i in 4:
		var at := AT + Vector2(i * STEP + x, 0)
		draw_rect(Rect2(at, WHEEL).grow(4), Color("d9b06a") if i == _on and not _done else Color("8a6a4c"))
		draw_rect(Rect2(at, WHEEL).grow(2), Color("2a1c28"))
		draw_rect(Rect2(at, WHEEL), Color("cbbba6"))
		for k in range(-2, 3):
			var y: float = WHEEL.y / 2.0 + (k + _turn[i]) * 38.0
			var n := posmod(wheels[i] + k, NAMES.size())
			var cut := Rect2(n * CELL, 0, CELL, CELL)
			var to := Rect2(at + Vector2(12, roundf(y) - 18.0), Vector2(36, 36))
			var top := maxf(0.0, at.y - to.position.y)      # stay inside the window
			var low := maxf(0.0, to.end.y - at.y - WHEEL.y)
			if top + low >= 36.0:
				continue
			cut.position.y += top / 2.0
			cut.size.y -= (top + low) / 2.0
			to.position.y += top
			to.size.y -= top + low
			draw_texture_rect_region(TEX, to, cut, Color.WHITE if absf(y - WHEEL.y / 2.0) < 14.0 else Color(1, 1, 1, 0.4))
		for k in 4:      # the wheel is round: darker above and below
			draw_rect(Rect2(at + Vector2(0, k * 6), Vector2(WHEEL.x, 6)), Color(0.16, 0.11, 0.16, 0.5 - k * 0.12))
			draw_rect(Rect2(at + Vector2(0, WHEEL.y - 6 - k * 6), Vector2(WHEEL.x, 6)), Color(0.16, 0.11, 0.16, 0.5 - k * 0.12))
		var mid := at + Vector2(0, WHEEL.y / 2.0)
		draw_rect(Rect2(mid + Vector2(0, -20), Vector2(WHEEL.x, 1)), Color("a04a50") if _wrong > 0.0 else Color("6fb488") if _done else Color("8a6a4c"))
		draw_rect(Rect2(mid + Vector2(0, 20), Vector2(WHEEL.x, 1)), Color("a04a50") if _wrong > 0.0 else Color("6fb488") if _done else Color("8a6a4c"))
	var words: String = Errands.words.note_wrong if _wrong > 0.0 else "His evening round. What came first, and what came last?"
	_centre(words, 78.0 - 12.0, Color("ffd9d0") if _wrong > 0.0 else Color("eae4f2"))
	_centre("%s  try the lock" % Game.key_name("interact"), 280.0, Color("f2c868"))
	_centre("Move keys turn the wheels     %s  step back" % Game.key_name("pause"), 302.0, Color("a79bbd"))


func _centre(text: String, y: float, c: Color) -> void:
	var w := UiKit.BODY.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16).x
	draw_string(UiKit.BODY, Vector2(roundf(320.0 - w / 2.0), y), text, HORIZONTAL_ALIGNMENT_LEFT, -1, 16, c)
