extends Node
## Two levers stop the factory. The first one the bucket (and with it the fire on the gallery), the second one everything else.

@export var hall_lever: NodePath
@export var gallery_lever: NodePath
@export var hall_gate: NodePath
@export var gallery_gate: NodePath

var _done := [false, false]
var _age := 0.0


func _process(delta: float) -> void:
	_age += delta
	for i in 2:
		var lever: Winch = get_node([hall_lever, gallery_lever][i])
		if lever.tied or _done[i]:
			continue
		_done[i] = true
		var quiet := _age < 0.5      # it was like this when you came in
		get_node([hall_gate, gallery_gate][i]).switch_off(quiet)
		for m: Machine in get_tree().get_nodes_in_group("machines"):
			if m.part == i + 1:
				m.stop(quiet)
		if not quiet:
			Audio.play("slam")
