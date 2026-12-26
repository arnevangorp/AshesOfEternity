class_name StoneSpikes
extends Node2D
## A row of rock spikes that runs over the floor. Used by the big ogres and by the player's green stone swords.

const STEP_TIME := 0.07

var dir := Vector2.RIGHT
var count := 5
var spacing := 26.0
var damage := 12.0
var from_player := false
var _t := 0.0
var _done := 0
var _hit: Array = []
var _tex: Texture2D


static func cast(parent: Node, at: Vector2, p_dir: Vector2, p_count: int, p_damage: float, p_from_player := false, p_spacing := 26.0) -> StoneSpikes:
	var s := StoneSpikes.new()
	s.position = at
	s.dir = p_dir.normalized()
	s.count = p_count
	s.damage = p_damage
	s.from_player = p_from_player
	s.spacing = p_spacing
	s._tex = load("res://assets/effects/fx_spike_%s.png" % ("green" if p_from_player else "stone"))
	s.add_to_group("projectiles")
	parent.add_child(s)
	return s


func _spot(i: int) -> Vector2:
	return dir * spacing * (i + 1)


func _physics_process(delta: float) -> void:
	_t += delta
	while _done < count and _t >= _done * STEP_TIME:
		if not _erupt(_done):
			count = _done
			break
		_done += 1
	if _t > count * STEP_TIME + 0.6:
		queue_free()
	queue_redraw()


## False when a wall is in the way: the row stops there.
func _erupt(i: int) -> bool:
	var at := global_position + _spot(i)
	var query := PhysicsPointQueryParameters2D.new()
	query.position = at
	query.collision_mask = 1
	if not get_world_2d().direct_space_state.intersect_point(query, 1).is_empty():
		return false
	if i % 2 == 0:
		Audio.play("hit_heavy", 0.15)
	Burst.spawn(get_parent(), position + _spot(i), Color("a8a0b4"), 5, 50.0)
	if from_player:
		for t in get_tree().get_nodes_in_group("hittable"):
			if t not in _hit and t.global_position.distance_to(at) < float(t.radius) + 15.0 and t.take_hit(damage, dir * 120.0):
				_hit.append(t)
	else:
		var player: Player = get_tree().get_first_node_in_group("player")
		if player and player.global_position.distance_to(at) < 18.0:
			player.take_hit(damage, dir * 150.0)
	return true


func _draw() -> void:
	var w := _tex.get_width() / 4
	for i in _done:
		var age := _t - i * STEP_TIME
		if age > 0.55:
			continue
		var f := 0 if age < 0.04 else 1 if age < 0.08 else 2 if age < 0.38 else 3
		draw_texture_rect_region(_tex, Rect2((_spot(i) + Vector2(-w / 2.0, -28)).round(), Vector2(w, 32)), Rect2(f * w, 0, w, 32))
