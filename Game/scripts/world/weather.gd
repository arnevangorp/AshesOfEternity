class_name Weather
extends Node2D
## The weather of one place: sun, rain or thunderstorm. It is chosen when you enter and stays the same until you leave.
## Mostly the sun shines. The sound has its own volume in the settings. In the rain ogres hear you less.

const KINDS: Array[String] = ["sun", "rain", "storm"]
## How often each kind comes, out of 100.
const CHANCE := {"sun": 64, "rain": 23, "storm": 13}
## Colour over the whole place.
const TONE := {"sun": Color.WHITE, "rain": Color(0.74, 0.80, 0.93), "storm": Color(0.62, 0.67, 0.86)}
const DROPS := {"sun": 0, "rain": 170, "storm": 270}
## How far noise carries, 1 = as in the sun.
const HEARING := {"sun": 1.0, "rain": 0.65, "storm": 0.45}
const VIEW := Vector2(760, 520)
const FLASH := Color(1.5, 1.55, 1.7)

## Tests set this to have a fixed kind everywhere.
static var forced := ""

var kind := "sun"
## A place with its own sky: no clouds, no weather.
var still := false
## Places under a roof of rock (rectangles in the level): no rain falls there.
var dry: Array[Rect2] = []
var _tone := CanvasModulate.new()
var _drops: Array = []       # [point on the ground, seconds until it lands (below 0: splash), height it starts from]
var _clouds: Array = []
var _next_flash := 5.0
var _flash := 0.0
var _rolls: Array = []       # [seconds, sound]
var _inside := false


static func pick() -> String:
	if forced != "":
		return forced
	var n := randi() % 100
	for k in KINDS:
		n -= CHANCE[k]
		if n < 0:
			return k
	return "sun"


static func start(level: Node2D, p_kind: String, p_dry: Array[Rect2] = []) -> Weather:
	var w := Weather.new()
	w.kind = p_kind if p_kind in KINDS else "sun"
	w.still = p_kind == "none"
	w.dry = p_dry
	w.z_index = 28
	level.add_child(w)
	return w


func _ready() -> void:
	add_child(_tone)
	_apply()


func change(p_kind: String) -> void:
	kind = p_kind
	_apply()


func _apply() -> void:
	_tone.color = TONE[kind]
	_drops.clear()
	for i in int(DROPS[kind]):
		_drops.append([Vector2.INF, randf() * 0.5, 0.0])
	_clouds.clear()
	if kind == "sun" and not still:
		for i in 3:
			_clouds.append([Vector2(randf() * 3400.0 - 300.0, 300.0 + i * 560.0 + randf_range(-160.0, 160.0)), randf_range(0.8, 1.3), randi() % 3])
	_next_flash = randf_range(3.0, 7.0)
	_rolls.clear()
	Audio.weather({"sun": "", "rain": "rain", "storm": "storm"}[kind])


func _exit_tree() -> void:
	Audio.weather("")
	Audio.muffle(false)


func is_wet() -> bool:
	return kind != "sun"


func _process(delta: float) -> void:
	var level := get_tree().current_scene as Level
	var inside := level != null and level.inside != null
	if inside != _inside:
		_inside = inside
		Audio.muffle(inside)
		visible = not inside
	_flash = maxf(0.0, _flash - delta * 2.6)
	# two short blinks, then dark again
	var light := 0.0 if _flash <= 0.0 else (1.0 if fmod(_flash, 0.5) > 0.22 else 0.35) * minf(1.0, _flash * 1.6)
	_tone.color = Color.WHITE if _inside else Color(TONE[kind]).lerp(FLASH, light * 0.75)
	if kind == "storm":
		_storm(delta)
	for r: Array in _rolls.duplicate():
		r[0] -= delta
		if r[0] <= 0.0:
			_rolls.erase(r)
			Audio.thunder(r[1])
	if is_wet():
		_rain(delta)
	else:
		for c: Array in _clouds:
			c[0].x += delta * 9.0
			if c[0].x > 3700.0:
				c[0].x = -500.0
	queue_redraw()


func _storm(delta: float) -> void:
	_next_flash -= delta
	if _next_flash > 0.0:
		return
	_next_flash = randf_range(7.0, 17.0)
	if randf() < 0.55:
		_flash = 1.0
		_rolls.append([randf_range(0.25, 0.9), ["thunder_a", "thunder_b"].pick_random()])
	else:
		_flash = 0.45
		_rolls.append([randf_range(1.4, 2.6), "thunder_far"])


func _middle() -> Vector2:
	return get_viewport().get_canvas_transform().affine_inverse() * (Vector2(get_viewport_rect().size) / 2.0)


func _rain(delta: float) -> void:
	var view := Rect2(_middle() - VIEW / 2.0, VIEW)
	for d: Array in _drops:
		d[1] -= delta
		if d[1] < -0.16 or not view.has_point(d[0]):
			d[0] = view.position + Vector2(randf(), randf()) * VIEW
			d[1] = randf_range(0.12, 0.5)
			if dry.any(func(r: Rect2) -> bool: return r.has_point(d[0])):
				d[0] = Vector2.INF


func _draw() -> void:
	if not is_wet():
		_draw_clouds()
		return
	var fall := 760.0 if kind == "storm" else 620.0
	var slant := 0.42 if kind == "storm" else 0.2
	var length := 22.0 if kind == "storm" else 16.0
	for d: Array in _drops:
		if d[0] == Vector2.INF:
			continue
		if d[1] > 0.0:
			var h: float = d[1] * fall
			var at: Vector2 = (d[0] + Vector2(slant * h, -h)).round()
			var c := Color(1.05, 1.15, 1.4, 0.58)
			for i in 3:      # a streak of three steps, as thick as one big pixel
				draw_rect(Rect2((at + Vector2(slant, -1.0) * length * i / 3.0).round(), Vector2(2, roundf(length / 3.0) + 1.0)), Color(c, c.a * (1.0 - i * 0.28)))
		else:
			var k: float = -d[1] / 0.16
			var w := roundf(2.0 + k * 3.0) * 2.0
			var s := Color(1.1, 1.2, 1.45, 0.62 * (1.0 - k))
			draw_rect(Rect2((d[0] + Vector2(-w, -1)).round(), Vector2(4, 2)), s)
			draw_rect(Rect2((d[0] + Vector2(w - 4.0, -1)).round(), Vector2(4, 2)), s)
			if k < 0.5:
				draw_rect(Rect2((d[0] + Vector2(-1, -5)).round(), Vector2(2, 2)), s)


## Slow shadows of clouds on a sunny day, in big steps like everything else.
func _draw_clouds() -> void:
	const PUFFS := [[Vector2(0, 0), 150.0], [Vector2(120, -26), 110.0], [Vector2(-130, 22), 100.0], [Vector2(60, 40), 120.0]]
	var middle := _middle()
	for c: Array in _clouds:
		if absf(c[0].x - middle.x) > 900.0 or absf(c[0].y - middle.y) > 560.0:
			continue
		var rows := {}
		for p: Array in PUFFS:
			var r: float = p[1] * c[1]
			var y := -r * 0.5
			while y <= r * 0.5:
				var half := sqrt(maxf(0.0, 1.0 - pow(y / (r * 0.5), 2.0))) * r
				var row := int(roundf((p[0].y * c[1] + y) / 6.0))
				var a: float = p[0].x * c[1] - half
				var b: float = p[0].x * c[1] + half
				rows[row] = [minf(a, rows[row][0]), maxf(b, rows[row][1])] if rows.has(row) else [a, b]
				y += 6.0
		for row: int in rows:
			draw_rect(Rect2((c[0] + Vector2(rows[row][0], row * 6.0)).round(), Vector2(roundf(rows[row][1] - rows[row][0]), 6)), Color(0.10, 0.12, 0.30, 0.13))
