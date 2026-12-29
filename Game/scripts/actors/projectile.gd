class_name Projectile
extends Node2D
## Flies over the ground plane. position is the point on the ground; the sprite is drawn at HEIGHT above it.

const HEIGHT := 28.0
const TINT := {"fire": Color("f08a44"), "soul": Color("8fd6de"), "light": Color("f4d890"), "arrow": Color("f4d890"), "shade": Color("a888cc"), "arrow_wood": Color("d8c4b0")}

var kind := "fire"
var velocity := Vector2.ZERO
var damage := 10.0
var from_player := false
var through := false          # a fully drawn arrow goes on after the first one
var _been: Array = []
var _life := 2.6

@onready var sprite: AnimatedSprite2D = $Sprite
@onready var glow: Sprite2D = $Glow


func setup(p_kind: String, dir: Vector2, speed: float, p_damage: float, p_from_player: bool) -> void:
	kind = p_kind
	velocity = dir.normalized() * speed
	damage = p_damage
	from_player = p_from_player


func _ready() -> void:
	add_to_group("projectiles")
	var tex: Texture2D = load("res://assets/effects/fx_%s.png" % (kind if kind.begins_with("arrow") else "bolt_" + kind))
	var frames := SpriteFrames.new()
	var w := tex.get_width() / 4
	frames.set_animation_speed("default", 12.0)
	for i in 4:
		var at := AtlasTexture.new()
		at.atlas = tex
		at.region = Rect2(i * w, 0, w, tex.get_height())
		frames.add_frame("default", at)
	sprite.sprite_frames = frames
	sprite.play("default")
	sprite.position.y = -HEIGHT
	sprite.rotation = velocity.angle()
	glow.position.y = -HEIGHT
	glow.modulate = TINT[kind]
	glow.visible = kind != "arrow_wood"
	Settings.glide(self)


func _physics_process(delta: float) -> void:
	position += velocity * delta
	_life -= delta
	var query := PhysicsPointQueryParameters2D.new()
	query.position = global_position
	query.collision_mask = 1
	if _life <= 0.0 or not get_world_2d().direct_space_state.intersect_point(query, 1).is_empty():
		_pop()
		return
	if from_player:
		for t in get_tree().get_nodes_in_group("hittable"):
			if t not in _been and t.global_position.distance_to(global_position) < float(t.radius) + 8.0 and t.take_hit(damage, velocity.normalized() * 90.0):
				if through:
					_been.append(t)
					continue
				_pop()
				return
	else:
		var player: Player = get_tree().get_first_node_in_group("player")
		if player and player.state != Player.State.DOWN and player.global_position.distance_to(global_position) < 11.0:
			if player.take_hit(damage, velocity.normalized() * 110.0):
				_pop()


func _pop() -> void:
	Burst.spawn(get_parent(), position + Vector2(0, -HEIGHT), TINT[kind], 12, 80.0)
	if kind == "fire":
		Audio.play("fire_hit")
	queue_free()


func _draw() -> void:
	PixelShapes.shadow(self, Vector2.ZERO, 6.0, 0.22)
