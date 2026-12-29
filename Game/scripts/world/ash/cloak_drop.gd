class_name CloakDrop
extends KeyPost
## What Azrael leaves behind. It is not there until he goes; then it comes down slowly, like a leaf.

const OUTFIT := "blackcloak"

var here := false


func _ready() -> void:
	super()
	hide()


func prompt() -> String:
	return super() if here else ""


func lie() -> void:
	here = true
	show()


func fall() -> void:
	show()
	$Glow.hide()
	var s: Sprite2D = $Sprite
	s.frame = 2      # in the air: as if somebody were still in it
	var at := s.position
	var t := create_tween()
	t.tween_method(func(k: float) -> void:
		s.position = at + Vector2(sin(k * 9.0) * 34.0 * (1.0 - k), -300.0 * (1.0 - k)).round()
		s.rotation = snappedf(cos(k * 9.0) * 0.2 * (1.0 - k), PI / 16.0), 0.0, 1.0, 3.6)
	await t.finished
	s.frame = 0
	$Glow.show()
	lie()


func interact(room: Node) -> void:
	if is_taken or not here:
		return
	super(room)
	if OUTFIT not in Game.progress.outfits and OUTFIT not in room.player.outfits:
		room.found_outfit(OUTFIT)
