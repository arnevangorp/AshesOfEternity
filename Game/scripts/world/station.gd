extends StaticBody2D
## Things in the rest area you can use with the interact key: lily font, thorn brazier, potion pedestals.

@export_enum("shrine", "brazier", "potion_health", "potion_mana") var kind := "shrine"
@export var respawn_time := 6.0
var _empty := 0.0
var _t := randf() * 6.0
@onready var extra: Sprite2D = $Extra
@onready var glow: Sprite2D = $Glow


func _ready() -> void:
	add_to_group("interactable")


func prompt() -> String:
	match kind:
		"shrine":
			return "Drink: restore everything"
		"brazier":
			return "Touch the embers: lose 15 health"
	return "Take potion" if _empty <= 0.0 else ""


func interact(room: Node) -> void:
	var player: Player = room.player
	match kind:
		"shrine":
			player.restore_all()
			Audio.play("shrine", 0.0)
			Burst.spawn(get_parent(), player.position + Vector2(0, -24), Color("9fe0e4"), 22, 50.0, true)
			room.save_state()
			room.hud.message("Restored")
		"brazier":
			player.take_hit(15.0, (player.position - position).normalized() * 120.0)
		_:
			if _empty > 0.0:
				return
			var health := kind == "potion_health"
			var have := player.potions_health if health else player.potions_mana
			if have >= Player.MAX_POTIONS:
				Audio.play("deny")
				room.hud.message("You cannot carry more than %d" % Player.MAX_POTIONS)
				return
			if health:
				player.potions_health += 1
			else:
				player.potions_mana += 1
			player.stats_changed.emit()
			Audio.play("pickup")
			_empty = respawn_time


func _process(delta: float) -> void:
	_t += delta
	match kind:
		"brazier":
			extra.frame = int(_t * 9.0) % 6
			glow.modulate.a = 0.55 + 0.08 * sin(_t * 9.0)
		"shrine":
			glow.modulate.a = 0.45 + 0.12 * sin(_t * 1.6)
		_:
			_empty = maxf(0.0, _empty - delta)
			extra.visible = _empty <= 0.0
			glow.visible = extra.visible
			extra.position.y = -17.0 + roundf(sin(_t * 2.2) * 1.5)
