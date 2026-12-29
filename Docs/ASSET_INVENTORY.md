# Asset inventory

Concept files are named by the first 8 characters. `ConceptArt/` was not changed. (The folder is really spelled "Volacno".)

The owner sorted the weapons into `Weapons/Ogre` and `Weapons/Volcano` in the second session. `99265c6c` is in both: the green stone sword is for the ogre chapter, the molten one for the volcano.

Status: **done** = playable first pass, **art only** = sprite made but not used in play, **to do** = nothing made yet.

## Enemies
| Concept file | Design | Game id | Views | Status |
|---|---|---|---|---|
| `Ogre/6f90d34e` | Smaller adult ogre | `ogre_raider` | down/up/right | done, second pass: chunky pixels, own moves |
| `Ogre/6bf34e25` | Larger green ogre | `ogre_brute` | down/up/right | done, second pass: chunky pixels, own moves |
| `Ogre/4b2b1e75` | Massive armored palace ogre | `ogre_palace` | down/up/right | done, second pass: chunky pixels, own moves |
| `Ogre/2633ced5` | King Gorath (boss) | `king`, `king_burning` (first version: `gorath`, not used) | down/up/right | done, third pass: larger, two forms (`build_king.py`) |
| `Volacno/699a54e0` | Small magma ball | `magma_ball` | side | done |
| `Volacno/699a54e0` | Ashbound warrior | `ashbound_warrior` | side | done |
| `Volacno/699a54e0` | Magma golem | `magma_golem` | side | done |
| `Volacno/8e301a86` | Living furnace | `living_furnace` | side | done |
| `Volacno/8e301a86` | Magma knight (boss) | `magma_knight` | side | done |
| `Undead/35ab841a` | Lost wisp | `lost_wisp` | side | done |
| `Undead/35ab841a` | Hollow wanderer | `hollow_wanderer` | side | done |
| `Undead/35ab841a` | Spectral guardian | `spectral_guardian` | side | done |
| `Undead/23ff486c` | Soul caller | `soul_caller` | side | done |
| `Undead/23ff486c` | Underworld sentinel | `underworld_sentinel` | side | done |
| `Undead/23ff486c` | Azrael (boss) | `azrael` | side | done |
| `Eternal/63605ddf` | Floating halo sentinel | `halo_sentinel` | side | done |
| `Eternal/63605ddf` | Paladin recruit | `paladin_recruit` | side | done |
| `Eternal/63605ddf` | Radiant knight | `radiant_knight` | side | done |
| `Eternal/3be2c659` | Lightkeeper | `lightkeeper` | side | done |
| `Eternal/3be2c659` | Eternal sentinel | `eternal_sentinel` | side | done |
| `Eternal/e7776e79` | Paladin archer | `paladin_archer` | side | done |
| `Eternal/e7776e79` | Radiant winged guardian | `winged_guardian` | side | done |
| `Eternal/e7776e79` | Immortal king (golden staff) (boss) | `immortal_king` | side | done |
| `Eternal/3be2c659` | Immortal king (red sash, earlier file) (boss) | `immortal_king_alt` | side | done |
| `final/a76bb326` | Dark king with broken halo and black hole, 3 views and a power pose (boss) | `final_boss` | down/right/up | done. Name unknown |
| - | **Veil of Shadows enemies** | - | - | **no concept art exists** |

## Main character
| Concept file | Content | Made from it | Status |
|---|---|---|---|
| `Main character/8a00645b` | Basic traveler, 4 views | `characters/player/` | done |
| `Main character/73203f24` | Six outfits, front view only | `characters/player/outfits_reference/` 1 traveler, 2 Ironfang, 3 Ashen, 4 Hollow, 5 Gilded, 6 Death form | art only |
| - | Outfit 2 (Ironfang armor), all directions and movements | `characters/player_ironfang`, drawn by `build_armor.py` after the front view | done |
| - | Side and back views of outfits 3-6 | same way, one per chapter | to do |
| - | Village Chief, Runaway, Carpenter, Grandmother, Miller | `characters/npcs`, made by `build_people.py` from the four villagers | done |

The outfit chapter names are my reading of their colours and order.

## HUD, potions, home screen
| Concept file | Content | Made from it | Status |
|---|---|---|---|
| `Main character/b312c038` | Four health and mana bar designs | `ui/hud/hud_t1..t4` (frame and fill separate) | done |
| `Main character/5b0c0581` | Healing and mana potion, 3 views | `items/potion_*` (front view, HUD size and small) | done |
| `Main character/eb6c3c7a` | Home screen, titled "The Last Mercy" | example only since 0.8.2: `ui/menu/*` is drawn by `Tools/pixel_kit/build_title.py` | done |

## Missions after the King (0.15.0)
`characters/player_wanderer`, `characters/enemies/eternal_sentinel_simple`, `weapons/star_eater.png` (from the owner's picture of 26 Dec), `weapons/bow_wood_hand.png`, `effects/fx_black_hole.png`, `effects/fx_arrow_wood.png`, `environment/missions/*`, `audio/music_sentinel.ogg`, `audio/hole.wav`, `chain.wav`, `beam.wav`: done.

## Villagers
15 new people of the village and the innkeeper (0.14.0): `characters/npcs/npc_bram, wenna, pip, corvin, nonna, emil, fennick, quill, vane, osmund, twins, maribel, hesta, dov, nyx, innkeeper`, made by `build_townsfolk.py`, done: idle and talk, walking for Emil and Pip.

| Concept file | Content | Game id | Status |
|---|---|---|---|
| `npc/60daf9fa` | Elder woman, wounded man, young woman, old man | `npc_*` | done: idle and talk. Walking: to do |

## Weapons
All in `Game/assets/weapons`.
| Concept file | Content | Status |
|---|---|---|
| `Weapons/934cdf95` | Basic sword, war hammer | done |
| `Weapons/bda82174` | Greatsword | done |
| `Weapons/bda82174` | Halberd | done, dropped by Morr |
| `Weapons/bda82174` | Spear | used by the Ogre Spearman |
| `Weapons/bda82174` | Two daggers | art only |
| `Weapons/Ogre/2f0421b6` | Battle axe, two hand axes, mace, stone maul | done, ogre chapter |
| `Weapons/6f218e98` | Scythe | done |
| `Weapons/Volcano/5b137910` | Fire gauntlet | done, volcano chapter, test room only for now |
| `Weapons/Volcano/1a3fc382` | Chain sickle, quarterstaff, shield, steel gauntlets | chain sickle and steel gauntlets in the game (0.23.0), the others art only |
| `Weapons/Volcano/1a3fc382` | Knight sword | art only for the player, used by Paladin Recruit |
| `Weapons/42c6b9bc` | Fire, water, wind and shadow swords | art only |
| `Weapons/42c6b9bc` | Green stone sword of the element set | done as Mossblade, ogre chapter |
| `Weapons/Ogre/99265c6c` | Green stone greatsword | done, dropped by the first boss |
| `Weapons/Volcano/99265c6c` | Molten greatsword | art only for the player, used by Magma Knight |
| `Weapons/6bbfdfbb` | Wooden bow | art only |
| `Weapons/6bbfdfbb` | Golden bow | art only for the player, used by Paladin Archer |
| `Weapons/7d2d8574` | Sun staff | art only (already part of the Immortal King sprite) |
| `Weapons/c81776d2` | Death sword, holy spear, death scythe | art only |

## Maps and environments
| Concept file | Content | Status |
|---|---|---|
| `Map.png` | First world map | replaced by `world_map_detailed.png` |
| `world_map_detailed.png` | New, detailed world map (sent by the owner in the third session) | example for the place and mood of the islands only; `maps/world.png` is drawn by code |
| `level_1_village.png` | Reference for level 1 (sent by the owner in the fourth session) | layout only. All pictures in `environment/village` are drawn by `Tools/pixel_kit` |
| `level_2_ruins.png` | Reference for the Old Ruins (sent by the owner in the fifth session) | layout only. All pictures in `environment/ruins` are drawn by `Tools/pixel_kit` |
| `level_4_camp.png` | Reference for level 2, room 2, the ogre camp (sent by the owner in the seventh session) | layout only. All pictures in `environment/camp` are drawn by `Tools/pixel_kit` |
| `level_5_goldcave.png` | Reference for level 2, room 1, wooden fortress and gold cave | layout only. All pictures in `environment/cave` are drawn by `Tools/pixel_kit` |
| `level_6_secret.png` | Reference for level 2, the secret room | layout only. All pictures in `environment/lily` and the knight are drawn by `Tools/pixel_kit` |
| `level_7_sword.png` | Reference for level 3, place 1, the field of the great sword (sent by the owner in the seventh session) | layout only. All pictures in `environment/field` are drawn by `Tools/pixel_kit` |
| `level_8_fortress.png` | Reference for level 3, place 2, the horned fortress | layout only. All pictures in `environment/fort` are drawn by `Tools/pixel_kit`. Morr is made from the Ogre Brute with green skin, fur and a crown |
| `level_9_palace_inside.png` | Reference for level 4, place 2, the inside of the palace (sent by the owner in the seventh session) | layout only. All pictures in `environment/palace` and `environment/front` are drawn by `Tools/pixel_kit`. For the outside he sent `level_8_fortress.png` again |
| `level_3_keep.png` | Reference for the Warden's Keep (sent by the owner in the sixth session) | layout only. All pictures in `environment/keep` are drawn by `Tools/pixel_kit`. The boss is made from the Palace Ogre with fur, beard and horns drawn over it (`build_warden.py`) |
| `Ogre/ca144f9c` | Ironfang Dominion chapter map | example only, island 1 on `maps/world.png` is drawn by code |
| `Volacno/647489cf` | Ashen Furnace chapter map | example for the island; level 1 in the game (0.23.0) |
| `Undead/08f79c62` | Hollow Crossing chapter map | example for the island; levels to do |
| `Eternal/a6836c53` | Gilded Expanse chapter map | chapter to do |
| `Reborn of death/2de4f78b` | Purple gothic chapter map, probably Veil of Shadows | chapter to do |

## Still needed, no concept yet
- Veil of Shadows enemies and boss
- Level tilesets for every region (the maps show the mood, not tiles)
- City of the Dying
- Back views for the 20 single-view enemies

## Made without concept art
Everything in `environment/village` (about 160 pictures: tiles, houses, plants, rocks, camp, rooms, furniture); everything in `maps` (islands, clouds, stones, boat, city); all pictures of the opening scene (`assets/intro`); rock spikes and rocks. Test room floor, walls, dummy, brazier, font and pedestals; projectiles and flames; sounds and music. The pillars and lilies of the test room are cut from the home-screen concept.

## Last boss (0.12.2)
All painted by code after the owner's pictures (arena, figure, sword, soul, ash cloak): `characters/enemies/dray`, `dray_sky`, `characters/player_ash`, `environment/void`, `films/d*`, `effects/fx_lostsoul, fx_nightwave, fx_graveflame, fx_hole, fx_star, fx_crownsword, soul_icon`; sounds `audio/wind, souls, dray_*`, music `audio/music_ender*`. `weapons/death_sword` (from the weapon sheet) is now playable as the Raven Sword.

Ending (0.12.2): `characters/player_death` and `films/r*` after the owner's character sheet, `audio/music_ender_dawn`, weapon sprite `death_scythe` (owner's concept art).

## Two hands and longer missions (0.16.0)
For every outfit `free.png`, `free_frames.tres`, `arm.png`, once `characters/player/shoulders.json`; `characters/enemies/halo_sentinel_simple`, `paladin_recruit_simple`, `radiant_knight_simple`; `environment/missions/marla_arrow.png`, `crown.png`, `cold_flame.png`, `chain_stone.png`, `wheels.png`: done.

## The vision (0.17.0)
`characters/player_cosmic/*` (`Tools/pixel_kit/build_cosmic.py`), `weapons/star_asleep.png` (`build_mission_art.py`): done. Used again from the last boss: `environment/void/asleep`, `base`, `sky`, `rock*`, `clouds*`, `fall`, `films/d4_*`, `audio/wind.ogg`.

Secret quest (0.25.0): `characters/enemies/sylval`, `characters/player_ashhelm`, `characters/player_wanderer_nokey`, `characters/npcs/npc_oldwanderer(_sit)`, `weapons/molten_greatsword.png` and `weapons/sword_of_death.png` (both from the owner's pictures of 28 December), `effects/fx_lava_stream.png`, `effects/lava_icon.png`, `environment/ashcave/*`, `environment/ash/helmtree.png`, `ash_helm.png`, `audio/music_sylval.ogg`.
Volcano level 2 (0.26.0): `characters/enemies/magma_lord` (after the owner's Magma Knight), `environment/ashruin`, `ashhall`, `ashrun`, `ashslope`, `effects/fx_ringflame`, `fx_fire_feather`, `fx_roof_rock`, `films/e1_*` to `e3_*`, `weapons/fire_gauntlet`, `fire_fist` (recoloured Steel Gauntlets), `audio/music_magma`, `music_escape`, `music_azrael`.
Volcano level 4 (0.28.0): `characters/enemies/volcano_king` (after `ConceptArt/Volcano_king.png`), `environment/ashstairs` (after `Volcano_level8_stairs.png`), `environment/kingcastle` (after `Volcano_level9_castle_inside.png`), `environment/coldcave`, `weapons/water_axe.png` (after `Water_sword.png`), `effects/fx_lava_fist.png`, `fx_water_stream.png`, `water_icon.png`, `films/k_*`, `films/s1_*` to `s6_*` (the boat, 0.28.1), `audio/music_volcano.ogg`, `music_castle.ogg`.

Volcano level 3 (0.27.0): `characters/enemies/azrael_fallen` (owner's drawing `Undead/23ff486c`), `characters/player_blackcloak` (after `ConceptArt/Cloak_of_death.png`), `characters/npcs/npc_berta`, `npc_anselm`, `npc_tam`, `npc_lina`, `npc_imps` (recoloured villagers), `environment/ashpeace`, `environment/ashstill`.

Undead island level 1 (0.29.0): `characters/enemies/vorath` (after `ConceptArt/Undead_star_boss.png`), `characters/enemies/one_before`, `hollow_wisp`, `hollow_ghoul`, `hollow_guard`, `hollow_caller`, `hollow_sentinel`, `characters/npcs/npc_you_*`, `environment/hollow`, `hollowroad`, `hollow_home` (after `Undead_level1_shore_and_road.png`), `environment/hollowstar`, `films/fs_*`, `audio/music_hollow`, `music_mirror`, `music_star`.

Easter egg mission (0.30.0): `characters/enemies/unclaimed` (pieces of `ConceptArt/Undead/23ff486c...png` and `35ab841a...png`; boat, lantern, bandages and faces are drawn), `characters/npcs/npc_orla`, `npc_knots`, `environment/landing`, `effects/fx_pool_arm`, `fx_small_hand`, `fx_shadow_folk`, `fx_dead_boats`, `fx_sleepers`, `shadow_icon`, `weapons/staff_shadows` (after the quarterstaff), `audio/music_orla`, `music_unclaimed`.
Long quests (0.31.0): `characters/enemies/reader` (from `ConceptArt/Ogre/6bf34e25...png`), `characters/enemies/last_shadow` (since 0.32.0 from `ConceptArt/Main character/73203f24...png` figure 6, `Undead/23ff486c...png`, `Volacno/8e301a86...png` and `Weapons/6f218e98...png`), the shadow of the visitor `environment/quests/visitor.png` (from `ConceptArt/final/a76bb326...png`), `environment/stay`, `environment/quests`, `weapons/post_stamp`, `weapons/last_lantern`, `effects/fx_wax_seal`, `fx_letters`, `fx_lilies`, `seal_icon`, `lily_icon`, people `npc_gardener`, `npc_old_death`, `npc_night_a` to `d`, `npc_tomas`, music `music_garden`, `music_reader`, `music_shadow`. All made by the tools in `Tools`.

Clothes of the Old Death (0.32.1): `characters/player_olddeath`, `environment/quests/old_clothes.png`, `old_boots.png`, from `build_olddeath_clothes.py`.
