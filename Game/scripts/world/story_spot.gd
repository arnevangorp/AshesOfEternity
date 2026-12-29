class_name StorySpot
extends Node2D
## A spot that says and does what the story tells it to. label() gives the words for the prompt ("" = nothing here), act() is called when you use it.

var label := Callable()
var act := Callable()
var reach := 40.0


static func put(parent: Node, at: Vector2, p_reach: float, p_label: Callable, p_act: Callable) -> StorySpot:
	var s := StorySpot.new()
	s.position = at
	s.reach = p_reach
	s.label = p_label
	s.act = p_act
	parent.add_child(s)
	s.add_to_group("interactable")
	return s


func prompt() -> String:
	return label.call()


func interact(_room: Node) -> void:
	act.call()
