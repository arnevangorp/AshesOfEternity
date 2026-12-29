class_name Drops
## What enemies leave behind. data/enemies.json: "drop": {"weapon": id, "chance": 0.05}. One certain enemy can leave armor for sure:
## the scene gives him leaves_outfit. What lies there stays until you take it, also when you come back later (progress.drops).


## Somebody just went down.
static func roll(e: Enemy) -> void:
	if e.leaves_outfit != "":
		if e.leaves_outfit not in Game.progress.outfits:
			put(e, "outfit", e.leaves_outfit)
		return
	var row: Dictionary = e.data.get("drop", {})
	if row.is_empty() or randf() >= float(row.chance) or _has(e, row.weapon):
		return
	put(e, "weapon", row.weapon)


## You carry it already, or it lies here somewhere.
static func _has(e: Enemy, id: String) -> bool:
	var player: Player = e.get_tree().get_first_node_in_group("player")
	if player and player.owned.any(func(i: int) -> bool: return Game.weapons[i].id == id):
		return true
	return e.get_tree().get_nodes_in_group("drops").any(func(d: DropLight) -> bool: return d.id == id)


static func put(e: Enemy, kind: String, id: String, quiet := false) -> void:
	var d := DropLight.new()
	d.kind = kind
	d.id = id
	d.owner_name = String(e.name)
	d.position = e.position + Vector2(0, 2)
	e.get_parent().add_child.call_deferred(d)
	if quiet:
		return
	Audio.play("ready", 0.0)
	var level := e.get_tree().current_scene as Level
	if level:
		var all: Dictionary = Game.progress.drops
		all[level.level_id] = all.get(level.level_id, []) + [[d.owner_name, kind, id]]


static func forget(d: DropLight) -> void:
	var level := d.get_tree().current_scene as Level
	if level:
		var list: Array = Game.progress.drops.get(level.level_id, [])
		Game.progress.drops[level.level_id] = list.filter(func(r: Array) -> bool: return r[2] != d.id)


## The place is entered again: what lay there still lies there. Somebody who has to leave his armor does so too, also when he went down long ago.
static func put_back(level: Level) -> void:
	var there := {}
	for r: Array in Game.progress.drops.get(level.level_id, []):
		var e := level.get_node_or_null("World/" + r[0]) as Enemy
		var mine: bool = r[2] in (Game.progress.weapons if r[1] == "weapon" else Game.progress.outfits)
		if e and e.state == Enemy.State.DOWN and not mine:
			put(e, r[1], r[2], true)
			there[r[2]] = true
	for e: Enemy in level.get_tree().get_nodes_in_group("enemies"):
		if e.leaves_outfit != "" and e.state == Enemy.State.DOWN and e.leaves_outfit not in Game.progress.outfits and not there.has(e.leaves_outfit):
			put(e, "outfit", e.leaves_outfit, true)
