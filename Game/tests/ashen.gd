extends "res://tests/self_test.gd"
## Volcano, level 1: can you get everywhere, and do both missions work from the first word to the way out?
var lv: Level

func floor_from(at: Vector2) -> Dictionary:
	var space := lv.player.get_world_2d().direct_space_state
	var q := PhysicsShapeQueryParameters2D.new()
	q.shape = lv.player.get_node("Shape").shape
	q.collision_mask = 1 | 1 << (Player.LAVA_LAYER - 1)
	q.exclude = [lv.player.get_rid()]
	var off: Vector2 = lv.player.get_node("Shape").position
	var seen := {Vector2i(at / 8.0): true}
	var todo: Array[Vector2i] = [Vector2i(at / 8.0)]
	while not todo.is_empty():
		var c: Vector2i = todo.pop_back()
		for d: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
			var n := c + d
			if seen.has(n) or n.x < 0 or n.y < 0 or n.x * 8 > lv.level_size.x or n.y * 8 > lv.level_size.y: continue
			q.transform = Transform2D(0.0, Vector2(n) * 8.0 + off)
			seen[n] = space.intersect_shape(q, 1).is_empty()
			if seen[n]: todo.append(n)
	return seen

func nearest(seen: Dictionary, at: Vector2) -> float:
	var best := 9999.0
	for c: Vector2i in seen:
		if seen[c]: best = minf(best, (Vector2(c) * 8.0).distance_to(at))
	return best

func all_near(seen: Dictionary, names: Array, far := 44.0) -> void:
	for n: String in names:
		var it: Node = lv.get_node("World/" + n)
		var r: float = it.reach if "reach" in it else 34.0 if it.is_in_group("interactable") else far
		var d := nearest(seen, it.position)
		check("reach %s (%d of %d)" % [n, d, r], d < r - 6.0)

func lay_all() -> void:
	for e: Enemy in get_tree().get_nodes_in_group("enemies"): e.lay_down()

func skip_talk() -> void:
	for i in 40:
		await wait(0.12)
		if lv.dialogue.visible: await tap("interact")
		else: return

## In through every front door, look around, out again.
func _homes() -> void:
	for i in 6:
		var door: Node2D = lv.get_node("World/House%dDoor" % (i + 1))
		check("door %d stands on free ground (%d)" % [i + 1, nearest(floor_from(lv.player.position), door.position + Vector2(0, 8))], nearest(floor_from(lv.player.position), door.position + Vector2(0, 8)) < 13.0)
		lv.player.position = door.position + Vector2(0, 16)
		await wait(0.2)
		Input.action_press("move_up")
		await wait(1.6)
		Input.action_release("move_up")
		check("inside " + door.title, lv.inside != null)
		await wait(0.6)
		RenderingServer.render_loop_enabled = true
		await shot("home_%d" % i)
		RenderingServer.render_loop_enabled = false
		if lv.inside == null: continue
		var here := lv.player.position
		var area := _room_floor(here)
		for n in lv.inside.get_children():
			if n.get_script() and n.get_script().resource_path.ends_with("searchable.gd"):
				check("  %s can be read" % n.name, area.any(func(c: Vector2) -> bool: return c.distance_to(n.position) < n.reach))
		Input.action_press("move_down")
		await wait(1.6)
		Input.action_release("move_down")
		await wait(0.4)
		check("  out again", lv.inside == null)

func _room_floor(at: Vector2) -> Array:
	var space := lv.player.get_world_2d().direct_space_state
	var q := PhysicsShapeQueryParameters2D.new()
	q.shape = lv.player.get_node("Shape").shape
	q.collision_mask = 1
	q.exclude = [lv.player.get_rid()]
	var start := Vector2i(at / 6.0)
	var seen := {start: true}
	var todo: Array[Vector2i] = [start]
	while not todo.is_empty():
		var c: Vector2i = todo.pop_back()
		for d: Vector2i in [Vector2i.LEFT, Vector2i.RIGHT, Vector2i.UP, Vector2i.DOWN]:
			var n := c + d
			if seen.has(n) or not Rect2(0, 0, 640, 360).has_point(Vector2(n) * 6.0): continue
			q.transform = Transform2D(0.0, lv.inside.position + Vector2(n) * 6.0 + lv.player.get_node("Shape").position)
			seen[n] = space.intersect_shape(q, 1).is_empty()
			if seen[n]: todo.append(n)
	return seen.keys().filter(func(c: Vector2i) -> bool: return seen[c]).map(func(c: Vector2i) -> Vector2: return Vector2(c) * 6.0)

## The blue light: comes, stays when you leave, gives the weapon, and not a second time.
func _drops() -> void:
	var e: Enemy = lv.get_node("World/Spear1")
	Drops.put(e, "weapon", "ember_spear")
	await wait(0.6)
	lv.player.position = e.position + Vector2(-60, 20)
	RenderingServer.render_loop_enabled = true
	await wait(0.6)
	await shot("drop")
	RenderingServer.render_loop_enabled = false
	lv.save_state()
	Game.change_scene("res://scenes/world/ashen_1.tscn")
	await wait(1.5)
	lv = get_tree().current_scene
	var lights := get_tree().get_nodes_in_group("drops")
	check("the light is still there", lights.size() == 1 and lights[0].id == "ember_spear")
	lights[0].interact(lv)
	await wait(0.3)
	check("weapon taken", "ember_spear" in Game.progress.weapons and Game.progress.drops.ashen_1.is_empty())
	var again := 0
	for i in 400: again += int(not Drops._has(e if is_instance_valid(e) else lv.get_node("World/Spear1"), "ember_spear"))
	check("not a second one", again == 0)
	var row: Dictionary = Game.enemies.factory_worker.drop
	var hits := 0
	for i in 20000: hits += int(randf() < row.chance)
	check("about five in a hundred (%.1f)" % (hits / 200.0), hits > 800 and hits < 1200)

## Armor of two certain enemies: for sure, also in a save where they went down long ago.
func _armor() -> void:
	for job: Array in [["ashen_2", "Ash1", "ashbound"], ["palace", "Stairs1", "highorc"]]:
		Game.progress.outfits = ["traveler"]
		Game.progress.drops = {}
		Game.change_scene("res://scenes/world/%s.tscn" % job[0])
		await wait(2.0)
		lv = get_tree().current_scene
		var e: Enemy = lv.get_node("World/" + job[1])
		if e.state != Enemy.State.DOWN: e.take_hit(9999.0)
		await wait(0.4)
		var here := get_tree().get_nodes_in_group("drops").filter(func(d: DropLight) -> bool: return d.kind == "outfit")
		check("%s leaves his armor" % job[1], here.size() == 1 and here[0].id == job[2])
		here[0].interact(lv)
		await wait(0.3)
		check("you wear it", lv.player.outfit == job[2] and job[2] in Game.progress.outfits)
		lv.player.position = e.position + Vector2(-70, 10)
		lv.player.give_weapon("greatsword")
		RenderingServer.render_loop_enabled = true
		await wait(0.5)
		await shot("armor_%s_0" % job[2])
		await tap("attack")
		await wait(0.25)
		await shot("armor_%s_1" % job[2])
		await wait(0.6)
		await tap("inventory")
		await tap("next_weapon")
		await wait(0.3)
		await shot("armor_%s_2" % job[2])
		await tap("inventory")
		RenderingServer.render_loop_enabled = false
		await wait(0.3)

func _run() -> void:
	RenderingServer.render_loop_enabled = false
	Game.progress = Game.fresh_progress()
	for n: Dictionary in Game.islands[0].nodes: Game.progress.completed.append(n.id)
	Game.change_scene("res://scenes/world/ashen_1.tscn")
	await wait(1.5)
	lv = get_tree().current_scene
	var foes := get_tree().get_nodes_in_group("enemies").map(func(e: Enemy) -> Array: return [e.name, e.position])
	lay_all()
	await wait(0.6)
	var seen := floor_from(lv.player.position)
	for f: Array in foes: check("%s stands on free ground (%d)" % [f[0], nearest(seen, f[1])], nearest(seen, f[1]) < 14.0)
	all_near(seen, ["Cinder", "Ilse", "Chest", "Gate", "FireYard", "FireRuin", "FireStones", "LilyFont", "PotionVillage", "PotionPier", "PotionRuin", "PotionShrine", "PotionEast", "PotionTop", "BoatText", "WellText", "ShrineText", "ColonnadeText", "House1Door", "House2Door", "House3Door", "House4Door", "House5Door", "House6Door"], 48.0)
	await _homes()
	await _drops()
	lv.quest.talk()
	await skip_talk()
	check("mission 1 runs", lv.quest.step == Quest.Step.BUSY)
	for f: RunawayFire in get_tree().get_nodes_in_group("fires"):
		lv.player.position = f.position + Vector2(20, 0)
		await wait(0.4)
	check("three fires", lv.quest.count() == 3 and lv.quest.step == Quest.Step.BACK)
	check("saved", Game.progress.room.free.size() == 3)
	lv.player.position = lv.get_node("World/Cinder").position + Vector2(-10, 40)
	await wait(2.0)
	RenderingServer.render_loop_enabled = true
	await shot("ash_ducks")
	RenderingServer.render_loop_enabled = false
	lv.quest.talk()
	await skip_talk()
	await wait(3.0)
	check("hearth burns", lv.get_node("World/Hearth").fires == 3 and lv.get_node("World/Gate").is_open)
	RenderingServer.render_loop_enabled = true
	await shot("ash_hearth")
	RenderingServer.render_loop_enabled = false
	lv.player.position = lv.get_node("World/Gate").position + Vector2(0, 30)
	Input.action_press("move_up")
	await wait(1.0)
	Input.action_release("move_up")
	await wait(2.0)
	lv = get_tree().current_scene
	check("on to the factory", lv.level_id == "ashen_2")
	foes = get_tree().get_nodes_in_group("enemies").map(func(e: Enemy) -> Array: return [e.name, e.position])
	lay_all()
	await wait(0.6)
	seen = floor_from(lv.player.position)
	all_near(seen, ["Ferro", "Aurelio", "Chest", "LeverHall", "LilyFont", "PotionWay", "PotionYard", "PotionHall", "PotionCrane", "CrystalText", "SmelterText", "DoorText", "MouthText", "BoardText"], 48.0)
	check("fire bars the gallery", nearest(seen, lv.get_node("World/LeverGallery").position) > 60.0)
	check("no way to the gate yet", nearest(seen, lv.get_node("World/Gate").position) > 200.0)
	lv.quest.talk()
	await skip_talk()
	lv.get_node("World/LeverHall").interact(lv)
	await wait(1.0)
	seen = floor_from(lv.player.position)
	all_near(seen, ["LeverGallery", "PotionGallery", "BoilerText"], 48.0)
	check("shutter still shut", nearest(seen, lv.get_node("World/Gate").position) > 200.0)
	var bucket: Machine = lv.get_node("World/Ladle")
	lv.player.position = lv.get_node("World/LeverHall").position + Vector2(-300, 20)
	RenderingServer.render_loop_enabled = true
	await wait(2.0)
	await shot("ash_bucket")
	RenderingServer.render_loop_enabled = false
	check("bucket stands still", bucket.get_node("Sprite").frame == 6)
	lv.get_node("World/LeverGallery").interact(lv)
	await wait(3.0)
	seen = floor_from(lv.player.position)
	all_near(seen, ["Gate", "PotionEast"], 60.0)
	for f: Array in foes: check("%s stands on free ground (%d)" % [f[0], nearest(seen, f[1])], nearest(seen, f[1]) < 14.0)
	check("mission 2 done", lv.quest.step == Quest.Step.DONE and lv.get_node("World/Gate").is_open)
	lv.player.position = lv.get_node("World/LeverGallery").position + Vector2(60, 50)
	RenderingServer.render_loop_enabled = true
	await wait(0.6)
	await shot("ash_quiet")
	lv.player.position = lv.get_node("World/Gate").position + Vector2(0, 30)
	Input.action_press("move_up")
	await wait(4.0)
	Input.action_release("move_up")
	await shot("ash_end")
	check("level 1 of the volcano is done", Game.is_done("ashen_2"))
	Game.change_scene("res://scenes/world/ashen_1.tscn")      # and back for a visit
	await wait(1.5)
	lv = get_tree().current_scene
	check("everything stays as it was", lv.visiting and lv.get_node("World/Hearth").fires == 3 and lv.get_node("World/Gate").is_open)
	Game.change_scene("res://scenes/world/ashen_2.tscn")
	await wait(1.5)
	lv = get_tree().current_scene
	check("factory stays quiet", lv.get_node("World/Gate").is_open and lv.get_node("World/Shutter").get_node("Shape").disabled and not lv.get_node("World/HeatGate").burning)
	lv.player.position = Vector2(164, 1130)
	Input.action_press("move_up")
	await wait(3.0)
	Input.action_release("move_up")
	await wait(1.0)
	check("walk back to the village", (get_tree().current_scene as Level).level_id == "ashen_1")
	await _armor()
