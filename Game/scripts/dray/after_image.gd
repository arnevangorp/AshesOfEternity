class_name AfterImage
extends Sprite2D
## What stays in the air for a moment after somebody very fast has passed.

var _t := 0.0


static func leave(who: Enemy) -> void:
	var v := who.visual
	var s := AfterImage.new()
	s.texture = v.sprite_frames.get_frame_texture(v.animation, v.frame)
	s.centered = false
	s.offset = v.offset
	s.scale = v.scale
	s.flip_h = v.flip_h
	s.position = who.position + Vector2(0, v.position.y)
	s.modulate = Color(0.75, 0.5, 1.6, 0.6)
	who.get_parent().add_child(s)


func _process(delta: float) -> void:
	_t += delta
	modulate.a = roundf(0.6 * (1.0 - _t / 0.35) * 6.0) / 6.0
	if _t > 0.35:
		queue_free()
