extends "res://tests/self_test.gd"
## Plays the missions after King Gorath once, quickly: godot --path Game res://tests/mission.tscn
var lv: Level
func quick(on := true) -> void: RenderingServer.render_loop_enabled = not on
func snap(n: String) -> void:
	quick(false)
	for i in 5: await get_tree().process_frame
	await shot("m_" + n)
	quick()
func load_level(id: String) -> void:
	Game.change_scene("res://scenes/world/%s.tscn" % id)
	await wait(0.4)
	lv = get_tree().current_scene
	await wait(1.6)
	lv = get_tree().current_scene
func pages(limit := 60) -> void:
	for i in limit:
		if not lv.dialogue.visible:
			await wait(0.6)
			if not lv.dialogue.visible and (lv.errands == null or not lv.errands._busy): return
			continue
		await tap("interact")
		await wait(0.12)
func stand(n: String, off := Vector2(-28, 10)) -> void:
	lv.player.position = lv.get_node("World/" + n).position + off
	lv.player.camera.reset_smoothing()
	await wait(0.5)
func _run() -> void:
	quick()
	Game.progress = Game.fresh_progress()
	for n: Dictionary in Game.islands[0].nodes:
		if n.id != "secret": Game.progress.completed.append(n.id)
	Game.progress.weapons = ["sword_basic", "battle_axe", "greatsword_earth"]
	Game.progress.weapon = "greatsword_earth"
	Game.save_progress()
	var S := Errands.Step
	Game.progress.errand = 0
	await load_level("level_1")
	WheelLock.wheels = [4, 6, 7, 5]
	check("errands on", lv.errands != null and Errands.step() == S.CHIEF)
	var door: Node2D = lv.get_node("World/WandererHouseDoor")
	await stand("Chief"); await snap("chief_mark")
	await tap("interact"); await pages()
	check("got key", Errands.step() == S.HOUSE)
	await stand("Wenna"); await tap("interact"); await wait(0.3); await snap("wenna"); check("gossip", lv.dialogue.visible); await pages()
	lv.enter_house(door); await wait(2.0)
	lv.player.global_position = lv.inside.get_node("DeskLook").global_position + Vector2(0, 26); await wait(0.4); await tap("interact"); await wait(0.3); await snap("letter"); await tap("interact"); await wait(0.2)
	lv.player.global_position = lv.inside.get_node("Wardrobe").global_position + Vector2(0, 24); await wait(0.4)
	await tap("interact"); await wait(0.4); await snap("wheels")
	await tap("interact"); await wait(0.15); await snap("wheels_wrong"); await wait(0.6)
	await tap("pause"); await wait(0.5); check("step back", lv.player.controls_enabled); await snap("riddle")
	await tap("interact"); await wait(0.3)
	for w in 4:
		for k in 8:
			if WheelLock.wheels[w] == w: break
			await tap("move_down"); await wait(0.05)
		await tap("move_right"); await wait(0.05)
	await wait(0.3); await snap("wheels_right"); await tap("interact"); await wait(1.6)
	await tap("interact"); await wait(0.3); await tap("interact"); await wait(0.8)
	check("garb", lv.player.outfit == "wanderer" and Errands.step() == S.BACK)
	lv.leave_house(); await wait(2.0)
	await stand("Chief"); await tap("interact"); await pages(); check("chief 2", Errands.step() == S.OLD_MAN)
	await stand("OldMan"); await tap("interact"); await pages(); check("old man", Errands.step() == S.EMIL)
	await stand("Emil", Vector2(-24, 6)); await tap("interact"); await pages(); check("emil", Errands.step() == S.ARROW_1)
	await snap("riddle_1"); lv.pause_menu.open(); await get_tree().create_timer(0.3, true).timeout; await snap("pause"); lv.pause_menu.close(); get_tree().paused = false
	var inn: Node2D
	for d in lv.get_node("World").get_children():
		if d.get("room") is PackedScene and "inn" in d.room.resource_path: inn = d
	lv.enter_house(inn); await wait(2.0)
	lv.player.global_position = lv.inside.get_node("Villager").global_position + Vector2(20, 20); await wait(0.4); await tap("interact"); await wait(0.3); await tap("interact"); await wait(0.3); await snap("inn"); await pages()
	for a: Array in [["level_2", S.ARROW_1], ["level_6", S.ARROW_2], ["level_5", S.ARROW_3]]:
		await load_level(a[0]); await fetch(a[1])
	check("key", "gold_key" in Game.progress.things)
	await load_level("secret_1")
	lv.player.position = Errands.TREE + Vector2(60, 100); lv.player.camera.reset_smoothing(); lv.player._invulnerable = 999.0
	await wait(1.8); await snap("ghosts")
	lv.errands._stones[0].take_hit(50.0); check("stone holds", lv.errands._stones[0].health == ChainStone.FULL)
	await down(lv.errands._ghosts); await wait(0.6); await snap("stones")
	for c: ChainStone in lv.errands._stones:
		lv.player.position = c.position + Vector2(-34, 8); lv.player.camera.reset_smoothing(); lv.player.aim = Vector2.RIGHT; lv.player._face(Vector2.RIGHT); await wait(0.3)
		await tap("attack"); await wait(0.5); await snap("chain")
		c.take_hit(200.0); await wait(1.2); await down(lv.errands._ghosts); await wait(0.4)
	check("free", lv.errands.is_free())
	lv.player.position = Errands.TREE + Vector2(34, 22); await wait(0.6); await snap("hanging")
	await tap("interact"); await wait(2.9); await pages(); check("wife free", Errands.step() == S.HOME)
	await load_level("level_1")
	await stand("OldMan", Vector2(-20, 24)); await tap("interact"); await wait(0.8); await pages(120); check("bow", Errands.step() == S.SMITH and lv.player.weapon_data().id == "bow_wood")
	await stand("Hesta", Vector2(-26, 14)); await tap("interact"); await pages(); check("smith", Errands.step() == S.IRON)
	await load_level("palace"); await fetch(S.IRON)
	Game.progress.completed.append("secret")
	await load_level("secret_1"); await fetch(S.FLAME)
	await load_level("level_4")
	lv.player.position = Errands.STONE + Vector2(120, 20); await wait(5.4)
	var foe: Enemy = lv.errands._foe
	check("sentinel fights", foe != null and not foe.passive and lv.hud.boss == foe)
	lv.player._invulnerable = 999.0
	foe.take_hit(220.0); await wait(1.2); check("shield", lv.errands._bubble != null and not foe.is_in_group("hittable")); await snap("shield")
	await down(lv.errands._helpers); await wait(0.4); check("shield gone", lv.errands._bubble == null and foe.is_in_group("hittable"))
	foe.take_hit(200.0); await wait(1.2); await snap("shield2"); await down(lv.errands._helpers); await wait(0.4)
	foe.take_hit(999.0); await wait(2.2)
	lv.player.position = Errands.STONE + Vector2(0, 26); await wait(0.4)
	await tap("interact"); await wait(0.4); check("stone", Errands.step() == S.FORGE)
	await load_level("level_1")
	await stand("Hesta", Vector2(-26, 14)); await tap("interact"); await wait(0.8); await pages(300)
	for i in 200:
		if Errands.step() == S.DONE: break
		await wait(0.3); if lv.dialogue.visible: await tap("interact")
	check("sword", Errands.step() == S.DONE and lv.player.weapon_data().id == "star_asleep")
	check("no cloak, no black hole", "cosmic" not in Game.progress.outfits and "star_eater" not in Game.progress.weapons and lv.player.ability_id() == "")
	await load_level("secret_1"); check("ghosts again", get_tree().get_nodes_in_group("enemies").size() > 7)
	Game.progress.erase("mission"); Game.progress.errand = 7; check("old save", Errands.step() == S.IRON)
func down(list: Array) -> void:
	for e: Enemy in list:
		if e.state != Enemy.State.DOWN: e.take_hit(9999.0)
	await wait(0.2)
func fetch(at: int) -> void:
	check("right step %d" % at, Errands.step() == at and lv.errands._spot != null)
	var spot: FindSpot = lv.errands._spot
	lv.player._invulnerable = 999.0
	lv.player.position = spot.position + Vector2(-60, 40); lv.player.camera.reset_smoothing(); await wait(1.4); await snap("find_%d" % at)
	check("ambush", spot.foes.size() == spot.row.foes.size() and spot.prompt() == "")
	await down(spot.foes); await wait(0.4)
	if at == Errands.Step.ARROW_1:      # fall and rise again
		lv.errands.remember(); check("remember", Errands.again.at.distance_to(spot.position) < 140.0); Errands.again = {}
	lv.player.position = spot.position + Vector2(-20, 14); await wait(0.4); await tap("interact"); await wait(0.9); await snap("read_%d" % at)
	await pages(); await wait(0.5)
	check("found %d" % at, Errands.step() == at + 1 and lv.player.controls_enabled)
