class_name RunawayFire
extends CharacterBody2D
## One of the little fires that ran out of Mother Cinder's hearth. Runs away from you, gets tired, and once you have it, it walks along behind you.
## See Quest, kind fires.

signal freed(who: RunawayFire)

const RUN := 170.0            # faster than walking, slower than sprinting
const FEAR := 118.0
const BREATH := 2.3           # seconds it can run
const REST := 1.25

var tied := true              # true = nobody caught it yet
var _dir := Vector2.RIGHT
var _t := randf() * 5.0
var _tired := 0.0
var _rest := 0.0
var _home := Vector2.ZERO
var _goal := Vector2.ZERO
var _turn := 0.0
var _zone := Rect2()
var _in_hearth := false
@onready var sprite: Sprite2D = $Sprite


func _ready() -> void:
	add_to_group("fires")
	_home = position
	_goal = position
	_zone = get_meta("room") if has_meta("room") else Rect2(position - Vector2(150, 110), Vector2(300, 220))


func _physics_process(delta: float) -> void:
	_t += delta
	var level := get_tree().current_scene as Level
	var player: Player = get_tree().get_first_node_in_group("player")
	if level == null or player == null or level.inside or _in_hearth:
		return
	if tied:
		_run_about(player, delta)
	else:
		_follow(level, player, delta)
	sprite.flip_h = velocity.x < -4.0 or (sprite.flip_h and velocity.x < 4.0)
	var moving := velocity.length() > 12.0
	sprite.frame = int(_t * 12.0) % 4 if moving else 4 + int(_t * (7.0 if _rest > 0.0 else 3.0)) % 2
	sprite.position.y = -sprite.texture.get_height() - (absf(sin(_t * 15.0)) * 5.0 if moving else 0.0)
	queue_redraw()


func _run_about(player: Player, delta: float) -> void:
	var from := position - player.position
	_rest = maxf(0.0, _rest - delta)
	if from.length() < 24.0:
		catch()
		return
	if _rest > 0.0:      # out of breath
		velocity = Vector2.ZERO
	elif from.length() < FEAR:
		_tired += delta
		if _tired > BREATH:
			_tired = 0.0
			_rest = REST
			Popup2D.spawn(get_parent(), position + Vector2(0, -40), "puff", Color("ffd577"), 0.8)
		if is_on_wall() or not _zone.has_point(position):
			_turn = (1.0 if from.cross(_zone.get_center() - position) > 0.0 else -1.0) * 1.35
		_turn = move_toward(_turn, 0.0, delta * 1.6)
		var want := from.normalized().rotated(_turn)
		if not _zone.grow(-10.0).has_point(position):
			want = (want + (_zone.get_center() - position).normalized() * 1.4).normalized()
		_dir = _dir.lerp(want, minf(1.0, delta * 9.0)).normalized()
		velocity = _dir * RUN
	else:
		_tired = maxf(0.0, _tired - delta * 0.7)
		if position.distance_to(_goal) < 8.0 or is_on_wall() or randf() < delta * 0.3:
			_goal = _home + Vector2(randf_range(-60, 60), randf_range(-34, 34))
		velocity = position.direction_to(_goal) * (46.0 if sin(_t * 0.9) > 0.0 else 0.0)
	move_and_slide()


func catch() -> void:
	tied = false
	velocity = Vector2.ZERO
	$Shape.set_deferred("disabled", true)
	Audio.play("pickup")
	Burst.spawn(get_parent(), position + Vector2(0, -14), Color("ffd577"), 16, 80.0, true)
	freed.emit(self)


## Already caught when the place is entered again.
func untie() -> void:
	tied = false
	$Shape.disabled = true
	position = (get_tree().get_first_node_in_group("player") as Player).position + Vector2(randf_range(-30, 30), 10)


func _follow(level: Level, player: Player, delta: float) -> void:
	var goal := player.position
	var near := 30.0
	if level.quest and level.quest.step == Quest.Step.DONE:
		var hearth: Node2D = level.get_node("World/Hearth")
		goal = hearth.position + Vector2(0, 2)
		near = 4.0
		if level.visiting or position.distance_to(goal) < 9.0 or position.distance_to(goal) > 700.0:
			_in_hearth = true
			hide()
			hearth.light_one(not level.visiting)
			return
	else:
		for f: RunawayFire in get_tree().get_nodes_in_group("fires"):      # one behind the other, like ducks
			if f == self:
				break
			if not f.tied:
				goal = f.position
				near = 20.0
	var to := goal - position
	if to.length() > 520.0:
		position = goal
	velocity = to.normalized() * clampf((to.length() - near) * 6.0, 0.0, 260.0)
	for f: RunawayFire in get_tree().get_nodes_in_group("fires"):      # not on top of each other
		if f != self and not f.tied and not f._in_hearth and near > 4.0 and position.distance_to(f.position) < 17.0:
			velocity += (position - f.position + Vector2(0.1 * get_index() - 1.0, 0.3)).normalized() * 50.0
	position += velocity * delta


func _draw() -> void:
	PixelShapes.disc(self, Vector2.ZERO, 20.0 + 2.0 * sin(_t * 8.0), Color(1.0, 0.62, 0.25, 0.16))
	PixelShapes.shadow(self, Vector2(0, -1), 6.0)
