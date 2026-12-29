extends Control
## Controls list with key caps, using the names printed on the player's own keyboard.
## Shown in the rest area, tucked away in the arena. The toggle key overrides that either way.

const ROWS := [
	[["move_up", "move_left", "move_down", "move_right"], "move (or arrow keys)"],
	[["sprint"], "hold to sprint"],
	[["attack"], "attack (or click)", ["attack"], "hold: stronger blow"],
	[["ability"], "fire gauntlet (or right click)"],
	[["potion_health"], "healing potion", ["potion_mana"], "mana potion"],
	[["next_weapon"], "change weapon", ["interact"], "interact"],
	[["enemy_menu"], "choose enemy", ["next_enemy"], "next enemy"],
	[["reset_room"], "reset room", ["toggle_ai"], "enemy AI on/off"],
	[["hurt_self"], "hurt yourself", ["refill"], "refill"],
	[["lineup"], "line-up", ["next_hud"], "HUD design"],
	[["next_weather"], "weather", ["toggle_help"], "show/hide this"],
	[["pause"], "menu"],
]
## What a story level needs.
const SHORT := [
	[["move_up", "move_left", "move_down", "move_right"], "move (or arrow keys)"],
	[["sprint"], "hold to sprint"],
	[["attack"], "attack (or click)", ["attack"], "hold: stronger blow"],
	[["ability"], "special of some weapons"],
	[["potion_health"], "healing potion", ["potion_mana"], "mana potion"],
	[["next_weapon"], "change weapon", ["interact"], "interact"],
	[["inventory"], "inventory", ["full_map"], "map"],
	[["pause"], "menu"],
]
const WIDTH := 236.0
const LINE := 14.0

var in_arena := false
var short_list := false
var _override := 0   # 0 automatic, 1 shown, -1 hidden
var _alpha := 1.0


func toggle() -> void:
	_override = -1 if _alpha > 0.5 else 1


func _process(delta: float) -> void:
	var wanted := 1.0 if _override == 1 or (_override == 0 and not in_arena) else 0.0
	_alpha = move_toward(_alpha, wanted, delta * 5.0)
	modulate.a = _alpha
	queue_redraw()


func _draw() -> void:
	if _alpha <= 0.0:
		return
	var rows: Array = SHORT if short_list else ROWS
	var h := rows.size() * LINE + 9.0
	draw_rect(Rect2(0, 0, WIDTH, h), Color(0.43, 0.38, 0.54, 0.6))
	draw_rect(Rect2(1, 1, WIDTH - 2, h - 2), Color(0.106, 0.086, 0.157, 0.88))
	var y := 5.0
	for row: Array in rows:
		var x := 6.0
		for i in range(0, row.size(), 2):
			if i > 0:
				x = 124.0
			for action: String in row[i]:
				x = draw_key(self, Vector2(x, y + 1), Game.key_name(action)) + 2.0
			draw_string(UiKit.BODY, Vector2(x + 2.0, y + 11.0), row[i + 1], HORIZONTAL_ALIGNMENT_LEFT, -1, 16, Color("d6cce4"))
		y += LINE


## Draws a small key cap and returns the x position after it.
static func draw_key(ci: CanvasItem, at: Vector2, text: String) -> float:
	var w := maxf(9.0, UiKit.SMALL.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, 8).x + 5.0)
	ci.draw_rect(Rect2(at + Vector2(0, 1), Vector2(w, 10)), Color("6f6189"))
	ci.draw_rect(Rect2(at, Vector2(w, 9)), Color("d8cde6"))
	var tw := UiKit.SMALL.get_string_size(text, HORIZONTAL_ALIGNMENT_LEFT, -1, 8).x
	ci.draw_string(UiKit.SMALL, at + Vector2(roundf((w - tw) / 2.0), 7), text, HORIZONTAL_ALIGNMENT_LEFT, -1, 8, Color("241d36"))
	return at.x + w
