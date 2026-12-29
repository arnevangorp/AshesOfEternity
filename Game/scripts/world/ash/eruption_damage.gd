class_name EruptionDamage
extends Node
## What the volcano left behind. As soon as it has broken out (the arena is done) big glowing rocks lie on the other places of the island,
## and in the burnt village one of them came down on the House of Paper Stars. Never on a road. Places: Tools/pixel_kit/design_after.py.

const DONE := "ashen_4"
const PROPS := "res://scenes/props/ashslope/"
const PICS := "res://assets/environment/ashslope/"
const HOUSE := Vector2(2527, 893)
## [size 0 big .. 4 small, form, place]
const ROCKS := {
	"ashen_1": [[0, 1, 2110, 1152], [0, 1, 1064, 1608], [1, 2, 2432, 1064], [2, 0, 1500, 1216], [1, 2, 3508, 706], [1, 0, 722, 362], [2, 1, 1406, 798], [2, 2, 628, 1672], [3, 0, 2014, 1660],
		[3, 1, 2984, 668], [3, 1, 246, 1406], [3, 2, 1330, 1122], [4, 0, 1064, 856], [0, 2, 2926, 1608], [3, 2, 3440, 1254], [4, 2, 798, 1064], [3, 0, 1026, 570], [4, 1, 2888, 1406], [4, 2, 1634, 1654]],
	"ashen_2": [[1, 1, 520, 1590], [2, 0, 1660, 1626], [3, 1, 2280, 1610], [2, 2, 2960, 1330], [4, 0, 900, 1330], [3, 2, 3080, 1560]],
	"ashen_3": [[0, 0, 1300, 1700], [2, 1, 560, 1690], [3, 0, 2500, 1690], [1, 1, 560, 1130], [3, 2, 2380, 760], [4, 1, 900, 760], [2, 2, 3010, 850]],
}


static func has_happened() -> bool:
	return Game.is_done(DONE)


static func show_on(level: Level) -> void:
	if not ROCKS.has(level.level_id) or not has_happened():
		return
	var world: Node2D = level.get_node("World")
	for r: Array in ROCKS[level.level_id]:
		var at := Vector2(r[2], r[3])
		var hole := Sprite2D.new()
		hole.texture = load(PICS + "crater_%d.png" % r[0])
		hole.scale = Vector2(2, 2)
		hole.position = at + Vector2(0, -4)
		level.get_node("Decals").add_child(hole)
		var rock: Node2D = load(PROPS + "boulder_%d_%d.tscn" % [r[0], r[1]]).instantiate()
		rock.position = at + Vector2(0, 4)
		world.add_child(rock)
		if r[0] < 2:
			var smoke := Node2D.new()
			smoke.set_script(preload("res://scripts/world/chimney.gd"))
			smoke.position = at + Vector2(0, -60)
			world.add_child(smoke)
	if level.level_id == "ashen_1":
		_break_house(level, world)


static func _break_house(level: Level, world: Node2D) -> void:
	for n: Node in world.get_children():
		if n is StaticBody2D and String(n.name).begins_with("House") and (n as Node2D).position.distance_to(HOUSE) < 24.0:
			n.queue_free()
	if world.has_node("House5Door"):
		world.get_node("House5Door").queue_free()
	var wreck: Node2D = load(PROPS + "wreck.tscn").instantiate()
	wreck.position = HOUSE + Vector2(36, 8)
	world.add_child(wreck)
	for i in 3:
		var at: Vector2 = HOUSE + [Vector2(-10, 10), Vector2(64, 6), Vector2(112, 2)][i]
		var fire := Node2D.new()
		fire.set_script(load("res://scripts/world/fire_glow.gd"))
		fire.position = at + Vector2(0, -30)
		world.add_child(fire)
	StorySpot.put(world, HOUSE + Vector2(40, 30), 54.0, func() -> String: return "Look at what is left", func() -> void:
		level.show_dialogue("", "It was the House of Paper Stars. Nobody was home, luckily. In the ash lies one star that did not burn. Somebody wrote a number on it: 999." if "star_999" not in level.found_things else "The star says 999. One to go. You put it back where the wind cannot get it.")
		level.found_things["star_999"] = true
		level.save_state())
