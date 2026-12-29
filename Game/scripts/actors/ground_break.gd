class_name GroundBreak
extends Node2D
## What a heavy blow does to the floor: a crack, dust, and pieces of the ground itself.
## The pieces have the colours of the very tile that was hit, and fly like that kind of ground: grass, earth, stone, wood or water.

const LIFE := 2.6
const MANY := 7                  # cracks that lie around at the same time
const PLAIN := [Color("a79fb6"), Color("8a819c"), Color("6d6482")]

static var _pictures: Dictionary = {}

var kind := "stone"
var colors: Array = PLAIN
var size := 1.0
var dir := Vector2.RIGHT
var _bits: Array = []            # [ground, height, speed over the ground, speed up, shape, colour, life]
var _dust: Array = []
var _slabs: Array = []            # pushed up around the hole: [place, shape, height, colour]
var _crack: Array = []           # [pixel, how dark, when it opens]
var _floor := Node2D.new()
var _t := 0.0


## `size` 0.5 = a chip, 1 = a greatsword, 1.3 = a maul.
static func hit(parent: Node2D, at: Vector2, p_dir: Vector2, p_size: float) -> GroundBreak:
	var g := GroundBreak.new()
	g.position = at.round()
	g.dir = p_dir
	g.size = p_size
	var look := look_at_ground(parent, parent.to_global(at))
	g.kind = look.kind
	g.colors = look.colors
	parent.add_child(g)
	var all := parent.get_tree().get_nodes_in_group("ground_breaks")
	if all.size() > MANY:
		all[0].queue_free()
	return g


## Kind of ground and three of its own colours (light, middle, dark) at a place in the world.
static func look_at_ground(from: Node, at: Vector2) -> Dictionary:
	var found: Array = []
	var place := ""
	for i in 14:
		var one := _pixel(from, at + Vector2((i % 5 - 2) * 5, (i / 5 - 1) * 5))
		if not one.is_empty():
			found.append(one[0])
			place = one[1] if place == "" or i == 7 else place
	if found.is_empty():
		return {"kind": "stone", "colors": PLAIN}
	found.sort_custom(func(a: Color, b: Color) -> bool: return a.get_luminance() > b.get_luminance())
	var c: Array = [found[found.size() / 6], found[found.size() / 2], found[found.size() - 1 - found.size() / 6]]
	c[2] = (c[2] as Color).darkened(0.18)
	var m: Color = c[1]
	var what := "stone"
	if place == "Water":
		what = "water"
	elif m.g > m.r * 1.04 and m.g > m.b * 1.04:
		what = "grass"
	elif place in ["Soil", "Earth", "Land"]:
		what = "earth"
	elif place == "Room" and m.r > m.b * 1.2:
		what = "wood"
	return {"kind": what, "colors": c}


static func _pixel(from: Node, at: Vector2) -> Array:
	var n := from
	while n != null and n is Node2D:
		var ground := n.get_node_or_null("Ground")
		if ground:
			for i in range(ground.get_child_count() - 1, -1, -1):
				var layer := ground.get_child(i) as TileMapLayer
				if layer == null or not layer.visible:
					continue
				var spot := layer.to_local(at)
				var cell := layer.local_to_map(spot)
				var source := layer.tile_set.get_source(layer.get_cell_source_id(cell)) as TileSetAtlasSource if layer.get_cell_source_id(cell) >= 0 else null
				if source == null:
					continue
				var part := source.get_tile_texture_region(layer.get_cell_atlas_coords(cell))
				var inside := spot - (layer.map_to_local(cell) - Vector2(part.size) / 2.0)
				var c := _color(source.texture, Vector2(part.position) + inside.clamp(Vector2.ZERO, Vector2(part.size) - Vector2.ONE))
				if c.a > 0.5:
					return [c, String(layer.name)]
		for name in ["Room", "Floor"]:
			var picture := n.get_node_or_null(name) as Sprite2D
			if picture and picture.texture:
				var spot := picture.to_local(at) - picture.offset + (picture.texture.get_size() / 2.0 if picture.centered else Vector2.ZERO)
				var c := _color(picture.texture, spot)
				if c.a > 0.5:
					return [c, name]
		n = n.get_parent()
	return []


static func _color(texture: Texture2D, at: Vector2) -> Color:
	if not _pictures.has(texture):
		_pictures[texture] = texture.get_image()
	var i: Image = _pictures[texture]
	if i == null or i.is_compressed() or at.x < 0 or at.y < 0 or at.x >= i.get_width() or at.y >= i.get_height():
		return Color(0, 0, 0, 0)
	return Color(i.get_pixelv(Vector2i(at)), i.get_pixelv(Vector2i(at)).a)


func _ready() -> void:
	add_to_group("ground_breaks")
	_floor.z_index = -9
	_floor.draw.connect(_draw_floor)
	add_child(_floor)
	if kind != "water":
		_make_crack()
		if size >= 0.8:
			for i in 7:
				var a := TAU * i / 7.0 + randf_range(-0.3, 0.3)
				_slabs.append([(Vector2(cos(a) * 11.0, sin(a) * 6.0) * size).round(), _slab(cos(a)), randf_range(0.0, 0.05), colors[randi() % 2]])
			_slabs.sort_custom(func(p: Array, q: Array) -> bool: return p[0].y < q[0].y)
	var many := roundi(14.0 * size)
	for i in many:
		var a := randf() * TAU
		var way := Vector2(cos(a), sin(a) * PixelShapes.GROUND) * randf_range(14, 58) + dir * randf_range(0, 34)
		var big := i < many * 0.45
		_bits.append([Vector2(randf_range(-7, 7), randf_range(-3, 3)) * size, 1.0, way * (0.7 if big else 1.0), randf_range(85, 165) * (0.75 + size * 0.25) * (0.85 if big else 1.15), _shape(big), colors[randi() % 2], randf_range(1.0, 1.8) if big else randf_range(0.6, 1.1)])
	for i in roundi(13 * size):
		var a := randf() * TAU
		_dust.append([Vector2(cos(a) * randf_range(3, 9), sin(a) * randf_range(1, 5)) * size, Vector2(cos(a) * randf_range(22, 62), sin(a) * 18.0 - 12.0), randi_range(3, 6), randf_range(0.35, 0.7)])


## A piece of ground as a little list of [pixel, light 0..2].
func _shape(big: bool) -> Array:
	var out: Array = []
	match kind:
		"water":
			return [[Vector2.ZERO, 0], [Vector2(0, 1), 1]] if big else [[Vector2.ZERO, 0]]
		"wood":
			var n := randi_range(5, 8) if big else randi_range(2, 4)
			var lean := randf_range(-0.7, 0.7)
			for x in n:
				out.append([Vector2(x - n / 2, roundf(x * lean)), 0 if x % 3 else 1])
				if big and x > 0 and x < n - 1:
					out.append([Vector2(x - n / 2, roundf(x * lean) + 1), 2])
			return out
		"grass":
			if not big:      # loose blades
				return [[Vector2(0, 0), 0], [Vector2(0, -1), 0], [Vector2(randi_range(-1, 1), -2), 1]]
	var w := randi_range(5, 9) if big else randi_range(2, 3)
	var h := randi_range(4, 6) if big else 2
	for y in h:
		var from := randi_range(0, 1) if y in [0, h - 1] and big else 0
		var to := w - (randi_range(0, 2) if y in [0, h - 1] and big else 0)
		for x in range(from, to):
			var light := 0 if y == 0 else 2 if y >= h - (2 if big else 1) or x == from and y > 1 else 1
			if kind == "grass" and big and y > 0:
				light = 1 if y == 1 and (x + w) % 3 else 3 if y < h - 1 else 4      # earth under the grass
			out.append([Vector2(x - w / 2, y - h), light])
	return out


## A broken plate that stands up, leaning away from the hole.
func _slab(lean: float) -> Array:
	var out: Array = []
	var w := roundi(randf_range(5, 8) * (0.7 + 0.3 * size))
	var h := roundi(randf_range(4, 7) * (0.7 + 0.3 * size))
	for y in h:
		var cut := randi_range(0, 2) if y == h - 1 else 0
		for x in range(cut, w - (1 if y >= h - 2 else 0)):
			var light := 0 if y >= h - 2 else 1 if x < w - 2 else 2
			if kind == "grass" and y < h - 2:
				light = 3 if x < w - 2 else 4
			out.append([Vector2(x - w / 2 + roundi(y * lean * 0.8), -y), light])
	return out


func _make_crack() -> void:
	var seen := {}
	# the hole
	var rx := 9.0 * size
	var ry := 4.5 * size
	for y in range(-int(ry) - 1, int(ry) + 2):
		for x in range(-int(rx) - 1, int(rx) + 2):
			var e := pow(x / rx, 2.0) + pow(y / ry, 2.0) + sin(x * 1.7 + y * 2.3) * 0.16
			if e < 1.0:
				seen[Vector2(x, y)] = true
				_crack.append([Vector2(x, y), 1.0 if e < 0.55 or y < 0 else 0.62, 0.0])
	var arms := 4 if size < 0.8 else 7
	for i in arms:
		var a := dir.angle() + TAU * i / arms + randf_range(-0.25, 0.25)
		var ahead := maxf(0.0, cos(a - dir.angle()))
		var long := (6.0 + 16.0 * ahead) * size * randf_range(0.7, 1.25)
		var p := Vector2(cos(a) * rx, sin(a) * ry) * 0.8
		var turn := 0.0
		var k := 0.0
		while k < long:
			if randf() < 0.28:
				turn = randf_range(-0.75, 0.75)
			p += Vector2(cos(a + turn), sin(a + turn) * PixelShapes.GROUND)
			k += 1.0
			var q := p.round()
			if not seen.has(q):
				seen[q] = true
				_crack.append([q, 1.0, k / 260.0])
				if k < long * 0.55:
					_crack.append([q + Vector2(0, 1), 0.7, k / 260.0])
			if not seen.has(q + Vector2(0, -1)) and k > 2.0 and randf() < 0.6:
				_crack.append([q + Vector2(0, -1), -1.0, k / 260.0])      # the lit edge


func _process(delta: float) -> void:
	_t += delta
	for b in _bits:
		if b[1] <= 0.0 and b[3] == 0.0:
			continue
		b[0] += b[2] * delta
		b[1] += b[3] * delta
		b[3] -= (430.0 if kind != "grass" or b[4].size() > 3 else 190.0) * delta
		if b[1] <= 0.0:
			b[1] = 0.0
			if b[3] < -55.0 and kind != "water":
				b[3] *= -0.3
				b[2] *= 0.45
			else:
				b[3] = 0.0
				b[6] = 0.0 if kind == "water" else b[6]
	for d in _dust:
		d[0] += d[1] * delta
		d[1] *= 0.93
	if _t > LIFE:
		queue_free()
	queue_redraw()
	_floor.queue_redraw()


func _draw_floor() -> void:
	if kind == "water":
		for i in 2:
			var r := (_t - i * 0.12) * 55.0 * size
			if r > 2.0 and r < 26.0 * size:
				PixelShapes.ring(_floor, Vector2.ZERO, r, Color(colors[0].lightened(0.4), 1.0 - r / (26.0 * size)))
		return
	var fade := clampf((LIFE - _t) / 0.8, 0.0, 1.0)
	var dark: Color = (colors[2] as Color).darkened(0.45)
	for c in _crack:
		if _t < c[2]:
			continue
		if c[1] < 0.0:
			_floor.draw_rect(Rect2(c[0], Vector2.ONE), Color((colors[0] as Color).lightened(0.18), 0.8 * fade))
		else:
			_floor.draw_rect(Rect2(c[0], Vector2.ONE), Color(dark, c[1] * fade))


func _draw() -> void:
	var mid: Color = (colors[0] as Color).lerp(Color("cfc4d6"), 0.45)
	for d in _dust:
		if _t < d[3]:
			var s: float = roundf(d[2] * (1.0 - 0.5 * _t / d[3]))
			draw_rect(Rect2(d[0].round() - Vector2(s, s) / 2.0, Vector2(s, s)), Color(mid, 0.75 * (1.0 - _t / d[3])))
	for s in _slabs:
		var up := clampf((_t - s[2]) / 0.05, 0.0, 1.0) * clampf((LIFE - 0.5 - _t) / 0.5, 0.0, 1.0)      # out at once, slowly back
		for p in s[1]:
			if -p[0].y < 7.0 * up + (0.0 if up < 1.0 else 9.0):
				draw_rect(Rect2(s[0] + p[0], Vector2.ONE), _light(s[3], p[1]))
	for b in _bits:
		if _t > b[6] + 0.5 or b[6] == 0.0:
			continue
		var at: Vector2 = (b[0] as Vector2).round()
		var a := clampf((b[6] + 0.5 - _t) / 0.5, 0.0, 1.0)
		if b[1] > 2.0 and b[4].size() > 3:
			draw_rect(Rect2(at + Vector2(-2, 0), Vector2(4, 1)), Color(0.05, 0.04, 0.1, 0.25))
		var c: Color = b[5]
		for p in b[4]:
			var shade := _light(c, p[1])
			draw_rect(Rect2(at + p[0] - Vector2(0, roundf(b[1])), Vector2.ONE), Color(shade, a))


func _light(c: Color, part: int) -> Color:
	match part:
		0:
			return c.lightened(0.42)
		2:
			return c.darkened(0.48).lerp(Color("3d2c55"), 0.25)
		3:
			return Color("8a6250")
		4:
			return Color("52363f")
	return c.darkened(0.2).lerp(Color("6b5a86"), 0.12)
