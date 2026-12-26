class_name ActorVisual
extends AnimatedSprite2D
## Loads a character folder (frames + anchors) and answers "where is the hand on this frame".

var meta: Dictionary = {}
var foot := Vector2.ZERO
var directions: Array = []
## Game pixels per sprite pixel. The ogres are drawn chunkier (2), everything else is 1.
var pixel := 1


func setup(folder: String, id: String) -> void:
	meta = Game.read_json("%s/%s.json" % [folder, id])
	sprite_frames = load("%s/%s_frames.tres" % [folder, id])
	foot = Vector2(meta.foot[0], meta.foot[1])
	directions = meta.directions
	centered = false
	offset = -foot
	pixel = int(meta.get("pixel", 1))
	scale = Vector2(pixel, pixel)
	texture_filter = CanvasItem.TEXTURE_FILTER_NEAREST
	var mat := ShaderMaterial.new()
	mat.shader = preload("res://shaders/actor.gdshader")
	material = mat


func body_size() -> Vector2:
	return Vector2(meta.body[0], meta.body[1])


## Hand position relative to the feet plus the arm angle: {"pos": Vector2, "angle": degrees}. Empty if unknown.
func hand(which: String) -> Dictionary:
	var list: Array = meta.anchors.get(String(animation), [])
	if frame >= list.size() or not list[frame].has(which):
		return {}
	var a: Array = list[frame][which]
	var side := -1.0 if flip_h else 1.0
	return {"pos": Vector2(a[0] * side, a[1]), "angle": a[2] * side}


func set_flash(amount: float) -> void:
	(material as ShaderMaterial).set_shader_parameter("flash", amount)
