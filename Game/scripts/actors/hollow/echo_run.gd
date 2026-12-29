class_name EchoRun
extends Node2D
## A picture of the one before you that runs in one straight line and strikes on its way. Its road is shown first: step off it.

const LONG := 380.0
const SPEED := 520.0
const HALF := 17.0

var _dir := Vector2.RIGHT
var _wait := 0.6
var _t := 0.0
var _hit := false
var _pics: Array = []
var _flip := false
var _offset := Vector2.ZERO
var _from := Vector2.ZERO


static func send(parent: Node, who: ShadowYou, dir: Vector2, wait: float) -> void:
	var e := EchoRun.new()
	e._dir = dir.normalized()
	e._wait = wait
	e._from = who.position
	e.position = who.position
	var side := "right" if dir.x >= 0.0 else "left"
	if absf(dir.y) > absf(dir.x):
		side = "down" if dir.y > 0.0 else "up"
	var frames := who.visual.sprite_frames
	for i in frames.get_frame_count("run_" + side):
		e._pics.append(frames.get_frame_texture("run_" + side, i))
	e._offset = who.visual.offset
	e.add_to_group("projectiles")
	parent.add_child(e)


func _physics_process(delta: float) -> void:
	_t += delta
	if _t > _wait:
		if _t - delta <= _wait:
			Audio.play("swing", 0.15)
		position += _dir * SPEED * delta
		var you: Player = get_tree().get_first_node_in_group("player")
		if you and not _hit:
			var to := you.global_position - global_position
			if absf(to.cross(_dir)) < HALF and to.dot(_dir) > -14.0 and to.dot(_dir) < 26.0:
				_hit = you.take_hit(12.0, _dir * 180.0)
		if position.distance_to(_from) > LONG:
			Burst.spawn(get_parent(), position + Vector2(0, -26), Color("7c3cc4"), 14, 80.0, true)
			queue_free()
	queue_redraw()


func _draw() -> void:
	if _t < _wait:
		for i in int(LONG / 12.0):
			if (i + int(_t * 16.0)) % 2 or _t > _wait - 0.25:
				draw_rect(Rect2((_dir * (24.0 + i * 12.0)).round() - Vector2(3, 1), Vector2(6, 3)), Color(0.72, 0.5, 1.0, 0.8))
	var tex: Texture2D = _pics[int(_t * 14.0) % _pics.size()]
	draw_texture(tex, _offset, Color(0.7, 0.45, 1.3, 0.62 if _t > _wait else 0.4 * _t / _wait))
