class_name LavaPour
extends Node2D
## The film in the middle of the last fight of the island: all the lava of the mountain comes down on him, gets cold and black, cracks, and breaks open (open()).

const HOT := [Color("c8401e"), Color("f07a2a"), Color("ffb545"), Color("fff0b0")]
const ROCK := [Color("150f1f"), Color("241a30"), Color("3a2740"), Color("573850"), Color("7d5668")]
const COLS := 34

enum Part { WAIT, FALL, STONE, GONE }

var part := Part.WAIT
var _t := 0.0
var _cracks: Array[PackedVector2Array] = []


func _ready() -> void:
	z_index = 3
	for i in 10:
		var a := randf() * TAU
		var p := Vector2(randf_range(-46, 46), randf_range(-120, -20))
		var line := PackedVector2Array([p])
		for j in 14:
			a += randf_range(-0.5, 0.5)
			p += Vector2.from_angle(a) * 5.0
			line.append(p.round())
		_cracks.append(line)


func fall() -> void:
	part = Part.FALL
	_t = 0.0
	Audio.play("fire")
	Audio.play("slam")


func cool() -> void:
	part = Part.STONE
	_t = 0.0
	Audio.play("fire_hit")


func open() -> void:
	z_index = -2      # he stands in it now
	part = Part.GONE
	_t = 0.0
	for i in 3:
		Burst.spawn(get_parent(), position + Vector2(0, -30 - i * 40), ROCK[2 + i], 36, 260.0)
	Burst.spawn(get_parent(), position + Vector2(0, -70), HOT[2], 80, 320.0, true)


## Half as wide as the heap is at this height.
func _wide(y: float) -> float:
	var k := clampf(-y / 156.0, 0.0, 1.0)
	return 88.0 * pow(1.0 - pow(k, 2.4), 0.6) + 4.0 * sin(y * 0.09 + 1.0) + 2.0 * sin(y * 0.3)


func _process(delta: float) -> void:
	_t += delta
	if part == Part.STONE and randf() < delta * 14.0:
		Burst.spawn(get_parent(), position + Vector2(randf_range(-60, 60), randf_range(-150, -60)), Color("cfc8da"), 1, 24.0)
	queue_redraw()


func _pool(size: float, tone: float) -> void:
	for i in 3:
		var c: Color = (HOT[i] as Color).lerp(ROCK[1 + i], tone)
		PixelShapes.disc(self, Vector2(0, 2), size * [1.0, 0.92, 0.7][i], c, 0.30)


func _draw() -> void:
	match part:
		Part.FALL:
			_pool(60.0 + 240.0 * smoothstep(0.1, 1.5, _t), 0.0)
			var low := minf(6.0, -620.0 + 620.0 * minf(1.0, pow(_t / 0.20, 2.0)) + 6.0)
			for i in COLS:
				var x := (i - COLS / 2.0) * 5.0
				var edge := absf(x) / (COLS * 2.5)
				var sway := 5.0 * sin(_t * 13.0 + i * 0.2)
				draw_rect(Rect2(roundf(x + sway * 0.4), -640.0, 5.0, low + 640.0 - edge * 6.0), HOT[0 if edge > 0.92 else 1 if edge > 0.76 else 2])
			for i in 46:                                                 # what is thicker and thinner in it
				var x := roundf((fmod(i * 47.3, COLS * 5.0 - 30.0)) - COLS * 2.5 + 12.0)
				var y := fmod(i * 131.0 + _t * 980.0, 660.0) - 640.0
				if y < low - 40.0:
					draw_rect(Rect2(x, roundf(y), 6.0 + i % 3 * 4.0, 30.0 + i % 5 * 10.0), HOT[3] if i % 3 else HOT[0])
			if _t > 0.2:
				for i in 11:
					var a := i / 5.0 - 1.0
					var h := (62.0 + 24.0 * sin(_t * 17.0 + i * 2.0)) * (1.0 - absf(a) * 0.4)
					draw_colored_polygon(PackedVector2Array([Vector2(a * 120.0 - 15.0, 6), Vector2(a * 150.0, 6.0 - h), Vector2(a * 120.0 + 15.0, 6)]), HOT[2 if i % 2 else 1])
		Part.STONE:
			var cold := smoothstep(0.0, 0.6, _t)
			_pool(300.0, cold)
			for j in range(0, 80):
				var y := -float(j) * 2.0
				var w := roundf(_wide(y) / 2.0) * 2.0
				if w < 2.0:
					continue
				for i in 5:                                              # light from the left
					var c: Color = (HOT[[2, 1, 1, 0, 0][i]] as Color).lerp(ROCK[4 - i], cold)
					draw_rect(Rect2(-w + w * 2.0 * [0.0, 0.10, 0.30, 0.58, 0.82][i] + 2.0 * sin(j * 0.7 + i), y, w * 2.0 * (1.0 - [0.0, 0.10, 0.30, 0.58, 0.82][i]) - 2.0 * sin(j * 0.7 + i), 2.0), c)
			var k := smoothstep(0.7, 1.5, _t)
			for line in _cracks:
				var n := int(line.size() * k)
				if n > 1:
					var part_ := line.slice(0, n)
					draw_polyline(part_, HOT[1], 6.0)
					draw_polyline(part_, HOT[3], 2.0)
		Part.GONE:
			if _t < 2.4:
				_pool(300.0 * clampf(2.4 - _t, 0.0, 1.0), 0.0)
