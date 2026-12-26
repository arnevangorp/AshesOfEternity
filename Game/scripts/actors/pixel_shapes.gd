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


static func ring(ci: CanvasItem, center: Vector2, radius: float, color: Color, width := 1.0, squash := GROUND) -> void:
	var steps := maxi(24, int(radius * 6.5))
	var seen := {}
	for i in steps:
		var a := TAU * i / steps
		var p := (center + Vector2(cos(a) * radius, sin(a) * radius * squash)).round()
		if seen.has(p):
			continue
		seen[p] = true
		ci.draw_rect(Rect2(p, Vector2(width, width)), color)
