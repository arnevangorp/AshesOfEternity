class_name GameRoom
extends Node2D
## Everything a playable room shares: HUD, talking, prompts, pause menu, falling down and getting up, camera.
## TestRoom and Level build on this.

## The last thing somebody said to you, anywhere. The Echo on the shore of the third island says it back.
static var heard := ""
var _interact_target: Node2D
var _dialogue_done := Callable()
var _pages: Array = []
var _after_talk := Callable()
var _more := Label.new()
var inventory: Inventory
## A point the camera looks at during a scene. INF = the player.
var look_at_spot := Vector2.INF
var _look_now := Vector2(0, -20)
var _camera_at := Vector2.INF
## How far the camera leans toward a boss: part of the way, and at most so many pixels.
var lean := Vector2(0.4, 80.0)

@onready var world: Node2D = $World
@onready var player: Player = $World/Player
@onready var hud: Hud = $Hud
@onready var pause_menu: Control = $Menus/PauseMenu
@onready var prompt: Control = $Hud/Prompt
@onready var help: Control = $Hud/Help
@onready var dialogue: PanelContainer = $Hud/Dialogue
@onready var down_panel: Control = $Hud/DownPanel
@onready var fade: IrisFade = $Hud/Fade


func _ready() -> void:
	_style_labels()
	hud.bind(player)
	player.message.connect(hud.message)
	player.incapacitated.connect(func() -> void: down_panel.show())
	inventory = Inventory.new()
	$Menus.add_child(inventory)
	add_child(SteadyCamera.new(player))
	pause_menu.setup(pause_items())
	pause_menu.action.connect(_on_pause_action)
	_room_ready()
	fade.open_on(player_screen_position)


## Override: called when the shared parts are ready.
func _room_ready() -> void:
	pass


## Override: entries of the Esc menu as [id, text].
func pause_items() -> Array:
	return [["resume", "Resume"], ["settings", "Settings"], ["menu", "Return to the start screen"]]


## Override: what R does.
func retry() -> void:
	pass


## Override: called by the lily font.
func save_state() -> void:
	pass


func player_screen_position() -> Vector2:
	return player.get_global_transform_with_canvas().origin + Vector2(0, -28)


func leave_to(path: String) -> void:
	player.controls_enabled = false
	fade.close_on(player_screen_position, func() -> void: Game.change_scene(path))


func _style_labels() -> void:
	UiKit.style($Hud/Message, UiKit.BODY, 16, UiKit.ACCENT)
	$Hud/Message.add_theme_constant_override("outline_size", 4)
	dialogue.add_theme_stylebox_override("panel", UiKit.box())
	UiKit.style($Hud/Dialogue/Text/Name, UiKit.HEADING, 16, UiKit.ACCENT)
	UiKit.style($Hud/Dialogue/Text/Line, UiKit.BODY, 16)
	UiKit.style(_more, UiKit.BODY, 16, UiKit.MUTED)
	_more.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	_more.hide()
	$Hud/Dialogue/Text.add_child(_more)
	UiKit.style($Hud/DownPanel/Title, UiKit.HEADING, 32)
	UiKit.style($Hud/DownPanel/Sub, UiKit.BODY, 16, UiKit.MUTED)
	$Hud/DownPanel/Sub.text = "You cannot die. Press %s to rise again." % Game.key_name("reset_room")


func _unhandled_input(event: InputEvent) -> void:
	var view := get_viewport()      # a restart removes this room while the key is handled
	if event.is_action_pressed("pause"):
		if dialogue.visible:
			_close_dialogue()
		else:
			pause_menu.open()
	elif event.is_action_pressed("reset_room") and (player.state == Player.State.DOWN or can_always_reset()):
		retry()
	elif event.is_action_pressed("interact"):
		if dialogue.visible:
			_close_dialogue()
		elif _interact_target and player.controls_enabled and player.state == Player.State.MOVE:
			_interact_target.interact(self)
	elif event.is_action_pressed("inventory") and player.controls_enabled and player.state != Player.State.DOWN:
		inventory.open(player)
	elif not _room_input(event):
		return
	view.set_input_as_handled()


func can_always_reset() -> bool:
	return false


## Override: extra keys. Return true when the event was used.
func _room_input(_event: InputEvent) -> bool:
	return false


func _process(delta: float) -> void:
	# lean the camera toward a boss so its head stays on screen
	var look := Vector2(0, -20)
	if hud.boss and is_instance_valid(hud.boss):
		var to: Vector2 = hud.boss.position + Vector2(0, -hud.boss.visual.body_size().y * 0.5) - player.position
		if to.length() < 420.0:
			look += (to * lean.x).limit_length(lean.y)
	if look_at_spot != Vector2.INF:
		look = look_at_spot - player.global_position
	if player.camera.position != _camera_at:      # somebody has put it somewhere else
		_look_now = player.camera.position
	_look_now = _look_now.lerp(look, 1.0 - exp(-4.0 * delta))
	player.camera.position = _look_now + player.smooth_position() - player.global_position
	_camera_at = player.camera.position
	_interact_target = null
	var best := 1.0
	for n: Node2D in get_tree().get_nodes_in_group("interactable"):
		var d := n.global_position.distance_to(player.global_position) / float(n.get("reach") if n.get("reach") != null else 34.0)
		if d < best and n.prompt() != "":
			best = d
			_interact_target = n
	prompt.visible = _interact_target != null and not dialogue.visible and player.controls_enabled and player.state != Player.State.DOWN
	if prompt.visible:
		prompt.show_action("interact", _interact_target.prompt())
	if dialogue.visible and player.velocity.length() > 30.0:
		if not _pages.is_empty():      # walked away in the middle: nothing was agreed
			_after_talk = Callable()
			_pages = []
		_close_dialogue()


## A talk of several pages. done is only called when the last page was read.
func talk(who: Node2D, pages: Array, done := Callable()) -> void:
	_pages = pages.duplicate()
	_after_talk = done
	who.set_talking(true)
	_next_page(who)


func _next_page(who: Node2D) -> void:
	if _pages.is_empty():
		if is_instance_valid(who):
			who.set_talking(false)
		var done := _after_talk
		_after_talk = Callable()
		if done.is_valid():
			done.call()
		return
	var line: String = _pages.pop_front()
	if who.speaker() != "The Echo":
		heard = line
	_more.text = "%s  next" % Game.key_name("interact")
	show_dialogue(who.speaker(), line, _next_page.bind(who))
	_more.visible = not _pages.is_empty()


func show_dialogue(speaker: String, line: String, on_close := Callable()) -> void:
	$Hud/Dialogue/Text/Name.text = speaker
	$Hud/Dialogue/Text/Name.visible = speaker != ""
	$Hud/Dialogue/Text/Line.text = line
	_dialogue_done = on_close
	_more.hide()
	dialogue.show()
	# long lines need more room: the box grows upward and stays on the screen
	await get_tree().process_frame
	dialogue.reset_size()
	dialogue.size.x = 456.0
	dialogue.position.y = 352.0 - dialogue.size.y


func _close_dialogue() -> void:
	if dialogue.visible:
		dialogue.hide()
		if _dialogue_done.is_valid():
			_dialogue_done.call()


func _on_pause_action(id: String) -> void:
	match id:
		"retry":
			retry()
		"inventory":
			inventory.open(player)
		"menu":
			leave_to(Game.MENU_SCENE)
