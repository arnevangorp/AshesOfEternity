extends StaticBody2D
## A dead tree in the burnt village. Somebody hung his helmet on a branch, a hundred years ago. It belongs to the Ashbound Armor.

var reach := 48.0
var _t := 0.0
@onready var helm: Sprite2D = $Helm


func _ready() -> void:
	add_to_group("interactable")
	helm.visible = not Game.progress.get("ash_helm", false)


func prompt() -> String:
	return "Take the helmet" if helm.visible else "Look at the tree"


func _process(delta: float) -> void:
	_t += delta
	helm.rotation = 0.18 + sin(_t * 1.3) * 0.05
	queue_redraw()


## A glint now and then: something is hanging there.
func _draw() -> void:
	if helm.visible and fmod(_t, 3.4) < 0.2:
		var at := helm.position + Vector2(6, -2)
		draw_rect(Rect2(at + Vector2(-7, 0), Vector2(15, 1)), Color(1.0, 0.92, 0.7, 0.9))
		draw_rect(Rect2(at + Vector2(0, -7), Vector2(1, 15)), Color(1.0, 0.92, 0.7, 0.9))


func interact(room: Node) -> void:
	var level := room as Level
	if not helm.visible:
		level.show_dialogue("", "An empty branch. It points down the road, as if it wants to say: you're welcome.")
		return
	helm.hide()
	Game.progress.ash_helm = true
	Game.dress_up()
	Audio.play("fanfare", 0.0)
	Burst.spawn(get_parent(), position + helm.position, Color("ffb850"), 24, 80.0, true)
	var p := level.player
	if "ashbound" in p.outfits:
		p.set_outfit("ashbound")
		level.hud.message("Ashbound Helm found! It belongs to your Ashbound Armor from now on.", 5.0)
	else:
		p.set_outfit(p.outfit)
		level.hud.message("Ashbound Helm found! It waits for the armor that goes with it.", 5.0)
	level.save_state()
