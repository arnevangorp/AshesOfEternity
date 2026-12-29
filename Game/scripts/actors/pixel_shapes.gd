class_name PixelShapes
## Helpers that draw circles and rings from whole pixels, so effects share the pixel size of the sprites.

const GROUND := 0.62   # ground circles are squashed: the camera looks down at an angle


static func shadow(ci: CanvasItem, center: Vector2, radius: float, alpha := 0.34) -> void:
	disc(ci, center, radius, Color(0.05, 0.04, 0.1, alpha), 0.36)


static func disc(ci: CanvasItem, center: Vector2, radius: float, color: Color, squash := GROUND) -> void:
	var ry := maxi(1, roundi(radius * squash))
	for y in range(-ry, ry + 1):
		var w := roundf(radius * sqrt(maxf(0.0, 1.0 - pow(float(y) / (ry + 0.5), 2.0))))
		ci.draw_rect(Rect2(roundf(center.x) - w, roundf(center.y) + y, w * 2.0, 1.0), color)


## The rows of a ring are worked out once for every size and kept.
static var _rings := {}


static func ring(ci: CanvasItem, center: Vector2, radius: float, color: Color, width := 1.0, squash := GROUND) -> void:
	var key := Vector3i(roundi(radius * 2.0), roundi(squash * 100.0), 0)
	if not _rings.has(key):
		if _rings.size() > 1500:
			_rings.clear()
		_rings[key] = _rows(key.x / 2.0, squash)
	var at := center.round()
	for r: Rect2 in _rings[key]:
		ci.draw_rect(Rect2(at + r.position, r.size + Vector2(width - 1.0, width - 1.0)), color)


static func _rows(radius: float, squash: float) -> Array[Rect2]:
	var steps := maxi(24, int(radius * 6.5))
	var rows := {}
	for i in steps:
		var a := TAU * i / steps
		var p := Vector2i(roundi(cos(a) * radius), roundi(sin(a) * radius * squash))
		if not rows.has(p.y):
			rows[p.y] = {}
		rows[p.y][p.x] = true
	var out: Array[Rect2] = []
	for y: int in rows:
		var xs: Array = rows[y].keys()
		xs.sort()
		var from: int = xs[0]
		for i in xs.size():
			if i + 1 == xs.size() or xs[i + 1] != xs[i] + 1:
				out.append(Rect2(from, y, xs[i] - from + 1, 1))
				if i + 1 < xs.size():
					from = xs[i + 1]
	return out
