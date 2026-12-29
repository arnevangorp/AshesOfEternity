extends "res://tests/self_test.gd"
## A blow you hold back is stronger, a short one is as before, and being hit breaks it off.
func _key(a: String, on: bool) -> void:
	var e := InputEventAction.new(); e.action = a; e.pressed = on; Input.parse_input_event(e)
func _run() -> void:
	RenderingServer.render_loop_enabled = false
	Game.progress = Game.fresh_progress()
	Game.change_scene("res://scenes/world/level_1.tscn"); await wait(2.0)
	var p: Player = get_tree().get_first_node_in_group("player")
	var foe: Enemy = get_tree().get_first_node_in_group("enemies")
	foe.set_physics_process(false)
	var got := {}
	for w in ["sword_basic", "greatsword", "spear", "hand_axe_b", "bow_wood", "stone_maul"]:
		p.give_weapon(w, true)
		for hold in [0.03, 0.55, 1.4, 9.0]:
			foe.health = 9999.0
			p.position = foe.position - Vector2(44, 0); p.facing = "right"; p.aim = Vector2.RIGHT; p.health = 100.0
			await wait(0.1)
			_key("attack", true); await wait(minf(hold, 3.2)); _key("attack", false)
			await wait(1.6)
			got["%s %s" % [w, hold]] = 9999.0 - foe.health
			check("%s done after %s" % [w, hold], p.state == Player.State.MOVE and not p._charging)
	print(got)
	for w in ["sword_basic", "greatsword", "spear", "bow_wood", "stone_maul"]:
		var d := float(Game.weapons.filter(func(x: Dictionary) -> bool: return x.id == w)[0].damage)
		check(w + " tap = normal", is_equal_approx(got[w + " 0.03"], d))
		check(w + " full = 2.2 times", absf(got[w + " 1.4"] - d * 2.2) <= 1.0 and is_equal_approx(got[w + " 9.0"], got[w + " 1.4"]))
		check(w + " half is between", got[w + " 0.55"] > d and got[w + " 0.55"] < got[w + " 1.4"])
	_key("attack", true); await wait(0.6); p.take_hit(5.0); await wait(0.1)
	check("a hit breaks it off", p.state != Player.State.ATTACK and not p._shine.visible or p.state == Player.State.HURT)
	_key("attack", false); await wait(1.0)
	check("and he stands as always again", String(p.visual.animation).begins_with("idle") and p.visual.position == Vector2.ZERO)
