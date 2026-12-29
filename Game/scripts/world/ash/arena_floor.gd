class_name ArenaFloor
extends Node2D
## The floor of the round hall in the volcano. When the Magma Knight stops being careful it breaks open: lava in the cracks, columns of lava around him.
## Half beaten it stays that way, the outer ring keeps burning, and it gets darker.

const COLORS := [Color("7a2430"), Color("ff7a26"), Color("ffb84a"), Color("fff0a8")]
const SPOKES := 9
const HOT := 3.0            # what it costs to stand in a crack, twice a second

var outer := Vector2(574, 304)
var inner := Vector2(294, 156)
## How far the cracks have run, 0..1. In the film they start at his sword, afterwards they lie between the two rings.
var grown := 0.0
var from_middle := false
## Where the cracks begin in the film: at his sword, seen from the middle.
var origin := Vector2.ZERO
## Columns of lava, 0..1.
var spout := 0.0
var _t := 0.0
var _hurt := 0.0
var _lines: Array[PackedVector2Array] = []
var _ring: FireRing
var _dark: CanvasModulate


func _ready() -> void:
	z_index = -2
	seed(11)
	for i in SPOKES:
		var a := TAU * i / SPOKES + 0.35
		var line := PackedVector2Array()
		for k in 25:
			var u := k / 24.0
			var p := (Vector2.from_angle(a + 0.12 * u) * outer * u * 0.985)
			line.append((p + Vector2(randf_range(-8, 8), randf_range(-5, 5)) * minf(1.0, k * 0.4)).round())
		_lines.append(line)
	randomize()
	_dark = CanvasModulate.new()
	add_child(_dark)


## The dark edge of the hall is darkened along with it, so half of what you see here is enough.
func dim(to: Color, seconds: float) -> void:
	create_tween().tween_property(_dark, "color", to, seconds)


## How the hall looks in the second half.
func break_open(at_once := false) -> void:
	from_middle = false
	grown = 1.0
	spout = 0.0
	dim(Color(0.93, 0.85, 0.88), 0.1 if at_once else 0.8)
	if _ring == null:
		_ring = FireRing.light(get_parent(), position, outer, 0.1 if at_once else 0.5, 1.0, 9.0, true)


func calm() -> void:
	if _ring:
		_ring.put_out()
		_ring = null
	dim(Color.WHITE, 1.5)


func _process(delta: float) -> void:
	_t += delta
	_hurt -= delta
	if grown >= 1.0 and not from_middle and _ring and _hurt <= 0.0:
		var player: Player = get_tree().get_first_node_in_group("player")
		if player and not player.is_lava_proof():
			var at := player.global_position - global_position
			for line in _lines:
				for k in range(12, 24):
					if Geometry2D.get_closest_point_to_segment(at, line[k], line[k + 1]).distance_to(at) < 6.0:
						_hurt = 0.7
						player.take_hit(HOT, Vector2.ZERO)
						queue_redraw()
						return
	queue_redraw()


func _draw() -> void:
	if grown <= 0.0:
		return
	for i in SPOKES:
		var a := 0 if from_middle else 12
		var b := clampi(int(lerpf(float(a), 25.0, grown)), a + 2, 25)
		var part := _lines[i].slice(a, b)
		if from_middle:
			for k in part.size():
				part[k] += (origin * maxf(0.0, 1.0 - k / 14.0)).round()
		for w in 3:
			draw_polyline(part, COLORS[2 if w == 2 and (int(_t * 9.0) + i) % 3 == 0 else w if w < 2 else 3], [11.0, 7.0, 3.0][w])
	if spout > 0.0:
		for i in 12:
			var p := (Vector2.from_angle(TAU * i / 12.0 + 0.2) * inner * 0.95).round()
			var h := roundf(spout * (140.0 + 40.0 * sin(_t * 13.0 + i * 2.0)) / 2.0) * 2.0
			for w in 3:
				var half: float = [10.0, 6.0, 2.0][w]
				draw_rect(Rect2(p.x - half, p.y - h * [1.0, 0.93, 0.8][w], half * 2.0, h * [1.0, 0.93, 0.8][w]), COLORS[w if w < 2 else 3])
