class_name Stealth
extends Node2D
## Sneaking. A level with this node gets ogres that have to see or hear the player before they fight.
## Here: is the player hidden, how far can he be heard, and the light on the ground that shows where an ogre looks.

signal spotted(ogre: Ogre)

## Half of the angle an ogre sees, in degrees.
const HALF_VIEW := 50.0
const RAYS := 10
const RUN_NOISE := 125.0
const FIGHT_NOISE := 85.0
const SKILL_NOISE := 230.0
## From this far away you see where they look.
const SHOW := 330.0

var player: Player
var covered := false
## Distance in pixels at which the player is heard right now. Walking is silent.
var loud := 0.0
var times_seen := 0
## How far noise carries in this weather, see Weather.HEARING.
var hearing := 1.0
var _shade := 0.0
var _echo := 0.0
var _echo_reach := 0.0


func _enter_tree() -> void:
	add_to_group("stealth")


func _physics_process(delta: float) -> void:
	if player == null:
		player = get_tree().get_first_node_in_group("player")
		return
	var at := player.global_position
	var inside := false
	for g: Node2D in get_tree().get_nodes_in_group("high_grass"):
		if g.covers(at):
			inside = true
			if player.velocity.length() > 20.0:
				g.rustle()
	covered = inside and player.state == Player.State.MOVE and not player._sprinting
	_echo -= delta
	loud = _echo_reach if _echo > 0.0 else 0.0
	match player.state:
		Player.State.MOVE:
			if player._sprinting:
				loud = maxf(loud, RUN_NOISE)
		Player.State.ATTACK:
			make_noise(FIGHT_NOISE)
		Player.State.CAST:
			make_noise(SKILL_NOISE)
	loud *= hearing
	_shade = move_toward(_shade, 1.0 if covered else 0.0, delta * 5.0)
	player.modulate = Color.WHITE.lerp(Color(0.78, 0.92, 0.84, 0.82), _shade)
	queue_redraw()


func make_noise(reach: float) -> void:
	_echo = 0.25
	_echo_reach = reach
	loud = maxf(loud, reach * hearing)


## True when nothing solid stands between two feet.
func clear_line(from: Vector2, to: Vector2) -> bool:
	return _ray(from, to) >= 0.999


## How much of the way is free, 0 to 1.
func _ray(from: Vector2, to: Vector2) -> float:
	var q := PhysicsRayQueryParameters2D.create(from + Vector2(0, -4), to + Vector2(0, -4), 1)
	var hit := get_world_2d().direct_space_state.intersect_ray(q)
	return 1.0 if hit.is_empty() else (hit.position - q.from).length() / maxf(1.0, (q.to - q.from).length())


## An ogre goes down and somebody may notice: whoever is close and has a free view turns around.
func fell(who: Ogre) -> void:
	for o in _others(who, 105.0):
		if clear_line(o.global_position, who.global_position):
			o.wonder(who.global_position, 0.62)


## The shout of an ogre who has seen you.
func shout(who: Ogre) -> void:
	times_seen += 1
	spotted.emit(who)
	for o in _others(who, 215.0):
		o.wonder(who.last_spot, 0.0)
		o.called = 0.45


func _others(who: Ogre, reach: float) -> Array[Ogre]:
	var list: Array[Ogre] = []
	for e: Node in get_tree().get_nodes_in_group("enemies"):
		if e is Ogre and e != who and e.state != Enemy.State.DOWN and not e.aware and e.global_position.distance_to(who.global_position) < reach:
			list.append(e)
	return list


## Where they look, as a pale light on the ground that stops at walls, fences and rocks. Only near the player, only while they do not know.
func _draw() -> void:
	if player == null or not player.controls_enabled:
		return
	for e: Node in get_tree().get_nodes_in_group("enemies"):
		var o := e as Ogre
		if o == null or o.aware or o.passive or o.state == Enemy.State.DOWN:
			continue
		var d := o.global_position.distance_to(player.global_position)
		if d > SHOW:
			continue
		var fan := PackedVector2Array([o.global_position])
		var middle := o.gaze.angle()
		for i in RAYS + 1:
			var way := Vector2.from_angle(middle + deg_to_rad(lerpf(-HALF_VIEW, HALF_VIEW, float(i) / RAYS))) * o.sight
			fan.append(o.global_position + way * _ray(o.global_position, o.global_position + way))
		var near := clampf((SHOW - d) / 80.0, 0.0, 1.0)
		var c := Color(1.0, 0.86, 0.32, 0.2).lerp(Color(1.0, 0.42, 0.22, 0.36), clampf(o.alert, 0.0, 1.0))
		c.a *= near
		for i in RAYS:      # single triangles: a fan with a corner in a wall is never a broken shape
			if (fan[i + 1] - fan[0]).cross(fan[i + 2] - fan[0]) > 1.0:
				draw_colored_polygon(PackedVector2Array([fan[0], fan[i + 1], fan[i + 2]]), c)
		# the rim, so it can be read on a pale road too
		c = Color(1.0, 0.93, 0.6, 0.6 * near).lerp(Color(1.0, 0.5, 0.3, 0.8 * near), clampf(o.alert, 0.0, 1.0))
		for i in range(1, RAYS + 1):
			draw_line(fan[i].round(), fan[i + 1].round(), c, 2.0)
		draw_line(fan[0].lerp(fan[1], 0.12).round(), fan[1].round(), Color(c, c.a * 0.5), 2.0)
		draw_line(fan[0].lerp(fan[RAYS + 1], 0.12).round(), fan[RAYS + 1].round(), Color(c, c.a * 0.5), 2.0)
