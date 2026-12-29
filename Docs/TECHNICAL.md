# Technical notes

## Engine
**Godot 4.7.2 stable**, GDScript, Compatibility renderer.

Why: the logs in `%APPDATA%\Godot` show that the owner's earlier game (NOKUREI) ran on exactly this version, with this renderer. Unity 6000.3.24f1 is installed too, but the owner said they normally use something else. No game project existed in this folder before.

The editor is in `Tools/Godot` (official download, checksum verified).

## Run it
- **Play:** `Builds/Release/AshesOfEternity.exe` (main game), `Builds/Beta/AshesOfEternity_Beta.exe` (beta), `Builds/Windows/AshesOfEternity.exe` (older test version with the test room)
- **Edit:** start `Tools/Godot/Godot_v4.7.2-stable_win64.exe` > Import > choose `Game/project.godot` > press F5
- **Level 1 directly:** open `Game/scenes/world/level_1.tscn` in Godot and press F6. In the game: New Game, then Esc skips the opening and level 1 starts. The other places of level 1: `level_2.tscn` (ruins) and `level_3.tscn` (keep). Level 2: `level_4.tscn` (fortress and gold cave), `level_5.tscn` (ogre camp), `secret_1.tscn` (secret place). Level 3: `level_6.tscn` (sword field), `level_7.tscn` (horned fortress). Level 4: `level_8.tscn` (bridge), `palace.tscn` (inside). The file and id numbers count places, not levels.
- **Test room:** own entry in the start menu.
- **Automatic test:** open `Game/tests/self_test.tscn` and press F6, or run `godot --path Game res://tests/self_test.tscn`. Takes about thirty-five minutes, prints a report, and writes screenshots to `%APPDATA%\Godot\app_userdata\Ashes of Eternity\self_test`. It backs up and restores the save file and settings.
- **Last boss only:** `Builds/FinalBoss/AshesOfEternity_Dray.exe`, or open `Game/scenes/world/dray_hall.tscn` in Godot and press F6. Its export preset is "Dray (final boss)": the feature `dray` changes the first scene and the name (`run/main_scene.dray`, `config/name.dray` in `project.godot`), so it has its own settings folder.
- **New Windows build:** Project > Export > Windows Desktop (needs the export templates, Godot offers to download them).

Save file and settings: `%APPDATA%\Godot\app_userdata\Ashes of Eternity\` (`save.json`, `settings.cfg`).

## Controls
Keys are bound by *position*, so on AZERTY the WASD keys are ZQSD. The game shows the names printed on your own keyboard. Names below are QWERTY.

| Key | Action | Key | Action |
|---|---|---|---|
| WASD / arrows | move | M | map (in a level) |
| Shift | hold to sprint | Tab | choose an enemy (test room, like all keys below) |
| J / left click | attack | N | next enemy |
| K / right click | special: rock spikes with a green stone sword, fire gauntlet in the test room | R | stand up again after falling; resets the test room |
| 1 / 2 | healing / mana potion | T | enemy AI on/off |
| Q | change weapon quickly | L | line up the chapter's enemies |
| F11, Alt+Enter | full screen or window | | |
| I | inventory: choose a weapon | | |
| E | interact, talk | H / G | hurt yourself / refill all |
| Esc | pause, save, settings | V | next HUD design (Y: next weather) |
| | | F1 | show/hide the controls |

Gamepad buttons are mapped (`scripts/core/game.gd`, `ACTIONS`) but were never tested with a real gamepad.

## Resolution and pixels
- Game resolution **640 x 360**, shown at whole-number scales (x2 = 1280x720, x3 = 1920x1080). Viewport stretch, nearest filtering, no smoothing.
- One art pixel = one game pixel, with one deliberate exception: **the ogres and the village use chunky pixels, 1 sprite pixel = 2 game pixels** (`"pixel": 2` in their json, `ActorVisual` scales them). The owner chose this look (option C): enemies chunky, player detailed. Do the other chapters the same way. Never scale anything else. The village (level 1, props, rooms) is drawn in big pixels too: every picture is shown at scale 2, positions are even numbers.

## Sizes
| Thing | Height in px |
|---|---|
| **Player** | **56 visible, in a 64 x 64 frame, feet at (32, 62)** |
| Small: Magma Ball, Lost Wisp, Halo Sentinel | 44-52 including flames and halo |
| Human size: Recruit, Ashbound Warrior, Hollow Wanderer | 56-62 |
| Ogres: Raider / Brute / Palace | 66 / 82 / 96 |
| Knights and casters | 76-90 |
| Elites: Golem, Furnace, both Sentinels, Winged Guardian | 104-120 |
| Bosses: Gorath 168 (burning 184), Magma Knight 134, Azrael 140, Immortal King 132, Final Boss 146 | |

Larger figures use larger frames. The exact frame, foot point and hover height are in each `<id>.json`.

## Character folders
`Game/assets/characters/<enemies|npcs>/<id>/` (and `characters/player/`)
- `<id>.png` sprite sheet
- `<id>_frames.tres` Godot SpriteFrames, animations named `<action>_<direction>`
- `<id>.json` frame size, foot point, and hand positions per frame (relative to the feet, with arm angle)

| Animation | Frames | Notes |
|---|---|---|
| idle | 4 | breathing |
| walk | 6 | |
| attack | 4 player, 5 enemies | enemies: 0-1 wind-up, 2-3 strike, 4 recover |
| cast | 3 | player only |
| hurt | 1 | plus a white flash |
| down | 4 | 0-1 falling, 2-3 breathing loop while incapacitated |

The table above is for the player and the first-pass enemies. **Ogres** have their own set per ogre (idle, walk, one animation per move, hurt, down), see `Tools/art_pipeline/build_ogres.py`. In their json `fall` is the number of `down` frames before the breathing loop. The player also has `run` (8 frames).

Directions: player has down/up/left/right. Ogres, Gorath and the final boss have down/up/right (left is mirrored). All others have one view (`side`), because the concept art shows one view, mirrored toward the player.

## Code map (`Game/scripts`)
| File | Job |
|---|---|
| `core/game.gd` | input map, data tables, save file, scene changes |
| `core/settings.gd`, `core/audio.gd` | options, sounds |
| `actors/player.gd` | movement, attack, gauntlet, potions, weapon placement |
| `actors/enemy.gd` | first-pass enemies, driven by data |
| `actors/ogres/ogre.gd` + one file per ogre | ogre moves: `_think` decides, `_move_<name>` plays one move |
| `actors/stone_spikes.gd`, `lobbed_rock.gd`, `shockwave.gd` | ogre and stone-sword effects |
| `actors/ground_blast.gd`, `projectile.gd` | slams, pillars, bolts |
| `world/game_room.gd` | shared by all rooms: HUD, prompts, pause, falling, camera |
| `world/test_room.gd` | enemy spawning and test keys |
| `ui/film.gd`, `intro_specks.gd`, `intro_words.gd` | plays a film: layers that move, light, shakes, text. How a shot is written is explained at the top of the file |
| `ui/intro.gd` | the opening scene, its pictures, text and timing |
| `ui/films.gd` | the films inside the levels; written by `build_films.py`, do not edit by hand |
| `world/level.gd` | story level: blocked areas from data, gate, saving finds |
| `world/village_gate.gd`, `ui/objective.gd`, `ui/level_complete.gd` | gate with guards, goal line, end panel |
| `world/prop.gd`, `world/chest.gd`, `world/fire_glow.gd` | solid things, chest with a weapon, fire light |
| `world/house_door.gd`, `house_room.gd`, `searchable.gd` | going into houses, leaving them, things to look at |
| `world/mill_sails.gd`, `chimney.gd` | anything that loops through frames (mill, waterfalls), smoke |
| `ui/world_map.gd` | map with islands and levels, over a level or the start screen |
| `ui/inventory.gd` | weapons and armor you carry, choose one |
| `world/quest.gd`, `ui/quest_arrow.gd` | the task of a level, the arrow |
| `actors/prisoner.gd`, `world/armor_stand.gd` | villager to untie, hidden clothes |
| `world/boss_fight.gd`, `ui/film_bars.gd` | boss of a level: scene, fight, last words, weapon; dark bars and name |
| `actors/ogres/warden.gd`, `actors/vines.gd` | first boss; vines of the boss and of the player |
| `world/stealth.gd`, `world/high_grass.gd`, `world/key_post.gd` | sneaking: who sees and hears you, grass to hide in, keys on a post |
| `world/travel.gd`, `world/treasure.gd`, `world/calling.gd` | ways between places that are not the road (boat, golden door), things kept for good (golden key), violet flames |
| `world/passage.gd`, `world/cave_bars.gd`, `world/bar_gate.gd`, `world/road_gate.gd` | hole in the rock inside one level, bars of the cave, gate that opens from the inside, barrier on a road |
| `world/sleeper.gd`, `world/lily_exit.gd`, `world/cold_light.gd` | the sleeping chief, the way out of the secret place, light around the statue |
| `actors/ogres/lily_knight.gd` | boss of the secret place |
| `world/weather.gd` | sun, rain, thunderstorm: drops, light, lightning, cloud shadows |
| `world/grave.gd` | somebody buried alive, dig three times |
| `actors/ogres/ogre_spear.gd`, `actors/thrown_spear.gd` | ogre with a spear |
| `actors/ogres/throne_keeper.gd` | Morr, mini boss of level 3; extends the Warden |
| `actors/ogres/gorath.gd`, `world/king_fight.gd` | the King with his two lives; films, talk and gift around the fight |
| `world/winch.gd`, `world/push_gate.gd` | winch with a chain (quest kind `levers`), heavy gate |
| `world/grille.gd`, `world/weapon_drop.gd`, `actors/cell_prisoner.gd` | bars in the ground, weapon to take, villager in a cell |
| `ui/level_complete.gd` | Next level or Save game |
| `shaders/river.gdshader` | flowing water tiles |
| `shaders/burn_away.gdshader` | pictures turning to ash in the opening scene |
| `ui/*` | menus and HUD |

Attack range is measured on the ground from foot to foot, minus the target's radius, so big sprites are not hit by thin air.

## How to add things
- **Enemy:** put its art in a character folder, add a row to `data/enemies.json`. Move types: `melee`, `slam`, `charge`, `shoot`, `ring`, `pillars`. It appears in the enemy menu by itself.
- **Enemy with own moves (like the ogres):** make a script that extends `Ogre`, a small scene, and put `"scene"` in its row in `data/enemies.json`.
- **Level, in Godot:** open `scenes/world/level_1.tscn`. Paint ground with the TileMapLayers under `Ground` (tile set `assets/environment/village/village_tiles.tres`), drag props from `scenes/props/village/` into `World`. Every prop has its foot at the origin and its own collision; `flip` mirrors it, `fades` makes it see-through when you stand behind it. Water and forest tiles are solid. Level settings (goal, size, guards, music) are on the root node.
- **Level, by script:** `Tools/pixel_kit/build_village.py` draws everything and writes level 1, the props, the tile set and the houses. **Running it overwrites `level_1.tscn`, `scenes/props/village` and `scenes/world/houses`,** so after editing them in Godot do not run it any more, or copy them first. `kit.py` and `kit2.py` hold the palettes and one drawing function per thing, `terrain.py` the ground, `rooms.py` the standard room. Since 0.14: `town_kit.py` draws the newer buildings, stalls, animals and furniture, `village_homes.py` lists all homes, rooms, people and chickens (change it there), `build_townsfolk.py` makes the movements of the 15 new people from one front picture each (`townsfolk/base`). In `build_village.py` the function `E(x, y)` moves places of the first plan to the bigger one.
- **Old Ruins, keep and new places, by script:** `Tools/pixel_kit/build_keep.py` writes the keep (`level_3.tscn`, `scenes/props/keep`, `assets/environment/keep`, vine effects) with the pictures of `keep_kit.py`; stone floors are listed in `FL` with the height of the wall below them. `build_ruins.py` writes the ruins and its props; `level_kit.py` has the shared steps (scene writer, props, tile sets, tile layers) for later levels. **Running it overwrites `level_2.tscn`, `scenes/props/ruins` and `assets/environment/ruins`.** In level 2 the hidden tile layer `Ground/Edge` blocks everything that is not open ground; the other layers are only pictures.
- **Places after an approved design (level 2 and later):** `Tools/pixel_kit/plan.py` has the class `Plan`: high ground, water and roads are given in pixels of the reference picture; `stair()`, `hbridge()`, `vbridge()` and `fall()` cut themselves exactly into the cliff or the river; `report()` lists things that stand on a road, in water or on a cliff; `goals()` walks the road to every goal. `design_<name>.py` makes the picture for the owner, `build_<name>.py` turns the very same plan into the level with the tools in `place_scene.py`. Order: `build_camp.py`, `build_cave.py`, `build_lily.py`, `build_fallen.py` (soldiers), `build_field.py`, `build_fort.py` (later ones use props of earlier ones). **`Plan.verify()` looks at every pair of stairs and every waterfall a second time** (joins two levels, cliff on both sides, road at both ends; river above and below as wide as the fall) and the builders of level 3 stop when something is wrong. **They overwrite `level_5.tscn` and `houses/camp_hall.tscn`, `level_4.tscn`, `secret_1.tscn`, and the folders `camp`, `cave`, `lily` in `scenes/props` and `assets/environment`.**
- **A place you can leave and come back to:** `Level.travel(scene, marker)` puts the state of this place in `kept` of the save file and lets you appear at a Marker2D in the World of the other one. `things` in the save file is what you keep for good.
- **Quest with a key first:** `key_item` = a KeyPost, `opens` = what `set_shut(false)` is called on, `no_return` = the gate opens as soon as everybody is free.
- **Sneaking in a level:** add a Node2D named `Stealth` with `stealth.gd` (z_index -6). All ogres in that level then have to see or hear you first. `sight` = how far they see, `look` = where a guard without `patrol` looks. Hiding places: `scenes/props/camp/grass_0..3.tscn`.
- **Terrain tiles:** each terrain picture has 16 blocks of 8 x 8 tiles. Block number = filled corners (1 top left, 2 top right, 4 bottom left, 8 bottom right). Inside a block take the tile at (column mod 8, row mod 8), so the pattern runs on.
- **Missions after the King:** steps, places, people and words are in `data/errands.json`; what happens at a step is in `scripts/world/errands.gd` (things it needs are put into the level while playing, the level scenes stay as they are). `progress.mission` in the save file is the id of the step (`progress.errand`, a number, up to 0.15). `goal` is a riddle and may not name the place, `hint` is what the innkeeper says, `gossip` what other people say, `find` + `at` + `foes` put something to find into a level (`scripts/world/find_spot.gd`). `wheel_lock.gd` is the lock on the wardrobe, `chain_stone.gd` the stones at the Lily Grave. Pictures: `Tools/pixel_kit/build_mission_art.py`, garb: `build_wanderer.py`.
- **Bow:** `shoot` = arrow kind, `shoot_speed`, `stance` bow in `data/weapons.json`. **Black hole:** ability `black_hole` with `hole_reach`, `hole_time`, `hole_damage`, `hole_end`.
- **Enemy in the simple style with movements:** put the front picture in `Tools/art_pipeline/simple/<id>.png` and run `build_simple.py <id>`; it uses the old rig and writes `characters/enemies/<id>_simple`. Then set `"body"` in `data/enemies.json`.
- **Somebody who walks about:** an `npc.tscn` with `route` (points relative to where he stands) and `speed`; his character folder needs an animation `walk_side`. `critter.gd` is for animals without collision.
- **House:** put a Node2D with `house_door.gd` at the foot of a door, choose a `room` scene and a `title`. A room is a scene with `house_room.gd` on the root, 640 x 360, `exit_point` just above the mat. Copy one from `scenes/world/houses` and change furniture, villager and the `searchable.gd` texts (`gift` = "", "health" or "mana").
- **Quest:** add a row to `data/quests.json` (kind `ogres`, `prisoners` or `take` with `item` = a KeyPost in `World`, all texts, `hint` = from how many left the arrow helps), add a Node named `Quest` with `quest.gd` to the level, fill in `quest_id` and `giver` (an `npc.tscn`). Prisoners are `scenes/actors/prisoner.tscn`. `gatekeepers` of the level is extra: those enemies must be down as well. In `data/npcs.json` `thanks` is what a villager says when the quest is done, `freed` when he is untied.
- **Boss of a level:** put an ogre scene with `passive = true` in the level, add a Node named `BossFight` with `boss_fight.gd` (boss, the two bars, `ring` = where the scene starts, `reward` = weapon id, `talk_id` = row in `data/npcs.json` with meet, again, beaten, after, title, music) and a Marker2D `World/BossStart`. It unlocks when the quest is done and opens the gate when the boss kneels.
- **Cells with a key:** `key_holder` in the quest = name of the ogre in `World`; cells are `scenes/props/keep/cell.tscn`.
- **Film in a level:** draw the pictures and write the shots in `Tools/pixel_kit/build_films.py` (`python3 build_films.py show 5 2.0 3.5` shows shot 5 at these seconds), run it, then `Film.play_over(level, "name", callback)`. `end_film` on the root of a level shows one when you walk out at the end.
- **Inside of a castle:** `Tools/pixel_kit/castle.py` (class `Castle`): rooms are cut out of thick walls, `rug()`, `lamp()`; walls, tops, light and collision follow by themselves. `design_palace.py` is the plan, `build_palace.py` writes the level, `palace_kit.py` the furniture. The size of a place is set with `PLACE=columns x rows x scale` in the environment. Order: `build_bridge.py`, then `build_palace.py`.
- **Quest with levers:** kind `levers`, every `Winch` in the level counts. `side_key` = a KeyPost for cells that are not part of the task.
- **Weather of a place:** by chance, see `CHANCE` in `weather.gd`. `fixed_weather` on the root of a level sets it (`none` = no weather at all), `dry` lists rectangles without rain. Sounds and bus: `build_weather.py`, `Audio.weather()`, bus `Weather`.
- **Buried people:** `scenes/props/field/mound.tscn` with an `npc_id`; they count for a quest of kind `prisoners`.
- **Enemy with the body of another:** `"body"` in its row in `data/enemies.json`.
- **What a level remembers:** `room` in the save file (ogres down, freed people, quest step, emptied drawers). It is written by `Level._room_state()` and cleared at the end of the level.
- **Armor set:** paint it over the four base pictures in `Tools/art_pipeline/build_armor.py` (letters per pixel), run it, add a row to `data/outfits.json`. All movements follow by themselves. The same script writes the traveler. Extra villagers: `build_people.py`.
- **Weapon stance:** `STANCE` in `player.gd`; `"stance": "shoulder"` in `weapons.json` for big swords, `"haft"` for weapons with a big head. The hand over the grip is the same piece of the body picture drawn once more (`_draw_fist`).
- **Ogre patrol:** put points (relative to the ogre) in `patrol`, set `sight` in pixels, and the area it may not leave in the metadata `room`.
- **Map:** `Tools/pixel_kit/world_map.py` draws all islands (roads, rivers, cliffs, props per island in `IS`) and writes `assets/maps` and `data/world.json`. **Running it overwrites `world.json`**; built levels are listed in `SCENES` in that script.
- **Levels and places:** `level` and `place` of every row in `world.json`. The end panel only comes after the last place of a level (`Game.is_last_place`).
- **Next place goes live:** put its scene in `scene` of that level in `data/world.json`, and also in `SCENES` in `world_map.py`. The end panel, Continue and the map follow by themselves. The order in the file is the order of the story.
- **Start screen:** `Tools/pixel_kit/build_title.py` draws the layers and the name, `scripts/ui/menu_picture.gd` moves them.
- **Opening scene pictures:** `Tools/pixel_kit/build_opening.py` (one function per picture, `python3 build_opening.py` writes all layers) with the tools in `film_kit.py`. Text, times, movement and moving parts: `SHOTS` in `scripts/ui/intro.gd`.
- **Weapon:** all sprites are already in `assets/weapons`. Move the id from `art_only` to `playable` in `data/weapons.json` and give it numbers. This works for anything that is swung. Bows, shields and gauntlets need new code.
- **HUD per chapter:** call `hud.set_tier(0..3)`.
- **New concept art to sprite:** `Tools/art_pipeline`. Add the figure to `figs.py` (image, x-range, height), its limbs to `rigs.py`, then run `python build_all.py <name>`. Needs Python with numpy, pillow, scipy, opencv-python, PyMaxflow, plus ffmpeg for the music.
  - Warning: `build_all.py` overwrites the generated files in `Game/assets`. If you repaint a sprite by hand, save it under another name or stop generating that figure.

## Fonts and sound
Fonts are open source (SIL OFL, licences beside the files). `body_jersey15.ttf` is Jersey 15 with a redrawn "K", because the original looked like an "H". Sounds and music are generated by `build_audio.py`, the boss themes by `build_boss_music.py`; no outside samples.

## The last boss (0.12.2)
- Code in `Game/scripts/dray`: `dray_room.gd` (the flow: walk, film, talk, fight, film, fight, film), `dray.gd` (extends Ogre, one `_move_<name>()` per move), `hall_view.gd` (pictures of the place in both lives), and one small file per attack. `LostSoul` belongs to the player (ability `souls` in `weapons.json`).
- As its own program the hall is the first scene, and a first scene is made **before** the autoloads have read their data. Read `Game.npcs` in `_ready`, never in a variable at the top.
- **Figure:** `Tools/pixel_kit/dray_puppet.py` paints every frame from joints (two-bone arms and legs); cape and hair are strings that swing (class `Cloth`). `build_dray.py` holds the poses of all moves; a move is `{frame: (pose, easing)}`. Look at one with `python build_dray.py show combo right 1`. Pictures are cut to size, the frames use `AtlasTexture.margin`.
- `build_ashcloak.py` hangs the same kind of cloth on every picture of the traveler.
- **Arena:** `design_void.py` (the picture), `build_void.py` (layers for the game), then `void_outline.py` (where you can walk, `void.json`). **Films:** `build_ender_films.py`, texts and timing there. **Effects:** `build_dray_fx.py`. **Music:** `Tools/art_pipeline/build_ender_music.py`. **Wind and sounds:** `build_wind.py`.
- `GroundBlast` with damage 0 is only a warning on the floor. `GameRoom.lean` = how far the camera leans toward a boss.
- **Figure since 0.12.1:** the approved figure (`ender_kit.ender()`) is laid as a texture over the joints: `tex()` (cached in `/tmp/wd/tex_*.npz`, delete it after changing `ender_kit.py`), `Rig.body()`, `drawcape()`; arms, legs and sword are painted on top. After `build_dray.py` run `build_void.py`, `void_outline.py`, `build_ender_films.py` (the sleeper on the throne uses the same figure).
- **Difficulty** sits in `dray.gd`: `_rate()` (speed), `_cool["pause"]` (breath between moves), the cooldown table in `_think()`, damage per move; health in `data/enemies.json`. Kinder rules only for this room: `player.safe_time`, `player.heal_amount` in `dray_room.gd`. `reached_sky` is the restart point of the second life. Loudness per weather sound: `LOUD` in `audio.gd`.
- **Ending:** `dray_room.gd` `_won()` -> film `rest` -> `BrokenScythe` on the floor (`broken_scythe.gd`) -> `take_scythe()` -> film `reborn` -> outfit `death`, weapon `death_scythe`. The film is in `Tools/pixel_kit/build_reborn.py` (preview: `python build_reborn.py SCENE sec sec`), it is written out together with the others by `build_ender_films.py`. `extract_hero.py` cuts the two figures out of the character sheet into `hero_figures.npz`; `build_deathrobe.py` makes `characters/player_death` (run it before the films). Music: `build_ender_music.py dawn`, one beat is one second, in step with the film.
- `Dray.bite()` is how much harder everything hits in the second life.

## Public version and website (0.13.0)
- `Game.is_release()` is true in exports with the feature `island1`. What is left out is in the `exclude_filter` of the presets in `export_presets.cfg`. New files of later islands must be added there, or they end up in the public version.
- `data/ending.json` holds the enemies, weapons, clothes and words of the ending; `Game` adds them to the other tables if the file is there.
- `Tools/website/build_release.py <godot> main` makes the main game (`Builds/Release`), `… beta` makes the beta (`Builds/Beta` and `Website/game`; needs the export templates of Godot 4.7.2 for the web). Same project, same code: the beta has the feature `beta` (`Game.is_beta()`). `data/beta.json` says after which place it ends and what it says there; `Game._end_of_beta()` empties the places behind it, and the `exclude_filter` of the beta presets leaves their scenes, pictures and music out. **A new place in the main game: add its folders to the `exclude_filter` of both beta presets.** The beta saves in `save_beta.json`; the main game takes that over when it has no save of its own. The browser version has no threads, so GitHub Pages needs no special settings. `index.wasm` is stored packed (`index.wasm.packed`, gzip); `js/play.js` unpacks it while it loads.
- `Tools/website/build_site_assets.py` makes the pictures of the site from the game files; `take_maps.gd` made the pictures of whole levels in `Tools/website/maps`.
- Ground of the site: `Website/js/world.js` (corner tiles as in `plan.py`: land, water, cliff, woods, path; `PLANS` = one plan per page; `.panel` elements are kept free, `data-zone` marks the parts of a page). Moving things: `Website/js/life.js` (`Life.spit(element, names)` throws things out). Names of things: `Website/data/world.js`, chosen in `world()` of `build_site_assets.py`.
- In the browser the page is in charge of the size: `window.gameFullscreen()` and `window.gameKeys` in `js/play.js` and `js/site.js` are used by `settings.gd` and `game.gd`.
- **Two hands on a weapon:** `"hands": 2` in `data/weapons.json`, and where the hands are on the handle (`hands`, pixels from the top of the picture) in `assets/weapons/weapon_sprites.json`. The player then uses `free.png` (the same movements without arms, made together with `player.png`) and `player.gd` draws both arms with an elbow to the handle, from `arm.png` of the outfit. Positions per view and movement: `HOLD` in `player.gd`. After changing clothes run `Tools/pixel_kit/build_arms.py all`: it makes all outfits, both sheets and the arms.

## The volcano (0.23.0)
- **Order of building**: `Tools/pixel_kit/build_ashfoes.py` (spearman, worker, ashbound, lizard, ball; about a minute) and `Tools/art_pipeline/build_simple.py magma_golem living_furnace`; `build_townsfolk.py cinder ferro ilse aurelio`; `build_ash1.py`, then `build_ash2.py`; `Tools/art_pipeline/build_ash_music.py`.
- Trees deeper in the wood get darker by `shaders/deep_wood.gdshader`, not by extra pictures. The factory uses the pictures of `ash` where they are the same.
- `ash_level.py` turns a design (`design_ash1.py`, `design_ash2.py`) into a scene: own ground pictures in `assets/environment/ash`, moving lava (`shaders/lava.gdshader`), the glow beside the lava as one picture over the ground, a prop scene for everything that stands. `reserve()` complains when an added person or potion stands in something.
- The inside of the factory is one picture under the props (difference between the drawing before and after `inside()`); where you can walk comes from `inwalk`.
- `AshFoe` (on top of `Ogre`): legs move as fast as they go, `circle()` = walk around the player. New moves as always `_move_<name>()`.
- Quest kinds now: ogres, prisoners, levers, fires, take. A level saves caught fires under `free`, like prisoners and levers.
- `Machine` = a prop with a sheet: the first `loop` pictures move, the last one stands still, `part` = the lever that stops it.
- `Level._gate_waits`: who walks back through a gate with the key still down is not sent through it again.
- `pull` in `data/weapons.json`: `ChainThrow` draws the chain; small enemies (radius under 18) come to you.

## The secret quest and lava you can walk through (0.25.0)
- `scripts/world/wanderer_quest.gd` runs the quest in the four places that belong to it (`PLACES`), words in `data/wanderer.json`. `progress.wanderer` = step (0 to 6), `progress.ash_helm` = helmet found. `Npc.interact` asks it first. `StorySpot` = a spot whose prompt and action come from the script.
- `Game.dress_up()` swaps the pictures and words of an outfit when the story changes it (`"more"` in `data/outfits.json`): Ashbound Armor with helmet, garb without key.
- **Lava** is a wall of its own: `Ground/LavaEdge` and `LavaWalls` on physics layer 8 (`Player.LAVA_LAYER`), made by `AshScene.lava_edge()`. `Level._mind_the_lava()` gives the layer to the player and the enemies; `Player.is_lava_proof()` leaves it out. `Ground/Edge` still holds everything else. Falls, and lava right beside a bridge, stay shut for everybody. Shots fly over lava now. Rows in `enemies.json` with `lava_proof` ignore it (Sylval).
- The shader `actor.gdshader` has `sunk`: how many pixels from the feet are under the lava.
- `ashen_secret.tscn`: cave and hall are one scene, the gate brings you from one to the other (`Level.go_through`), the camera stays in one of the two. Light: one picture (`ashcave/dark.png`) multiplied over everything, computed by `light_map()` in `build_ashcave.py`.
- `actors/lava_stream.gd` is used by Sylval and by the Molten Greatsword.
- Pictures: `sylval.py` (all movements, from parts of the owner's Magma Knight and Ashbound drawings), `build_ashhelm.py` + `build_secret_people.py` (helmet, wanderer), `build_secret_weapons.py` (both swords from the owner's pictures, kept in `ash_parts`), `build_wanderer.py` with `NOKEY=1`, `design_ashcave.py` (approved picture) + `build_ashcave.py` (level), `design_secret_pages.py` (pages of the design). Order: `build_ash1.py`, `build_ash2.py`, `build_ashcave.py`.

## Volcano, level 2 (0.26.0)
- **Fight**: `actors/ash/magma_lord.gd` (moves; pictures with `b_` in front belong to the second half, `u_` = the same blow with the sword behind him, for a player who stands higher up; `_show(name, seconds)` finds the picture with `times` from `magma_lord.json`, `_mark()` the moment of a blow; `broke`, `show_pose()`, `rise()`), `world/magma_fight.gd` (a BossFight with the film in the middle and the big film afterwards), `world/ash/arena_floor.gd` (cracks, columns of lava, light), `fire_ring.gd`, `crack_line.gd`, `sky_drop.gd` (feathers and stones that fall, with their shadow), `fire_walls.gd` (all ways into the hall shut at once).
- **Escape**: `world/ash/lava_chase.gd`. The picture `ashrun/flow.png` holds for every place how far it is from the door (red * 256 + green, blue = rock); the shader `rising_lava.gdshader` shows everything nearer than `front`. The lava goes slower when it is close and quicker when you are far ahead (`SLOWEST`, `FASTEST`, `LIKES`).
- **Damage**: `world/ash/eruption_damage.gd`, called by `Level` once `ashen_4` is done. Lists of rocks per place in `ROCKS`.
- `"straight": true` in `world.json` (not used now): no "level complete" screen, on to the next place at once. A quest without a giver starts with the work.
- Weapon row `"shield": true`: `Player._block()`. Film layer option `size` 1 = fine pixels.
- Pictures: `build_magma_knight.py` (poses in time) with `magma_knight2.py` (the parts of the drawing as maps of colour numbers; only the finished picture is made small, so colours never flicker). `build_magma_boss.py` and `magma_boss.py` are the first version, not used any more. Also `build_magma_fx.py`, `build_eruption_film.py` (times and words in `eruption_shots.py`; `build_films.py` writes `films.gd`), `build_ash3.py` to `build_ash6.py` after `build_ash2.py` and `build_ashcave.py`. Music: `build_ash_music.py magma escape azrael`.
- `tests/volcano2`, one part only with `PART=1` to `4`.

## Undead island, level 1 (0.29.0)
- **Order of building** (`Tools/pixel_kit`): `build_vorath.py` (pictures and moments, `check` = arms and legs), `build_hollow_folk.py`, `build_hollow1.py`, `build_hollow2.py` (with `hollow_homes.py`), `build_hollow3.py` (star room and cosmos), `build_star_film.py` (words and times in `star_shots.py`; also writes `films.gd`). Data rows: `hollow_data.py`. Music: `Tools/art_pipeline/build_hollow_music.py`.
- **Ground**: one painted picture per place with a mask for the water (`shaders/night_water.gdshader`); the tiles only say where you can walk.
- **Vorath**: `actors/hollow/vorath.gd` (moves), `star_fx.gd` (everything he throws, one small class each), `star_hole.gd`. Two sheets with the same layout; `_dress()` changes the sheet for the second half. `world/hollow/cosmos.gd` is the arena (edge, reflections, `shrink`), `vorath_fight.gd` the scenes, `star_gift.gd` the reward, `star_door.gd` the way out. This place never calls `Level.finish()`: `Game.complete_level("hollow_secret")` as soon as he kneels.
- `progress.star_awake` = the Star Eater is really yours (otherwise `Game.load_progress` puts it to sleep again).
- **The One Before You**: `actors/hollow/one_before.gd` steers `shadow_you.gd`, a second Player; `echo_run.gd` = his echoes.
- **Test**: `tests/hollow`, PART=1 shore, 2 houses, 3 road, 4 the one before you, 5 star room and the whole secret, 6 pictures of every attack (MOVE=name), 7 dodging (MOVE=a,b).

## Volcano, level 4 (0.28.0)
- **Order of building**: `build_volcano_king.py` (pictures and moments of the boss, `check` = angles of arms and legs), `build_king_fx.py fx` and `films`, `build_films.py` (words and times in `king_shots.py`), `build_king1.py` (stairs), `build_coldcave.py`, `build_king2.py` (castle; needs `ashhall/lava_wall`). Music: `build_ash_music.py volcano castle`.
- **Films**: new options `cols`, `rows` in `Film` for pictures with more than one row of frames. `Level.start_film` = film the first time you enter a place.
- **Film at the end** (`crossing`): `build_boat_film.py show` (contact sheet), uses the game pictures of Azrael and the Cloak of Death.
- **Boss**: `actors/ash/volcano_king.gd` (moves), `lava_fist.gd`, `sun_wave.gd`; `world/ash/volcano_fight.gd` (films, second half), `lava_pour.gd`. `b_` = second half, `u_`/`d_` = to somebody higher or lower. `_slow()` stretches the moment in which he pulls his arm back. His feet are not in the middle of his pictures: `_stand()`.
- **Water**: `LavaStream.water()`; weapon data `"water": true`; bonus in `VolcanoKing.take_hit` only when `lit`.
- **Inner places of any size**: `HouseRoom.area` and `look`; a door may have `back` (where you come out). `ColdRock` = breakable rock that becomes such a door, remembered in `found_things`.
- **Test**: `tests/king`, PART=1 stairs, 2 castle, 3 cave and axe, 4 the whole fight, 5 dodging (MOVE=fists for one attack).

## Volcano, level 3 "Peace" (0.27.0)
- Quest kind `stones`: `StonePile` (`world/ash/stone_pile.gd`, group `stones`, `npc_id`; words in `npcs.json`: `calls`, `hello`, `freed`, `lines`). It is `hittable` like an enemy; six hits, a heavy weapon counts double. Saved under `free`.
- `azrael_guest.gd` runs the meeting (words `data/azrael.json`), `cloak_drop.gd` is a `KeyPost` that only appears when he goes and gives the outfit. `progress.azrael`: 1 = he told you, 2 = you told the old wanderer.
- `ashen_7`: `CaveRoof` (z 24) is the mountain around the cave, `Dark` (z 25) is multiplied, `Beam` (z 26) is added.
- Pictures: `azrael_ogre.py`, `design_peace1.py`/`build_peace1.py`, `design_peace2.py`/`build_peace2.py` (after `build_ash6.py`, which now only counts for its rocks), `build_peace_people.py`, `build_blackcloak.py` (since 0.27.1 drawn from shapes, writes both sheets at once; its pictures are 160x80 with the feet at 80,76 because of the cape, so read `frame` and `foot` from the json and never assume 64x64), then `build_arms.py`.
- A level without enemies says "Nobody had to be hit today." at the end.

## Easter egg mission "The Forgotten Landing" (0.30.0)
- `world/hollow/landing_quest.gd` runs it, step in `progress.landing` (NONE, RIVER, CHIEF, BEATEN, ORLA, HOME), words in `data/landing.json` (per person the step from which on he says it). `Level` makes one in every place of `PLACES`, `Npc.interact` asks it first. The place `landing` is not in `world.json`: it is not on the map.
- **Boss**: `actors/hollow/unclaimed.gd` (moves), `dead_fx.gd` (arm, boat, mouth, light, walkers, the black on the ground), `world/hollow/unclaimed_fight.gd`, `hands_fence.gd`. Two sheets with the same layout, `_dress()` changes them when the faces wake up. `unclaimed.json` also has the place of the lantern in every picture (`lamp`).
- **Staff**: `actors/hollow/open_ground.gd`, ability `open_ground` in `weapons.json`. `Enemy.in_dark` = held without vines.
- **Order of building** (`Tools/pixel_kit`): `unclaimed_cut.py` (approved look, from the owner's drawings), `unclaimed_rig.py` (the parts), `build_unclaimed.py` (865 pictures), `build_unclaimed_fx.py` (arms, shadows, boats, people, staff), `build_landing.py` (island, plan in `design_unclaimed.py`), `landing_data.py` (rows in the shared data files). Music: `art_pipeline/build_hollow_music.py orla unclaimed`.
- Test: `tests/landing` PART=1 story, 2 pictures of every attack, 3 dodging (MOVE=a,b), 4 the staff, 5 pictures for a gif.

## Smooth movement (0.30.1)
- Physics interpolation is on in the project, but switched off for the root: only nodes that call `Settings.glide()` move between two steps (player, `Enemy`, `Projectile`, thrown boats, walkers). Their children keep their place on them. After a jump to another spot: `reset_physics_interpolation()`.
- `SteadyCamera` (made by `GameRoom`) sets the canvas transform right before drawing: either the player keeps his spot on the screen (the camera follows him) or the world stands still. With zoom it does nothing. `Player.smooth_position()` = where he is drawn now.
- `PixelShapes.ring()` keeps the rows of every size. `Audio` keeps every sound after the first time.

## The two long quests (0.31.0)
- `scripts/world/quests/`: `LettersQuest` and `HouseQuest` are made by `Level` in every place of their `PLACES`; `Npc.interact` asks landing, letters, house, wanderer, errands, quest. Steps are saved as `progress.letters`, `letter_a` to `letter_d`, `reader`, `factory`, `house`. `LetterPaper` = a letter you read. `QuestFight` = a boss fight that belongs to a quest and not to a level (`ReaderFight`, `ShadowFight`).
- `scripts/actors/quests/`: `QuestBoss` (pictures by time, half-way break, tired moment) with `Reader` and `LastShadow`; what they throw is in `paper_fx.gd` and `shade_fx.gd`; `WaxSeal` and `LilyLight` are the specials of the two weapons.
- Places indoors are painted rooms: `Tools/pixel_kit/build_quest_rooms.py` (one picture, things on it as sprites with a solid foot, walls as boxes). Garden: `design_stay.py`, `stay_kit.py`, `build_stay.py`.
- Bosses: `reader.py` / `oldshadow2.py` (cut from the owner's drawings), `build_reader.py` / `build_oldshadow.py` (movements), `boss_pack.py` (shared: poses in time, one sheet, 255 colours). `build_reader.py` needs about 20 minutes.
- Small things, weapons, people: `build_quest_fx.py`. Words and numbers in the shared data files: `quests_data.py`. Design pages: `design_quests_pages.py`, `quest_scenes.py`.
- A lambda in GDScript takes a local variable as it is at that moment: a spot that has to remove itself sits in an array (`spot[0]`).
