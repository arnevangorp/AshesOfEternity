class_name Intro
extends Film
## Opening scene after New Game: how the world lost its death. Pictures in moving layers, short text, no voices.
## How a shot is written down: see Film. The pictures are drawn by Tools/pixel_kit/build_opening.py.

const SHOTS := [
	{"time": 11.5, "lines": [[1.0, "Long ago, Death walked beside every living soul."], [6.0, "A quiet guide, waiting at the end of the road."]],
		"layers": [["1_sky", Vector2(-24, -10), Vector2(-32, -8)], ["1_far", Vector2(-22, -20), Vector2(-36, -18)], ["1_land", Vector2(-46, 30), Vector2(-74, 32)], ["1_walk", Vector2(-2, -20), Vector2(30, -20), {"frames": 4, "fps": 3.0, "step": 1.0}], ["1_front", Vector2(-20, 86), Vector2(-104, 86)]], "specks": ["petal", 18]},
	{"time": 7.0, "lines": [[0.8, "But in a golden land, people dreamed of a life without end."]],
		"layers": [["2_sky", Vector2(-40, -22), Vector2(-40, -14)], ["2_far", Vector2(-38, -14), Vector2(-42, -4)], ["2_mid", Vector2(-42, -34), Vector2(-48, -16)], ["2_near", Vector2(-52, -2), Vector2(-66, 18)], ["2_front", Vector2(-76, 28), Vector2(-100, 46)]], "specks": ["gold", 30]},
	{"time": 6.0, "lines": [[0.6, "And one day, deep below their city, they found it."]],
		"layers": [["3_back", Vector2(-40, -44), Vector2(-54, -50)], ["3_pillars", Vector2(-38, -44), Vector2(-57, -50)], ["3_spring", Vector2(-38, -44), Vector2(-60, -50), {"frames": 4, "fps": 7.0}], ["3_stairs", Vector2(0, -42), Vector2(-32, -52)], ["3_front", Vector2(-20, -16), Vector2(-90, -24)]], "specks": ["gold", 30]},
	{"time": 10.5, "lines": [[0.8, "A potion of infinite life."], [5.0, "Whoever drank it would never grow old."]],
		"layers": [["4_window", Vector2(-30, -10), Vector2(-30, -6)], ["4_rays", Vector2(-30, -10), Vector2(-30, -6), {"frames": 4, "fps": 5.0}], ["4_pillars", Vector2(-30, -14), Vector2(-30, -2)], ["4_altar", Vector2(-30, -10), Vector2(-30, -2)], ["4_flask", Vector2(128, 10), Vector2(128, 18), {"frames": 4, "fps": 6.0, "bob": 2.0}], ["4_crowd", Vector2(-70, 60), Vector2(-70, 44)]], "specks": ["gold", 40]},
	{"time": 10.5, "lines": [[0.8, "But Death still came. That was the order of the world,"], [5.2, "and no potion could change it."]],
		"layers": [["5_room", Vector2(-34, -16), Vector2(-46, -16)], ["5_bed", Vector2(14, -6), Vector2(0, -6)], ["5_death", Vector2(196, -26), Vector2(150, -26), {"frames": 4, "fps": 3.0, "by": 0.7, "step": 1.0}]], "specks": ["soul", 16]},
	{"time": 11.5, "lines": [[0.8, "Until one day, a lone figure raised his blade"], [5.6, "and killed Death."]], "kill": 5.4,
		"layers": [["6_sky", Vector2(-46, -16), Vector2(-54, -12)], ["6_death", Vector2(104, -28), Vector2(90, -34), {"dies": true}], ["6_hill", Vector2(-14, 68), Vector2(-34, 64)], ["6_figure", Vector2(34, 10), Vector2(14, 6), {"frames": 4, "fps": 7.0}]], "specks": ["ash", 26]},
	{"time": 7.5, "lines": [[1.0, "The scythe broke. And the road lost its end."]],
		"layers": [["7_sky", Vector2(-24, -8), Vector2(-32, -8)], ["7_far", Vector2(-24, -18), Vector2(-36, -18)], ["7_land", Vector2(-118, 32), Vector2(-134, 32)], ["7_scythe", Vector2(-46, -26), Vector2(-74, -26)], ["7_shaft", Vector2(16, 80), Vector2(-14, 80)], ["7_front", Vector2(-40, 96), Vector2(-82, 96)]], "specks": ["ash", 30]},
	{"time": 11.0, "lines": [[0.8, "Now nobody can die."], [4.4, "Not the old. Not the sick. Not those in endless pain."]],
		"layers": [["8_sky", Vector2(-66, -14), Vector2(-54, -14)], ["8_ruins", Vector2(-72, -14), Vector2(-48, -14)], ["8_far", Vector2(-104, -6), Vector2(-44, -6)], ["8_tree", Vector2(166, -30), Vector2(230, -30)], ["8_people", Vector2(-210, 12), Vector2(-60, 12), {"tread": 1.0}]], "specks": ["ash", 26]},
	{"time": 12.0, "lines": [[0.8, "A thousand years have passed."], [5.0, "And one traveler sets out, to bring mercy back to the world."]],
		"layers": [["9_sky", Vector2(-40, -44), Vector2(-40, -26), {"by": 0.9}], ["9_isles", Vector2(-40, -44), Vector2(-40, -26), {"by": 0.9}], ["9_cliff", Vector2(-24, 96), Vector2(-34, 38), {"by": 0.9}], ["9_traveler", Vector2(-4, 24), Vector2(-14, -34), {"frames": 6, "fps": 8.0, "by": 0.9}]], "specks": ["petal", 40]},
	{"time": 6.5, "lines": [], "title": "Ashes of Eternity",
		"layers": [["10_night", Vector2(-20, -10), Vector2(-20, -6)], ["10_lily", Vector2(115, 58), Vector2(115, 62), {"frames": 4, "fps": 3.0}]], "specks": ["soul", 26]},
]


func _init() -> void:
	shots = SHOTS
	dir = "res://assets/intro/"
	track = "music_intro"


func _after() -> void:
	Game.change_scene(Game.story()[0].scene)
