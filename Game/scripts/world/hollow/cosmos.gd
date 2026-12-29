class_name Cosmos
extends Node2D
## The place inside the star: no ground, only night above and below you, and you stand on it. A ring of light is the edge; nobody can leave it.
## Everything here has a reflection under its feet. In the second half the colours change, and at the very end the place gets smaller (shrink).

const RX := 540.0
const RY := 306.0

var size_now := 1.0
var people: Array[Node2D] = []
var active := false
var _t := 0.0
var _bits: Array = []
var _ripples: Array = []
var _step := 0.0
var _dark := CanvasModulate.new()
var _second := 0.0
@onready var first: Sprite2D = $First
@onready var second: Sprite2D = $Second


func _ready() -> void:
	z_index = -5
	_dark.color = Color.WHITE
	add_child(_dark)
	for i in 150:
		_bits.append([randf() * TAU, randf_range(0.10, 0.42), randf_range(0.10, 0.4)])
	second.modulate.a = 0.0


func is_inside(at: Vector2, share := 1.0) -> bool:
	return Vector2((at.x - position.x) / RX, (at.y - position.y) / RY).length() <= size_now * share


func pull_in(at: Vector2, share := 1.0) -> Vector2:
	var d := Vector2((at.x - position.x) / RX, (at.y - position.y) / RY)
	if d.length() <= size_now * share:
		return at
	d = d.normalized() * size_now * share
	return position + Vector2(d.x * RX, d.y * RY)


func dim(to: Color, seconds: float) -> void:
	create_tween().tween_property(_dark, "color", to, seconds)


func shrink(to: float, seconds: float) -> void:
	create_tween().set_trans(Tween.TRANS_SINE).tween_property(self, "size_now", to, seconds)


## The sky comes on.
func light(from_dark: bool, seconds: float) -> void:
	if from_dark:
		first.modulate = Color.BLACK
	create_tween().tween_property(first, "modulate", Color.WHITE, seconds)


func change(seconds: float) -> void:
	create_tween().tween_property(second, "modulate:a", 1.0, seconds)
	create_tween().tween_property(self, "_second", 1.0, seconds)


func _physics_process(delta: float) -> void:
	if not active:
		return
	for p in people:
		if is_instance_valid(p):
			p.position = pull_in(p.position, 0.985)
	var you: Node2D = people[0]
	if you is Player and you.velocity.length() > 30.0:
		_step -= delta * you.velocity.length() / 60.0
		if _step <= 0.0:
			_step = 1.0
			_ripples.append([you.position, 0.0])


func _process(delta: float) -> void:
	if not active:
		return
	_t += delta
	for r: Array in _ripples:
		r[1] += delta
	_ripples = _ripples.filter(func(r: Array) -> bool: return r[1] < 0.8)
	queue_redraw()


func _draw() -> void:
	if not active:
		return
	var on: float = first.modulate.r
	# far below something still turns
	for b: Array in _bits:
		var a: float = b[0] + _t * b[2] / (b[1] * 2.6)
		var p := Vector2(cos(a) * b[1] * RX, sin(a) * b[1] * RY).round()
		draw_rect(Rect2((p / 2.0).round() * 2.0, Vector2(2, 2)), Color(0.78, 0.6, 1.0, on * (0.75 - b[1])))
	# the edge
	var n := 320
	var glow := Color("b070ee").lerp(Color("ff9ae6"), _second)
	for i in n:
		var a := TAU * i / n
		var w := 0.55 + 0.45 * sin(a * 9.0 + _t * 1.7) * sin(a * 4.0 - _t * 1.1)
		var p := (Vector2(cos(a) * RX, sin(a) * RY) * size_now / 2.0).round() * 2.0
		var h := roundf((12.0 + 34.0 * w) / 2.0) * 2.0
		draw_rect(Rect2(p - Vector2(4, h), Vector2(8, h)), Color(glow, 0.15 * on))
		draw_rect(Rect2(p - Vector2(4, h * 0.45), Vector2(8, h * 0.45)), Color(glow, 0.2 * on))
		draw_rect(Rect2(p - Vector2(4, 2), Vector2(8, 4)), Color(glow.lightened(0.45), (0.65 + 0.35 * w) * on))
	for r: Array in _ripples:
		PixelShapes.ring(self, r[0] - position, 6.0 + r[1] * 34.0, Color(0.75, 0.6, 1.0, 0.5 * (1.0 - r[1] / 0.8)), 2.0, 0.42)
	for p in people:
		_mirror(p)


## The picture of somebody upside down under his feet, every third line missing.
func _mirror(who: Node2D) -> void:
	var v: AnimatedSprite2D = who.get("visual")
	if v == null or not who.visible or not v.visible:
		return
	var tex := v.sprite_frames.get_frame_texture(v.animation, v.frame)
	var s := tex.get_size()
	var o := v.offset - (s / 2.0 if v.centered else Vector2.ZERO)
	var a := 0.22 * who.modulate.a
	draw_set_transform(who.position - position + Vector2(roundf(sin(_t * 2.6) * 1.4), 2.0 - v.position.y), 0.0, Vector2(v.scale.x, -v.scale.y))
	var y := 0.0
	var foot := -o.y
	while y < s.y:
		if foot - y < 74.0:
			draw_texture_rect_region(tex, Rect2(o.x + (s.x if v.flip_h else 0.0), o.y + y, -s.x if v.flip_h else s.x, 2.0), Rect2(0, y, s.x, 2.0), Color(0.7, 0.6, 1.0, a * clampf((74.0 - (foot - y)) / 74.0, 0.0, 1.0)))
		y += 3.0
	draw_set_transform(Vector2.ZERO)
