# Progress

Last updated: 2026-12-29. Version 0.32.1 (Ironfang, the volcano, level 1 of the undead island, the easter egg mission "The Forgotten Landing" and the two long quests in the main game; the beta stays 0.22.0; the separate boss program stays 0.12.3). Next: the owner plays the easter egg mission; then level 2 of the undead island.
Working method agreed with the owner: **finish one chapter at a time, Ironfang (ogres) first. New places: draw a design, show it, build it only after a yes (levels 3 and 4 were built directly, with his permission). Check waterfalls and stairs twice: `Plan.verify()` does it for every place. Concept art is an example, never cut pieces out of it. No black outlines.**

## Where we stop, and the tone from now on (owner, 2026-12-29)
The two long quests are finished and closed. From level 2 of the undead island on the game becomes **darker and more about death**: no more funny lines. Next step: a design for level 2 of the undead island, shown to the owner before anything is built.

## 0.32.1 (2026-12-29): the clothes of the old Death
Owner: "the purple armor the old death had in the 4th room looks nice. after finishing the battle and talking with azrael you can go back in and in the 4th room you can find his old clothes". They lie folded on the stool where he sat, his boots beside it (`HouseQuest._old_clothes`). New outfit `olddeath` ("Clothes of the Old Death", only looks), the same colours as `npc_old_death` in every movement (`build_olddeath_clothes.py`). Azrael gives the hint. `tests/quests` PART=9.

## 0.32.0 (2026-12-29): The Last Shadow in the style of the others, Azrael in the morning
Owner: "okay nice actually amazing quest. best in the game. ... the last shadow detail is very different then the other enemies. make them in the same style" and "i want azrael to show himself here, he is surprised on what a figure you are becoming, you could become the one. make it feel heartwarming".
- **The Last Shadow** is new, from pieces of the owner's own pixel drawings (`oldshadow2.py`): the hood, mantle, belt and keys of Death's robe (the one you wear at the end of the game, so he really wears the robe of Death), the gown and sleeve of the undead drawing, the torn cape of the Magma Knight, the scythe of the weapon drawing. All movements, times and hits stayed the same. The first, smooth version stays in `oldshadow.py`.
- **Azrael** (`azrael_morning.gd`, words in `data/house.json` "azrael"): when the Shadow is gone and the sun is up he comes down to the bench with the two cups. He stays there when you take the lantern; the next time only a feather lies on the bench and both cups are empty. My words. His place after the fight is my reading of "here".
- **Continue** brings you back to the place of a long quest when you stopped in the middle of it (`Game.quest_place`).
- The owner's save was put in the hallway after the third room; the save from before is `save_after_0.31.2.json` beside it.
- `tests/quests` PART=7.

## 0.31.2 (2026-12-29): the black ink is clear
Owner: "i don't understand the black ink part". The King said "the water at the cave", which could also be the cold cave, and only one spot at the lake worked. Now the King and the Esc list name the place and what to do, a line comes up when you walk into The Still Water, a bottle floats at the shore and the whole shore works. The other hints of the letters start with what you do. `tests/quests` PART=6.

## 0.31.1 (2026-12-29): quest list beside the Esc menu
Owner's picture: the quest list lay over the menu, because a long goal made the menu wider. Now both stand in one row (`pause_menu.gd`), the list has its own box and a long goal goes to the next line. `tests/menu_list` checks that they never touch.

## 0.31.0 (2026-12-29): two really long quests
Owner: "i want more quest ... none of them are really long". Out of three ideas he chose the letters and the house, with one change of his own: the last letter gives the address of the house, a lovely secret place with a house that is almost destroyed, flowers outside and vines on it. Design approved ("actually amazing done"), then: "make it visible that there are more rooms".
**1. The Last Letters** (`letters_quest.gd`, `data/letters.json`). Starts at Emil in the village when King Gorath is beaten. Four letters in any order, while you go on with the islands:
- the two brothers in the sword field: their mother is the Bread Woman on the King's Bridge; beat five ogres, she comes to them and stays;
- Lord Aurelio: a hatch at the factory leads to **the Cold Floor** (`cold_floor`), the First Oven stands there; then you choose: burn the paper, or give the factory to Ferro;
- the King of the Volcano, from Mother Cinder: he wants to write back, ink from the Still Water, keep the burnt ones away for 46 seconds, bring his answer to her;
- the Long Road: six quiet wanderers, one of them hums. The others attack when you read to them. Protect him three times: he is Tomas again, and sits at the shore from then on.
- The fifth letter: a hatch in the Horned Fortress leads to **the Room of Lost Letters** (`lost_letters`). Boss **The Reader** (1080 health): stamp with wax that stays, sack all around, rows of letters with a gap, lines he reads out loud. You choose whether he may keep the letters. **Stamp** (legendary, 33 damage, special: a wax seal that holds everybody on it 4 seconds, 60 mana).
**2. The House of the Old Death** (`house_quest.gd`, `data/house.json`). Starts when you have read the last letter. At the big waterfall in the corner of the Field of the Great Sword you can hold up the key.
- **The Garden That Stayed** (`garden`): not on the map. His broken house has two floors; you look into the rooms.
- **His House** (`old_house`): inside it is whole. A hallway with four doors, a sign beside each: The Morning (find three things), The First Night (bring four people to the door), The Long Years (keep ten candles burning, 52 seconds), The Last Evening (somebody comes; you only see a shadow).
- The garden at night: boss **The Last Shadow** (1300 health), from the owner's picture of the Cloak of Death: harvest, beds that turn black, souls that follow you, one step, and in the second half the night without a moon. Then it is morning. **Last Lantern** (legendary, 29 damage, special: light in which normal enemies sleep and you heal, 60 mana).
- Afterwards you can rest on the bench (everything full), the Old Wanderer sits there, and Orla if she is home.
- The Esc menu shows on the left who is still waiting for what.
- **My additions to the story, shown to the owner:** the old Death was a gardener and has your face; he knew the one who killed him and had made tea for him. Nobody says a name (it is Dray).
- My choices: names, words, numbers, music (`music_garden`; `music_shadow` is the same melody at night; `music_reader`), what the people say afterwards.
- `tests/quests`: PART=1 the letters, 2 the house, 3 attacks in pictures, 4 can everything be dodged, 5 the weapons. `tests/scout` takes pictures of places, `tests/probe` tells where you can stand.
- Beta not built again; its presets leave the new places and bosses out.

## 0.30.1 (2026-12-29): running looks smooth
Owner: "the run runs a little low on fps, can you make the game run more smooth?" Measured: the scripts need about 2 ms for a picture in the big places, so it was hardly the computer. What was wrong: (1) while you run the player jumped one pixel back and forth against the screen, because he and the camera were rounded apart from each other (`SteadyCamera` puts the picture right before it is drawn); (2) everything moved 60 times a second, also on a faster screen (physics interpolation, only for the player, enemies, arrows and thrown things: `Settings.glide`); (3) small hitches: sounds were read from the disk again, and Vorath and The Unclaimed changed 800 pictures in the middle of the fight. Drawing rings is 6 times faster.
`tests/shake` shows it: his place on the screen in every picture of a run, also with `--fixed-fps 144`. `tests/cost` measures which scripts cost time.

## 0.30.0 (2026-12-29): easter egg mission "The Forgotten Landing"
Owner's idea, design approved ("looks better, you can start implementing, make his attacks smooth, the shadow staff only after defeating him"). Only after Vorath, and nothing on the map tells about it.
1. **The river**: the Knot-Keeper on the big bridge of The Burnt Village. The Old Wanderer, the Fisher and the Counter hint at him.
2. **The chief** of the first village: new goal "Find the boat at Last Hearth".
3. **The boat** at Last Hearth asks where to go: The Gold Cave, ? ? ?, Stay here.
4. **The Forgotten Landing** (`landing`): a heap of broken boats that stands up. **The Unclaimed** ("Nobody Came For Them" / "They Are Awake"), 1050 health. First half: sweep, both fists with a ring that has a gap, arms out of the black, a thrown boat, down and up, the lantern that makes people stand up. Half way the faces open their eyes (in the place itself, no painted film). Second half: the same faster, three fists, two boats, a cry with circles of arms, he drags himself over you. After four (five) attacks his lantern falls: hits count 1.45 times. He is not beaten like the others: he falls apart into sleeping people.
5. **Staff of Shadows** (legendary, 27 damage): stands in the black only after the fight. Special **Open Ground**: 60 mana, 4.5 seconds, black around you, the shadows hold every enemy in it (not bosses) and hit for 30. Nobody can knock it out of your hands while you do it.
6. **The woman on the hill**: you bring her to the chief. Her name (Orla) is only shown when he says it. She is his wife. From then on she stands at the well, and everybody who was part of it has new words.
- **Look of the boss**: two tries were turned down (drawn by hand: too smooth, then black outlines). What worked: pieces cut out of the owner's own undead drawings, put together in the shape of the first design (`unclaimed_cut.py`). **Same lesson as with the Magma Knight and Vorath: start from his drawings.**
- **Can it be dodged?** `tests/landing` PART=3: every attack in both halves has at least three ways out from every place. PART=1 plays the whole story.
- My choices: the names, all the words, the numbers, the music (`music_orla` is a lullaby, `music_unclaimed` the same song sung by all of them), no painted film for this boss.
- Beta not built again; its presets leave the new files out.

## 0.29.3 (2026-12-29): Vorath a little harder
The owner beat him at the first try: "can be made a little harder". Health 1240 to 1500, every hit about a fifth heavier, shorter pauses between attacks, he rests after five (second half six) attacks and shorter, walks faster, at half you are filled up to 2 healing and 1 mana potion (was 3 and 2). How long an attack shows itself did not change, so everything can still be dodged.

## 0.29.2 (2026-12-29): the cutscenes of Vorath in the style of Gorath
Owner: "the cutscene needs to be in the same style that Gorath was made". Painted again from nothing with the tools of the Gorath films: `Tools/pixel_kit/vorath_paint.py` (he from the front, after the owner's drawing) and `build_star_film.py` (ten scenes in layers, `films/fs*`), times and words in `star_shots.py`. `first_star`: you walk to the star, his hand closes around it, a mask opens its eyes, he rises before a black sun, the sword breaks the floor, he roars with his name. `star_breaks`: he kneels, the mask cracks, bursts, he roars with his second name. For a new boss film: this style, not animated drawings. The drawn-out version of 0.29.1 is not used any more. `build_star_film.py gif` makes a gif.

## 0.29.1 (2026-12-28): the cutscenes of Vorath really move
Owner: "the still image in the cutscene ain't it". Both films (`first_star`, `star_breaks`) are drawn picture by picture now (`build_star_film.py`, 445 pictures): his cloak, hair, arm, fingers, head and jaw are pieces that bend and turn, the hole in his sword turns, his eyes light up when he sees you, he roars. One sheet per shot, `films/fs1` to `fs4`. `build_star_film.py gif` makes a gif with the words.

## 0.29.0 (2026-12-28): the undead island (Hollow Crossing), level 1
Designs approved by the owner ("good enough"), pictures in `Docs/designs/undead_level1/` ("4 The boss - new look" is the one that was built; "4 The boss - Vorath" and the film "5" show his first look). His conditions: many different attacks, a cutscene before the boss, an animation in which the sword and the armor become the real ones, arms and legs checked, a clear path from place 1 to place 2, the insides of the houses, no attack that you cannot run away from.
1. **The Shore** (`hollow_1`): five older ones of you to talk to, mission: beat the undead at five places and light the lanterns. A big gate shows the way to place 2.
2. **The Long Road** (`hollow_2`): five fights on one road, a chest (The Unlit Blade), at the end **The One Before You**: you in the black cloak, with your own weapon and your own moves. He says you are not worth the time of Azrael, and takes it back afterwards. Then "Level 1 complete".
3. 20 rooms inside the houses of both places.
4. **The secret** (`hollow_star`): halfway up the long road there is a slab with the shape of a sword cut into it. The Sleeping Star fits. Behind it the room with the first star. Touch it: film `first_star`, then you stand in the cosmos in front of **Vorath** (The First Star / The Swallowed Sky).
5. **Vorath**, 1240 health (1500 since 0.29.3). First half: three cuts whose lines burst, light thrown from the sword, a thrust, rings with a gap, a black hole, three doors, constellations, stars that hunt you, everything slides to one side. Half way: film `star_breaks`. Second half: all of that faster, and four quick cuts, five others of him, planets, falling out of the sky three times, the black sun (stand behind a stone), and at 10% his last star (19 seconds, nobody can hit him, then he has nothing left). He rests after four or five attacks: hits count 1.45 times then.
6. **Reward**: the Sleeping Star becomes the real **Star Eater** (46 damage, stronger hole) and you get the **Cosmic Cloak** (`StarGift`).
- **Can it be dodged?** `tests/hollow` PART=7: every attack from four places, ten ways to run and one player who looks where he goes. All of them have a way out from every place. The rings and the four quick cuts did not in the first version; they are slower now. In the last star the test player is hit 1 to 4 times.
- **Dray**: Vorath says somebody stood there before you who was afraid and asked for a little of his power. No name. That is where Dray got it (owner: only small foreshadowing).
- My choices: his name and all the words, the numbers, the chest, the names of the enemies, the music (`music_hollow`, `music_mirror`, `music_star`).
- Beta not built again; its presets leave the new files out.

## 0.28.2 (2026-12-28): the secret on the map is the Wanderer's Cave again
Owner: "make the secret back to the wanderer cave again, but put it more to level 1". The pink stone on the map of the volcano is the Wanderer's Cave again, right next to The Burnt Village (level 1), and its card says "a secret of The Burnt Village" (`near` in `data/world.json`). The empty hidden place `ashen_hidden` is gone. Secrets keep their pink stone when you have been there; a dark one is not found yet.

## 0.28.1 (2026-12-28): the boat with Azrael, nicknames, the arms of the King
- **End of the volcano** (owner): behind the door next to the throne a film (`crossing`, 78 seconds, `build_boat_film.py`, words in `king_shots.py`). Azrael waits in a black boat, you cross the sea together, he tells more of the story, and on his island (Hollow Crossing) he says "I hope to see you again" and flies away. Then the "Level 4 complete" screen. New for the story: the ones before you came in the same boat; he beat them, they cannot die, so they walk on his island; Death was broken by one man who was afraid (no name, Dray stays a secret). On the beach stand many people with your face.
- **Nicknames** (owner: every boss a cool one): Vargun Warden of the Ironfang; The Sleeping Knight, The Last Vigil; Morr, The Hollow Crown; Gorath, The Unyielding / King Without End; Eternal Sentinel, Guardian of the Golden Stone; Sylval, The Burning Wind; The Magma Knight, Shield of the Volcano / Wings of Ash; The King of the Volcano, Breaker of Swords / The Living Eruption. Azrael and Dray keep theirs. The website still has the old ones for Morr.
- **The King is serious now** (owner: too many jokes). All his words are new, and so are the things you read in his castle.
- **His arms** (owner): the stones on his back are a real arm now, with an elbow and a fist of rock that hits; the other arm keeps its thickness; his arms swing when he walks and runs. No arm or leg turns the wrong way in any of the 1743 pictures (`build_volcano_king.py check`). The moments of his attacks are the same.
- `found_things` "at_the_door" = start in front of the boss, also when you have not met him yet (used for the save of the owner).

## 0.28.0 (2026-12-28): the volcano, level 4, the last one of the island
Design approved by the owner (`Docs/designs/volcano_level4`, "begin"). His conditions: arms and legs of the boss never in unnatural positions; start again in front of the boss door; **he cannot jump, so no attack that cannot be dodged by running**.
1. **The Long Stairs** (`ashen_8`): opening film (the camera goes up along the stairs to the castle), then four huge flights and five landings, 37 enemies, fight or run. The gate goes up by itself when you come close. A chest behind the bridge on the right (Ember Spear).
2. **The Castle of the King** (`ashen_boss`): the biggest place so far, no mission. Hall, balcony, long hallway, beds, forge, stores, armoury (chest with the Forge Hammer), map room, training room, the arena. 42 enemies.
3. **The secret**: at the left end of the long hallway a rock with frost on it. Five blows and it breaks. Behind it the **Cold Cave** (`cold_cave`) with **The Axe of the Cold Sea** (`water_axe`): two hands, special = a stream of water (texture of the ogre island) that pushes small enemies away. Against the King it does 1.7 times the damage, only in his second half, and nothing special is seen on him.
4. **The King of the Volcano**: 760 health, fast fists. First half: seven fists, one step to your back, open hands (hit him then and he throws you), the charge (into the wall = dizzy). Second half (film: kneels, hand up, the volcano, lava over him, explosion): arms of lava out of the floor, two burning punches and an uppercut, burning rain, the sun with three safe roads. He rests after every four or five attacks. No eyes. Afterwards the door beside the throne is open: Level 4 complete, "The next island comes later".
- **Can it be dodged?** `tests/king` (PART=5) lets a player who only runs start at six places and run in ten ways, 0.35 seconds after every attack begins. Every attack has at least four ways out from every place. The first version of the fists and of the burning punches had places without a way out; he now pulls his arm back slower and turns less.
- **Magma Knight**: the ring of his landing was faster than you can run (230 against 205). Now 165, and a bit shorter.
- My choices: all the words of the King, the two chests, the gate that opens by itself, the door with the evening behind it, the music (`music_volcano`: the drums hit like his fists, six quick ones and a hard one; `music_castle`).
- Beta not built again; its presets leave the new files out.

## 0.27.2 (2026-12-28)
- Map of the volcano: the stone next to the lava on the right is a hidden place again (`ashen_hidden`), kept for a later mission of the owner ("a cool one"). The Wanderer's Cave has its own stone next to the Burnt Village.
- The Cloak of Death has a lighter edge, so he can be seen in dark places.

## 0.27.1 (2026-12-28): the Cloak of Death, drawn again
The owner liked level 3 but not the cloak. He chose number A ("A is good") from three new drawings (`Docs/designs/cloak_of_death/Cloak_of_Death_choices.png`): a pointed hood with nobody in it, cloth in folds over the shoulders, a robe to the ground, and one long torn cape that always moves in the wind. All movements are new. The inventory shows this cloak as one big picture with the whole cape.

## 0.27.0 (2026-12-28): the volcano, level 3, "Peace"
Idea and three pictures of the owner (`ConceptArt/Volcano_level6_peace_path.png`, `Volcano_level7_peace_cave.png`, `Cloak_of_death.png`), built directly with his permission. A whole level without a fight, needed for the story.
1. **Peace** (`ashen_6`): the eruption shut five people in behind stones (Berta, Anselm, Tam, Lina, Pim and Pam). You hear them, you can talk to the stones, and you break the stones with any weapon. When all five are free they push the big rock out of the arch.
2. **The Still Water** (`ashen_7`): a straight road between still lakes, on the left a cave with one beam of light. **Azrael** stands there. He tells you who you are (see GAME_DESIGN), says that he is ready for the day you come to him, and flies away. **The Cloak of Death** falls down after him (outfit `blackcloak`, full black, faceless hood). Picking it up opens the last gate. Then: Level 3 complete.
- **Azrael in the pixels of the ogres** (owner: "in the style of Gorath and the King, and I mean it"): `azrael_ogre.py`, from the owner's drawing and the approved mix.
- **The old wanderer** hears it from you when you go back to the first village (`truth` and `lore_after` in `data/wanderer.json`, `progress.azrael`).
- The place Below the Crater is gone, its spot is Peace now. The King of the volcano is level 4 (`ashen_8`, `ashen_boss`).
- My choices: the five people, all the words, the big rock in the arch, the closed door that waits for you to meet him, the five humming stones.
- Tests: `tests/peace` 28 of 28, `back` 41, `wanderer` 40. The beta was not built again; its presets leave the new files out.

## 0.26.1 (2026-12-28): the Magma Knight in the pixels of the ogres, a new fight, the end screen
- Owner after playing: far too much detail, he has to look like the ogres; the attacks are not smooth and the moveset is bad; the end of the level needs the same screen as the other levels.
- **Look** (approved, after three tries that he turned down): made from the owner's own drawing in the same way as Gorath, 1 pixel = 2 game pixels, no crown (he is not the King), burning horns, red cape without holes, the lava greatsword from the weapon drawings. Wings: those of the owner's winged guardian, turned into fire. **Lesson: for a character start from the owner's drawing, do not draw a new one.**
- **Movement**: 704 pictures, 30 a second in the swings, the blade leaves a trail of fire, the cape follows a little later than the body.
- **Moves**: three cuts in a row, a stab along a line on the floor, a leap that ends in the floor, the stone rings; with wings also a spin that follows you, burning feathers from the wings, and the flight. After 3 attacks (4 with wings) and after every spin he is out of breath.
- **Level 2 complete** screen after the escape (owner), then on to `ashen_6`.

## 0.26.0 (2026-12-28): the volcano, level 2
Three places in the main game, one after the other. No mission.
1. **The Ruins of the Sun** (`ashen_3`): the gate of the volcano is locked, the key lies top left behind a Magma Golem. Chest: **Knight's Sword and Shield** (stand still and look at the enemy: the shield stops the blow).
2. **Inside the Volcano** (`ashen_4`): **the Magma Knight, Right Hand of the King**. Lore of the owner: he stands there to keep pests like the player away from the King of the volcano. First half: a blow with three cracks, a wide sweep, the stone rings of the floor catch fire. Half beaten: a film in the arena itself, his cape burns and becomes **wings**. Second half: five cracks, double sweep, he flies (only his shadow follows you, burning feathers fall) and comes down on you, the outer ring keeps burning. After three attacks he leans on his sword and takes more damage. The next try skips the long film.
   Afterwards the film "eruption": the mountain breaks open, **the first look at Azrael**, and then the door is open.
3. **The Way Out** (`ashen_5`): the lava follows you through the whole cave, stones fall from the roof. No streams, no armor needed (owner). Two chests: **Quarterstaff** (hits everybody around you) and **Fire Gauntlet** (very fast, throws fire). Out of the cave comes the first place of level 3, **Below the Crater** (`ashen_6`); its road is still blocked by hot rocks.
- **The island is damaged afterwards**: rocks in the village, the factory and the ruins, never on a road, and the House of Paper Stars is a ruin (one star with 999 is left). Visible when you go back.
- Music: `music_magma`, `music_escape`, `music_azrael`.
- My choices: all the words, the numbers of the fight, the three weapons, the speed of the lava, the star.
- The last place of the island is now called The King of the Volcano (was Magma Knight).
- Tests: `tests/volcano2` (everything can be reached, key and gate, both halves of the fight with both films, the escape at a little less than sprinting speed, the damage), `ashen` 153 of 153, `back` 41 of 41. **Not checked: how hard the fight and the escape are when you really play, and the music by ear.** The beta was not built again; its presets leave the new files out.

## Volcano, level 2: the designs (approved 2026-12-28)
- Pictures in `Docs/designs/volcano_level2`: three maps with routes, the Magma Knight, the fight as a GIF, the film, and the spot where level 3 begins.
- Drawn by `design_ash3.py` (ruins), `design_ash4.py` (arena), `design_ash5.py` (escape), `design_ash6.py` (outside), `magma_boss.py`, `magma_fight.py`, `magma_gif.py`, `magma_film.py` (the change to the second half), `design_eruption.py`, `damage_kit.py` and `design_after.py` (rocks, the destroyed house), `design_level2_pages.py`, in that order. After `ConceptArt/Volcano_level3.png`, `_level4.png` and `Volcano_level5_place.png`.
- Azrael's new look: `Docs/designs/azrael/4 My mix.png` (approved).

## 0.25.1 (2026-12-28): better lava stream
- Owner: the stream of the Molten Greatsword has no dark outline any more and more detail: fine pixels, a net of bright veins that runs along, cooling skin, bubbles and drops, and an edge that glows on the ground. It fades instead of turning dark. Sylval's stream is the same one.

## 0.25.0 (2026-12-28): the secret quest of the old wanderer
Idea of the owner, design shown and approved (`Docs/designs/secret`). Nothing on the screen tells about it.
1. Mother Cinder has her three fires back and you wear **The Wanderer's Garb**: the key on your belt glows. She tells about the wanderer who looked like you, a hundred years ago.
2. On the first bridge under the lavafall the key flies out of its holder, into the lava. The garb has no key any more (`player_wanderer_nokey`).
3. **The Ashbound Helm** hangs in a dead tree on the same map (`World/HelmTree`, south-east, below the road). It belongs to the Ashbound Armor by itself (owner), nothing extra to choose (`player_ashhelm`). Armor and helmet together: **you can walk through lava, everywhere on the volcano**, a bit slower, up to your knees.
4. Jump off that bridge: **The Wanderer's Cave** (`ashen_secret`, the hidden place of the island): lava lake, his camp, the days he scratched in the wall, the gate with your key in it, and him beside it, hurt. Small wounds close, the ones that should have ended you do not.
5. Behind the gate **Sylval, Who Cannot Stand Still**: a small, very fast knight (owner). Dash with a glowing line, three cuts, a stream of lava that the pillars stop; after two or three attacks he rests and takes half as much damage again. Half beaten: two dashes, two streams. The Magma Knight stays the boss of the island.
6. He gives you the **Molten Greatsword** (special: a stream of lava). The bowl behind him holds the last golden water: it heals the wanderer.
7. The wanderer goes home, in front of his house in the first village. He gives you the **Sword of Death** (special: one ghost; the scythe at the end still calls eight) and talks about himself: he was perhaps the first try, but nobody says so. Five people in the village and Mother Cinder talk about him once.
8. In the Lily Grave stands an empty chest from the start: that is where he found the sword.
- Own music for Sylval (`music_sylval`), no samples.
- My choices: all the words, his name behind the comma, the numbers of the fight, lava walking on the whole island.
- Tests: `tests/wanderer` 40 of 40 (the quest from the first word to the sword, with pictures), `ashen` 153 of 153, `back` 41, `mission` 38, `charge` 41. **Not checked: how hard Sylval is when you really play, and the music by ear.** The beta was not built again; its presets leave the new files out.

## 0.24.2 (2026-12-28): no invisible walls on the volcano
- The owner found a healing potion in the burnt village (`PotionEast`) that could not be reached. Moved, and all ground on both maps that looks open is open now (`plain_ground()` in `ash_level.py`): it grows from the roads to every place of the same height without rock, tree, thing, lava or cliff. Not behind gates and shrines.
- `tests/ashen` now uses the real distance at which you can take something.

## 0.24.1 (2026-12-28): the two armors
- **Armor of the High Orcs** (approved): always from the left one of the two high orcs at the stairs to the throne (`World/Stairs1` in the palace). **Ashbound Armor**: always from the Ashbound Warrior left of the factory (`World/Ash1` in `ashen_2`). The owner found the first drawing of it too big: shoulders, cape, collar and waist are narrower now.
- Both only change how you look, all movements (`build_drop_armor.py`, arms in `build_arms.py`). In an old save the light waits on the body.
- Tests: `tests/ashen` 153 of 153.

## 0.24.0 (2026-12-28): rooms and things that enemies leave behind
- **All six houses of the burnt village have an inside** (`ash_homes.py`): Five Plates, the Bolt, Mother Cinder, the Lost Stove, Paper Stars, the Boots. Every hearth is cold; they all burn once the three little fires are home.
- **Weapons can drop** (owner: about 5%): Ember Spear from the Ember Spearman, Forge Hammer from the Factory Worker. A small blue light on the body shows it (`drop_light.gd`, `drops.gd`, `drop` in `data/enemies.json`). It stays there until you take it, also after leaving (`progress.drops`). What you carry already does not drop again.
- Armor drops: `leaves_outfit` on one certain enemy (see 0.24.1).
- Tests: `tests/ashen` 149 of 149.

## 0.23.1 (2026-12-28): after his first look
- **Inventory scrolls**: from weapon 13 on there was no cell for it. Keys, mouse wheel and a bar beside the cells (`top`, `_scroll()` in `inventory.gd`).
- **Bridges of the factory**: iron (`bridge_iron()` in `factory_kit.py`) instead of wood and stone, and the lava runs straight under them. Before, it came in at an angle.
- **Magma balls** a fifth smaller.

## 0.23.0 (2026-12-28): the volcano, level 1
- **Two places after Gorath's Palace**: The Burnt Village (`ashen_1`) and The Factory (`ashen_2`). Only in the main game. The island opens on the map when the palace is done; Continue goes there. The missions on the first island stay open (map).
- **Mission 1**: Mother Cinder's three hearth fires ran away. They run from you, get tired, and walk behind you once you have them (`runaway_fire.gd`, quest kind `fires`). Back at the hearth the fire in the tunnel steps aside.
- **Mission 2**: Old Ferro cannot put his basket down as long as the factory runs. Lever 1 (hall) stops the bucket and with it the fire on the gallery, lever 2 (gallery) stops everything and opens the shutter and the gate (`factory.gd`, `machine.gd`).
- **Seven enemies** with own moves (`scripts/actors/ash/`): Magma Ball (bursts, then it is a cold stone), Fire Lizard (circles, lunges), Factory Worker (hammer), Ember Spearman (two stabs, spin), Ashbound Warrior (claw, fire, burning steps), Magma Golem (fists, rocks), Living Furnace (breath of fire; counts double while the door is open). All of them kneel, nobody dies. Small fires on the ground: `ground_fire.gd`.
- **Weapons**: Chain Sickle (chest map 1: the blade flies out, small enemies are pulled to you), Steel Gauntlets (chest map 2: very fast, two hits per blow).
- People: Mother Cinder, Ilse, Old Ferro, Lord Aurelio. Music: `music_ash`, `music_factory` (`build_ash_music.py`).
- Tests: `tests/ashen` 107 of 107 (every enemy, person, chest and potion can be reached, both missions from the first word to the way out, visiting again), `mission` 38 of 38, `back` 41 of 41. Not checked: balance, and how it feels to play. The beta was not built again.

## Volcano, level 1: the designs (approved 2026-12-28)
- Pictures: `Docs/designs/volcano/`. Drawn after `Volcano_level1.png`, `Volcano_level2.png`, `Volacno/` and `Weapons/Volcano/`.
- **Map 1, the burnt village** (`design_ash1.py`), **map 2, the factory** (`design_ash2.py`, `factory_kit.py`): outside, in at the front, over two floors, out on the other side. No boss in this level (owner). The ground, lava, basalt and trees are in `ash_kit.py`; it turns the palettes of the older kits into ash.
- **Enemies**: Magma Ball, Fire Lizard, Factory Worker (small, they run: owner), Ember Spearman, Ashbound Warrior, Magma Golem, Living Furnace; boss of the island: Magma Knight. Lizard, worker and spearman come from the two maps (`designs_2812/foes.py`).
- **Second round (same day), after his remarks:** weapons are approved. Spearman, worker and lizard are now built from parts of his own Ashbound, Golem and Furnace drawings (`designs_2812/family.py`; run it after `foes.py`), so all enemies look like one family. Maps laid out again on terraces (`ash_place.py`): lava runs from the crater over real falls to the lake, houses have their own path, start = pier with the boat (map 1) and a dark tunnel (map 2). `Ash.item()` complains when things stand in each other, on lava, on a cliff or on the road. The factory is cut into the mountain: gallery as high as the terraces, hall as high as the yard.
- **Weapons**: Chain Sickle (chest map 1), Steel Gauntlets (chest map 2), Quarterstaff, Knight's Sword and Shield, Fire Gauntlet, Molten Greatsword (boss).

## 0.22.0 (2026-12-27): the beta and the main game apart
- **Beta** = level 1 (Village, Old Ruins, Warden's Keep) up to the first boss, then "Thank you for playing the beta" with the Discord. As `Builds/Beta/AshesOfEternity_Beta.exe` and on the website. All movements, charged blows and sleeves of 0.20 and 0.21 are in it.
- **Main game** = everything, `Builds/Release/AshesOfEternity.exe`. No thank you for the beta any more, also not after the last mission. From now on new islands go only in here.
- The later places are on the map of the beta as "Not in the beta"; their files are not in it (browser game 9.4 MB instead of 20.8).
- Own save for the beta. The main game goes on with it when it has no save yet.
- Website: texts say what the beta is, ten languages; a hidden button for the Windows beta (`Website/data/download.js`).
- Checked in both exported versions: opening, all three places, Warden beaten, end screen, menu, map. Not played by hand from start to end.

## 0.21.3 (2026-12-27): sleeves
- **Sleeves with folds, a cuff, a bracer with straps and separate fingers**, own colours for each of the eight clothes: `arm.png` is now 20 x 7 (along x across, light side on top), made by `Tools/pixel_kit/build_arms.py`.
- **The arm lies under the weapon**, only the fingers close over the handle (`_near_arm`, `_draw_fingers()`).

## 0.21.2 (2026-12-27): his arms
- **Arms on a weapon are drawn as arms**: round shoulder, sleeve that gets narrower, elbow, bracer, hand, with light from above and before him (`_draw_arm()` in `player.gd`). Before, a small strip of pixels was turned and stretched, which looked warped from the side. The colours still come from `arm.png` of each outfit.
- Greatsword, hammers and axes from the side: both arms up in the wind-up, nearly straight in the hit.

## 0.21.1 (2026-12-27): real poses for the blows
- **The bending of 0.21.0 is gone.** It pushed the picture sideways, which looked like rubber, and he never stood straight. Now he stands, walks and runs as before.
- **New movements `heavy` and `light`**, drawn by the puppet of the art pipeline from every side, for all eight clothes: wind-up on the back foot, charged, over the top, hit with a real step and a bent front knee, follow through, recover. Numbers: `SIDE` in `Tools/art_pipeline/rigs.py`; the feet are put on the ground by `plant()` in `build_figs.py`. Clothes are painted on a straight back and then bent (`pixel_kit/lean_kit.py`). Build: `Tools/pixel_kit/build_arms.py all`. The old movements are the same to the pixel.
- **Arms and weapon** follow `BLOWS` in `player.gd`, five moments each. Timing after what pixel artists advise (slynyrd.com, Pixelblog 9 and 56): long wind-up, very fast blow, long hold. The last moment stops when you walk or strike again.
- **The streak lies on the path of the blade** (`swing_trail.gd`) and no longer goes through the ground.
- The blow of the hammers is the same as that of the greatswords now (no hop). Twin axes and the bow keep their old pictures.
- Tests: `tests/charge` 41 of 41, `tests/mission` 38 of 38. Not checked: how it feels to play.

## 0.21.0 (2026-12-27): charged blows, and his whole body in it
- **Charged blows, with every weapon**: hold the attack button. He keeps the weapon up, it starts to glow, and after about a second a flash and a clear tone say that it is full. Letting go strikes; after 0.9 seconds more he strikes by himself. Full = 2.2 times the damage, 10 pixels more reach, a harder push, a bigger hole in the ground, and it breaks the guard of the big ogres with every weapon. A full arrow flies faster and goes through. Walking is slow meanwhile, turning is allowed, and being hit breaks it off. `CHARGE_*` and `_hold_on()` in `player.gd`, sounds `gather` and `ready`.
- After seven blows without ever charging one line tells about it. Also in the list of controls and on the website, ten languages.
- The greatswords reach 8 pixels further, because he now bends into the blow.
- Tests: `tests/charge` (damage, half, full, broken off), `tests/mission` 38 of 38. The charge also looked at in Chrome. Not checked: how it feels, whether the bosses are now too easy.

## 0.20.2 (2026-12-27)
- **Sprinting with a greatsword on the shoulder: both hands on the grip** (this replaces the one hand of 0.20.0). From the side the fingers of the far hand close over the handle, also when standing, walking and striking.

## 0.20.1 (2026-12-27): walking back
- **You can walk back to every place**: off the picture along the road where you came in, and in the palace up into the wooden door. You then stand in front of the gate of the place before, and can walk on again. Nothing is forgotten on either side: ogres stay on their knees, tasks stay where they were. From the Lily Grave you come back at the boat. Code: `WAYS_BACK` in `level.gd`, `Game.level_before()`.
- `tests/back` walks every way back and forth: 41 of 41.

## 0.20.0 (2026-12-27): heavier blows
- **Sprinting with a greatsword**: it lies on his right shoulder (`CARRY` in `player.gd`).
- **Every weapon has its own blow** (`"blow"` in `data/weapons.json`, movements in `BLOWS`): slash (swords), chop (Battle Axe, Spiked Mace), slam (greatswords), crush (War Hammer, Stone Maul, with a small hop), sweep (halberd, scythe, two hands), thrust (spear). The weapon turns all the way instead of jumping between four positions, and he steps forward with the blow.
- **Heavy weapons break the ground** (`ground_break.gd`): a hole with cracks, plates pushed up around it, pieces and dust. The colours come from the tile that was hit, so it is grass with earth under it, stone, wood, carpet or water rings. `"breaks"` says how hard. It is only for the eyes, it does no damage.
- **Own colours and loose bits** (`"look"`, `"spark"`, `weapon_spark.gd`): leaves from the moss weapons, stars from the purple swords, ash from the scythe, sparks when a blow lands. The twin axes show two cuts. The bow kicks back a little.
- Damage, reach and the total time of a blow are the same as before. Heavy weapons stick for 0.035 seconds when they hit.
- Checked: pictures of every weapon, `tests/mission` 38 of 38. Looked at on path, grass and palace carpet; for house floors only the kind and colours. Not checked: how it feels to play, water, the speed in a browser or on a slow computer.

## 0.19.1 (2026-12-27)
- **Arms on the weapon**: seen from the side the elbow hangs low and to the back, it only points forward when he lifts the weapon over his head. The hands are a little closer to the body, so the arm bends.
- **The sharp side goes first**: the Battle Axe, the War Hammer and the second hand axe were held back to front. Facing up or down, every weapon with one edge (also halberd and scythe) was turned the wrong way. `_turn_edge()` and `EDGE_LEFT` in `player.gd`; a new weapon picture has its edge on the right, or goes in that list.

## 0.19.0 (2026-12-27): beta, ready to go online
- **After the last mission: "Thank you for playing the beta"**, with a button to the Discord (https://discord.gg/mspCU63H3) and one to keep walking around (`_thank()` in `errands.gd`, words in `data/errands.json`). The main menu has "Discord" too. The address stands once in the game: `Game.DISCORD`.
- **Website: own page for the Discord** (`community.html`), in the menu and the footer of every page and on the home page, ten languages. The version is called "beta 0.19".
- **Ready for Cloudflare Pages**: steps in `Website/README.md`, files `_headers` and `robots.txt`, a "page not found" that also works at deep addresses, and `build_release.py` warns when a file passes 25 MiB (the game is now 20.8).
- Fixed on the website: things that flew out of the loading screen could hang still in front of the game when it loaded fast.
- Home page: the forest no longer ends in a straight line against the start picture. The treetops are whole and low in the middle, so the traveler stands free, and the forest goes from night to day in dots (`sky`, `night` and `dusk` in `js/world.js`).
- Still to do once the address is known: the full address of `share.jpg` in every page, otherwise Discord shows no picture with the link.
- Checked in Chrome: the last scene, the thank-you and its button. Not checked: Firefox, Safari, Cloudflare itself, native speakers for the new texts.

## 0.18.0 (2026-12-26): Ironfang is finished, website updated
- **Small bar on the map for every island** with how far you are, in the whole map and at the top of an island; gold at 100 %. Every place, the hidden one and the three missions count the same, a mission grows with its steps (`Game.island_progress`). New islands count by themselves; only missions have to be added there.
- **The website has the new game** (owner: "you can put it on the website") and 29 new entries in the codex, in all ten languages: the 15 people of the village, innkeeper, old man, Marla and **the Old Wanderer** (the shape of the player with a question mark: nobody remembers his face), six enemies, the Eternal Sentinel, the bow, the Sleeping Star and the wanderer's garb. The last mission things are covered as secrets. The group "Ogres" is called "Enemies" now.
- Not in the codex on purpose: Dray, the Cosmic Cloak and the Star Eater (third island).
- Checked in Chromium: all 86 entries, phone width, the game starts. Not checked: Firefox, Safari, the vision scene inside a browser, native speakers for the translations.

## 0.17.1 (2026-12-26)
- **The blow with a greatsword** (owner: "the final part looks weird"): it ends low in front of him with both hands on the handle, no longer in the ground, sweeps instead of jumping, and is lifted back up more slowly. Damage and timing are the same. `BLADE_TWO`, `SWEEP`, `LIFT` and `HOLD` in `player.gd`.
- Fixed: the key on Marla's third arrow did not fit the golden door. Who had never found the golden key in the camp could not go on.

## 0.17.0 (2026-12-26): the vision, end of Ironfang
Idea from the owner. Only in the `.exe`, not on the website. With this Ironfang is finished.
- **After the forge the Star Eater takes you away** (`scripts/world/star_vision.gd`): a black hole opens, you stand in Dray's hall, stars come down and your clothes become **the Cosmic Cloak**, he opens his eyes and asks "Who are you?", and you are back with Hesta. Nobody tells the scene, only he speaks.
- Back home cloak and power leave again: "You're not ready yet." **What stays is a plain purple sword, The Sleeping Star** (`star_asleep`): same strength, no black hole, no stars. The cloak cannot be worn.
- **For the third island:** `star_eater` (black hole) and outfit `cosmic` are finished and waiting. Give both to the player and set `progress.star_awake = true`; without that flag a save with the Star Eater is changed to the sleeping sword when it is loaded.
- The cloak exists in all movements; its small stars flicker once in a while (code in the colours, see `build_cosmic.py` and `shaders/actor.gdshader`).
- The public version now contains the pictures this scene needs (Dray asleep, his hall, his face), nothing else of the ending.
- Checked by script: the scene with pictures (`tests/vision.tscn`), also from the exported files, and the whole mission chain. Not checked: sound by ear, Windows.

## 0.16.0 (2026-12-26): longer missions, greatswords in two hands
Asked by the owner after playing 0.15.0. Only in the `.exe`, not on the website.
- **Greatswords are always held with two hands** (standing, walking, sprinting, hitting, casting), in every outfit and direction. While sprinting the blade points forward. The heavy weapons with a long shaft go into both hands while sprinting, all other weapons are held in front instead of trailing behind.
- **No arrow and no gold mark on the map for the missions any more.** The goal is a riddle, the last clue stays in the pause menu, and the innkeeper gives a clear hint when you are stuck. A gold mark only stands over a person who waits for you, once he is on the screen.
- **Mission 1:** the wardrobe has a lock with four picture wheels: the evening round of the wanderer (well, bees, bell, star). A letter on his desk and four neighbours each know one part.
- **Mission 2:** the old man does not know where Marla went. Emil the postman has her first arrow with a note; three more arrows follow (Old Ruins, Field of the Great Sword, the boat at Last Hearth), each guarded by ghosts, the last one with the golden key. At the Lily Grave three stones hold her chains; every stone that breaks wakes a new wave.
- **Mission 3:** Hesta has a rhyme with three lines: a piece of the King's crown (palace), a cold flame (Lily Grave, at the feet of the statue) and the golden stone (gold cave). New enemies in the simple style: Halo Sentinel, Paladin Recruit, Radiant Knight. The Eternal Sentinel has three phases: twice he hides in a shield until his helpers kneel, then he is angry.
- Falling in one of these fights: you rise where the fight began. Broken chain stones stay broken. Old saves go on at the right step.
- Checked by script: every spot can be reached on foot (`tests/reach.tscn`), the whole chain once (`tests/mission.tscn`). Not checked: difficulty, how hard the riddles are for somebody who does not know them.

## 0.15.0 (2026-12-26): three missions after King Gorath
Story and order from the owner. They start when the palace is finished and always run one after the other (`data/errands.json`, `scripts/world/errands.gd`). Not on the website yet, by his wish: test it in the `.exe` first.
- **The wanderer's house.** The big house on the square is shut from the start. After the King the chief gives you the key. In the wardrobe hang the clothes of the old wanderer (**The Wanderer's Garb**, after the fourth figure of the owner's character sheet, all movements). You can sleep in the bed. Then back to the chief.
- **Marla.** The old man's wife has been gone for six hundred years. She hangs asleep in the dead tree of the Lily Grave (first the owner wrote "ghost island", then corrected it to this place). Five ghosts guard her. Who never found the golden key gets one from the old man. Reward: **Marla's Bow**, a new kind of weapon that shoots arrows (mouse direction, or the nearest enemy in front of you).
- **The golden stone.** Hesta, the blacksmith, asks for it. It lies on the lower floor of the gold cave; there an **Eternal Sentinel** (big one of the Gilded Expanse, first enemy in the new simple style with movements) comes down in a beam of light: small boss with own music, faster below half health. Back home Hesta calls Nyx and together they make **The Star Eater** (after the owner's picture): it throws a black hole that pulls in enemies, shots and chickens.
- Gold mark on the map and arrow for the running mission. The wounded man now lies at Doctor Vane's. Three straw men near the market to try weapons. When all is done the ghosts of the Lily Grave come back at every visit.
- Checked by script: the whole chain once from the locked door to the new sword (`tests/mission.tscn`). Not checked: difficulty of the Sentinel, the feel of the bow, music by ear.

## 0.14.0 (2026-12-26): the bigger village
- **Level 1, place 1 is about half as big again** (4064 x 2176, was 3168 x 1792) and has 19 buildings, was 7. Shown first, approved by the owner with one change: a path from the street to every front door. New: upper street with the inn The Last Cup, three houses, chapel, graveyard with one open grave; post house; smithy, bakery and tax office at a market square with an old tree and three stalls; south street with the house of the twins, a barn, Wenna's house, a garden and beehives. Start, cave, field, bridge, ogre camp, ruins and gate are the same, only further apart. Same 17 ogres, same quest.
- **15 new people** (designs approved by the owner; painted with the faces, hands and boots of his four villagers) with idle and talk movements, and three sorts of lines: before, after the village is free, after the King. Emil the postman walks his round, Pip runs around the well; they stop when you come near. New innkeeper inside the inn. The five other designs (Mother Cinder, Old Ferro, Ilse, Tomas, Lord Aurelio) wait for their own islands.
- **12 new rooms**, one for every new building, with things to look at and some potions. Eleven chickens (the chief counts them) and the goat move about; chickens run when you come close.
- Checked by script: every door, person, potion and the gate can be reached, every room can be entered and left, the quest runs to the end and the gate leads to the ruins. Not checked: a real play-through, speed on a normal PC.
- Waiting for approval: the other new enemy designs (islands 2 to 4) and the Immortal King after Wukong (second last boss).

## 0.13.0 (2026-12-26): public version and website
- **Public version, only island 1.** Export presets "Island 1 (browser)" and "Island 1 (Windows)" with the feature `island1`: no test room, the other islands stay under the clouds, nothing of Dray or the ending inside (`data/ending.json`, his scripts, pictures, music). After King Gorath: "Thank you for playing". The full project is unchanged and still has everything.
- **Website** in `Website/`: home, codex (57 entries of island 1 with search, groups and covered secrets, whole levels as maps you can drag), play page with the health bar as loading bar and full screen, credits page. 10 languages (en, nl, fr, de, es, pt, it, ru, zh, ja). Plain HTML, CSS, JavaScript, made for GitHub Pages. How to change texts: `Website/README.md`. The lore texts are a first version; the owner rewrites them later.
- **Website, second look (owner, same day):** no light and dark mode any more, one look in the colours of the game. The page itself is a piece of the island, painted from the real tiles: forest, village with a road, brook and cliff, river, battlefield, beach, castle wall. The text sits on the panels of the game. The pictures "spit out" weapons, potions, barrels and sheep that bounce over the page and can be kicked; the traveler follows the mouse on the road and beats ogres (they kneel and get up again); villagers say one line. Footer: © 2026 Arne Van Gorp. Credits page: Arne, Claude, the games it learned from (Hyper Light Drifter, Elden Ring, Pokémon), Godot with its licence, fonts.
- P also opens the menu (a browser keeps Esc for itself in full screen). The map key works on AZERTY too. In the browser the key names follow the keyboard of the player.
- Checked in Chromium: all pages in all languages on a wide screen and at phone width, game start, new game, menu, full screen, saving after a reload; all ten places of the public version open without missing files. Not checked: Firefox, Safari, sound by ear, speed on a normal PC, a play-through in the browser.

## Complete
**The last boss, on its own** (0.12.3, `Builds/FinalBoss/AshesOfEternity_Dray.exe`, one file, asked for by the owner before the other islands): you stand at the gate of a floating cathedral with the **Ash Cloak** and the **Raven Sword** (the same sword as his), he sits at the end of the aisle.
- **Dray, Slayer of Death; in his second life Dray, the Devouring Sky** (new names after the owner's feedback). Name, armor, sword, arena and the idea "he feels that you are the new Death" are the owner's; the words are written here. Designs were shown first and approved ("you can start implementing it").
- First life (1300): night cut (three different strokes), closer (falls apart into stars, comes back with a thrust), grave lines (cold fire through the floor), night wave (flying crescent), the fall (out of sight, then down on your shadow), whirl. Second life (1500): all of these faster, and comet, hunger (black hole), falling sky, orbit (rings with a gap), crown of swords. He speaks during the fight.
- **0.12.3, new words:** all of Dray's lines and the text in his four films are rewritten. He is evil: he drank the golden potion, broke Death so that it would work, and tries to stop you from becoming the new Death (lore from the owner). The earlier sad lines are gone.
- **0.12.2, the ending** (owner: "he wasn't Death, the staff holds it"): after the fight Dray tells you to pick up the broken scythe; you walk to it and take it (E). New film "reborn" (seven scenes, own music `music_ender_dawn`): the scythe mends in the hands of the traveler, he changes into his final form, walks with Dray, and the tired ones can sleep. It uses the owner's own character sheet (fifth and sixth figure), not newly painted heroes. Afterwards you play on in the final form (`player_death`, all movements) with the mended scythe "The Last Mercy". Second life a little harder: +20 % damage, 950 health, about 8 % faster, shorter breaks.
- **0.12.1, after the owner played it:** short sharp chin and a dark steel collar in the films; the figure in the fight now has the detail of the approved figure sheet (worn armor, torn cape, burning sword trail) with all moves kept; the fight is much easier (about half the damage, slower moves, more warning, longer breaks, less health, 5+4 potions, a red potion gives 55 here); if you fall in his second life you start again there (while the program stays open); wind 11 dB softer.
- **The lost souls are the skill of the player's sword** (owner's correction), not an attack of Dray: five souls, each hits once and is gone. Blows with the sword give mana back.
- Three moving films (he wakes, he becomes the sky, he sleeps again) with a whistling wind under them; own music for sleep, first and second life, one melody.
- Nothing is saved in this program. After falling you start again at the gate without the films.
- Checked: the whole route once by script, every move once, a fight of the computer against a simple walking player, the exported file starts. **Not checked:** real play, difficulty, sound by ear, Windows, gamepad.
- Not connected to the story of the main game yet: Dray and his sword can be tried in the test room, the hall has no place on the map.

**Start menu:** New Game, Continue, Map, Test Room (separate), Settings, Quit. New picture in 0.8.2, drawn by code after the idea of the owner's home-screen concept: the traveler, the five lands, the moon, Death in the clouds, an old arch with lilies. The layers drift softly, his cloak moves.

**Opening scene** (all pictures new in 0.8.1, the words are the same): New Game starts a lore scene of about 95 seconds: ten pictures with moving layers and moving parts (cloaks, water, light, bottle), short text, music, no voices. All of it is drawn by code in the style of the levels; nothing comes from the map or the concept art. The pictures: Death and a child on the road; the golden city; the stone lily below the city; the potion and the crowd; Death at the bed of the old king; the blow under a black sun; the broken scythe and the broken moon; the endless row of tired people, the old king among them; the traveler and the five islands; the name of the game with one lily. One key goes to the next picture, Esc skips. Text: Death was a quiet guide; a potion of infinite life was found and whoever drank it never grew old; Death still came, that was the order of the world; a lone figure killed Death; now nobody can die; a thousand years later one traveler sets out. The killer is a plain silhouette on purpose: who he is has not been decided.

**Level order (changed by the owner):** **a level is three places.** Level 1 is the Village, the Old Ruins and the Warden's Keep, played in one go: behind the gate of a place the next place starts, with no panel and with the game saved. Only behind the boss of the keep comes "Level 1 complete" with **Next level** or **Save game**. Every island has 9 places = 3 levels (the last place of level 3 is the boss of the island). This division for the later places is my reading. Continue goes to the first place you have not finished. Potions are carried along, with at least three of each. Level 2 is made too (0.9.0): two places and a secret one. Level 3 is made as well (0.10.0): two places. Level 4 is made (0.11.0): the bridge outside and the palace inside. **With it the first island is complete.** The second island (Ashen Furnace) opens on the map but has no levels yet: Next level is grey and Continue opens the map with a note.

**Map** (`scripts/ui/world_map.gd`, picture by `Tools/pixel_kit/world_map.py`, design approved by the owner on 2026-12-24): 5 islands in the style of level 1, drawn by code.
- Whole map on one screen; choosing an island zooms in on the same picture. Opens with M in a level, or with Map in the start and Esc menus. Keyboard, mouse and gamepad.
- Stones are levels: orange finished, blue next, grey not reached, red boss, purple hidden place. Finished places can be visited again, nothing starts from the beginning (owner, 0.11.1).
- Every island has 9 places (3 levels of 3) and 1 hidden place. The card says which level and which place it is. Only the ogre places have names. The picture did not change.
- Islands you have not reached are dark and under clouds. The City of the Dying appears in the sea after the fifth island (owner's choice).

**Inventory** (I, `scripts/ui/inventory.gd`): the weapons you found, with damage, speed, reach, push and special traits; choose the one in your hand. Shows potions. Works in levels and in the test room. Q still changes weapon quickly.

**Quests** (`Game/data/quests.json`, `scripts/world/quest.gd`, asked for by the owner): every level has one. Somebody asks, you do it, an arrow leads you back, you talk, the gate opens.
- Village: the Village Chief at the well. Incapacitate all 17 ogres. The arrow also points to the last three. When they are all down, every villager thanks you. The gate opens after the talk with the chief.
- Old Ruins: the Runaway by the road. Untie three villagers (ring of stones, square, lower ring); this only works when the ogres near them are down. She gives you the key. The gate opens when the big guard is down too. This quest is my idea, following the chief's story.
- The keep: the Smith by the road. His daughter and two others sit in the cells. The big jailer (an Ogre Brute) in the torture chamber drops the key. Open the three cells, go back, the Smith drops the bars of the arena. Then the boss.
- Falling down, or Save and quit, keeps your work: ogres stay on their knees, freed people stay free. There is no way to start a place again (owner, 0.11.1).

**Full screen:** the game starts in full screen. F11, Alt+Enter, Settings > Display, or maximizing the window switches. On screens that are not a whole multiple of 640 x 360 full screen fills up anyway, with slightly uneven pixels; a window keeps whole pixels.

**Armor** (Inventory, second page, Q or mouse): Traveler's Clothes, and the **Ironfang Armor** hidden behind the great pillar in the Old Ruins (easter egg; the Grandmother gives a hint). Only looks, no bonus.

**Stance:** light weapons are held ready in front, heavy ones over the shoulder. Before, they hung in the ground. Since 0.8.2 every weapon is in front of the body when he is seen from the side, with his fingers over the grip (owner: the near hand holds it). Weapons with a big head (axe, maul, hammer, scythe) are held a little lower so his face stays visible. With the twin axes the far arm is drawn by `player.gd`, so from the side each hand holds one axe.

**Level 1, The Village** (`Game/scenes/world/level_1.tscn`), layout after `ConceptArt/level_1_village.png`, design approved by the owner on 2026-12-24:
- All art is drawn for the game by `Tools/pixel_kit`. Nothing is cut from a picture. Style: Hyper Light Drifter mood, no outlines, violet shade, big pixels (1 = 2 game pixels, like the ogres).
- 3168 x 1792 pixels, about 25 screens. Tile layers for grass, soil, stone path, water and forest floor; 162 separate props from reusable prop scenes; about 1200 single plants and trees; moving waterfalls, river, mill, fires and smoke.
- Goal: the quest of the Village Chief. Shown at the start and in the pause menu.
- Main road: clearing (bottom left), two patrolling scouts, village square with well and mill, two ogres near the bridge, wooden bridge, lumber camp with four ogres, gate with two guards. The gate opens after the quest.
- 17 ogres (two at the cave chest, two at the lily font, two at the eastern potion, one at the potion behind the farm), all Raiders (the small adult ogres). They patrol, notice you, attack, react to hits, and stay down when defeated. At most three attack at once. Encounters do not follow you across the level.
- Off the main road: cave with a chest (Battle Axe), ruins with the lily font east of the river, potions in the start ruins, behind the farm, by the camp tent and at the end of the eastern path.
- Behind the gate the Old Ruins start.

**Level 1, second place: The Old Ruins** (`Game/scenes/world/level_2.tscn`), layout after `ConceptArt/level_2_ruins.png`. The owner asked to build it directly, so **he has not seen it before it was built**:
- Drawn by `Tools/pixel_kit` (`ruins_kit.py`, `build_ruins.py`). New: rock face with columns, grass edge, great pillar, hollow pillars, arches, aqueduct, walls, rune stone, drifting mist. Trees, path, gate and plants come from level 1.
- 3168 x 1792 pixels. A high ledge; nobody can fall off or get into the forest below.
- Goal: the quest of the Runaway. The gate opens when it is done and the big guard is incapacitated.
- Road: start (bottom left) with rune stone, square with the great pillar and three ogres, road to the right, gate with an **Ogre Brute** (first big ogre of the story). A second, higher road runs along the top to the ring of stones on the left.
- 13 ogres: 12 Raiders, 1 Brute.
- To find: Twin Hand Axes in a chest in the ring at the bottom right, lily font behind the arch with the steps, three healing potions, one mana potion, texts on the rune stone and the great pillar.

**Level 1, third place: The Warden's Keep** (`Game/scenes/world/level_3.tscn`), layout after `ConceptArt/level_3_keep.png`. Built directly, as asked; **the owner has not seen it before it was built**:
- Drawn by `Tools/pixel_kit` (`keep_kit.py`, `build_keep.py`). Raised stone floors with walls below them, battlements, towers, cells, torture chamber, arena with rings, torches, banners, chains, bridge, waterfall. The left part of the picture is damaged (loose blocks); there the game has a watchtower on the shore.
- Road: start bottom left, courtyard with crane and tent, torture chamber, steps down to the cells, great stairs, arena, bridge, gate top right. The path on the left goes to the chest with the Stone Maul.
- The way out was redrawn in 0.8.2: one castle wall with the gate, a river that comes out of an arch in the wall and falls into a ravine, a bridge over it, rock below the edge of the grass.
- 7 Raiders, 1 Brute (the jailer) and the boss. Four potions, lily font at the foot of the great stairs, three things to look at.

**First boss: Vargun, Warden of the Ironfang** (`scripts/actors/ogres/warden.gd`, sprite by `build_warden.py`):
- Second only to King Gorath, and he talks. Name and words are my working texts (`data/npcs.json`, `warden`).
- Scene when you walk into the arena: the bars shut, dark film bars, the camera goes to him, he says that what you did was talent, his name appears, roar, fight. After falling down you start at the great stairs and he only says one line.
- Moves: wide cut, sword slam that sends rows of vines over the floor (green marks show where), shoulder charge, and below half health vines under your feet. After every move he needs a breath.
- On his knees he gives you credit for everything you did and leaves his sword in the ground.

**Green Stone Greatsword, high class** (from Vargun): right mouse or K is a **ground slam with vines** around the point where you strike: 34 damage, holds enemies 1.3 seconds (bosses half a second), 30 mana. Only one mana skill at a time: with this sword the gauntlet does nothing. The inventory says so.

**Level 2** (new in 0.9.0, 2026-12-25). The owner sent three pictures, had stairs, bridges and placement of the design redone, approved it, and then asked to build all of it without asking further. **Infiltration, two rooms and one secret room** (owner). Order (owner): first the gold cave, then the ogre camp, which is the end of level 2. The key of the secret arena lies inside the big stone house of the camp (owner). All words, the missions and the way sneaking works are my ideas.
- Drawn by `Tools/pixel_kit` (`plan.py`, `design_*.py` = the approved pictures, `place_scene.py`, `build_cave.py`, `build_camp.py`, `build_lily.py`). Stairs only where there is a cliff, bridges exactly as wide as the road.
- **Sneaking** (`scripts/world/stealth.gd`, `ogres/ogre.gd`): the light on the ground shows where an ogre looks; fences, huts and rocks stop it. Walking is silent; running, fighting and skills are heard. In high grass they do not see you unless you run or stand almost against them. A question mark fills up while an ogre becomes sure, then he shouts and calls the others close by. Out of sight he goes to where he saw you last and gives up after five seconds. A blow he did not see coming brings a Raider to his knees at once; a big ogre feels it four times. Fighting your way through is possible too.

**Room 1: The Gold Cave** (`level_4.tscn`), after `level_5_goldcave.png`:
- Mission: the Weaver (freed in the keep) asks for her brother and his two children, miners in the gold cave. The key hangs in the yard of the wooden fortress. The front gate is barred from the inside; the small road on the left goes around to a gap in the fence at the back. From the yard you can lift the bar of the front gate. The key opens the cave. You walk into the cave mouth and stand inside, in the cut-open hill. Three miners tied to posts; when they are free the barrier on the road in the east goes, nobody has to be visited again.
- The golden door is locked. Violet flames and white lilies lead to it.
- 17 ogres (one Brute). Spiked Mace in the chest on the training ground, lily font on the old round floor, three healing potions, one mana potion.

**Room 2: Last Hearth, the ogre camp** (`level_5.tscn`), after `level_4_camp.png`:
- Mission: the Boatman explains it. The key of the horn gate hangs beside the door of the big stone hall. Behind the horn gate comes "Level 2 complete".
- **The hall can be entered.** The chief sleeps beside his fire; who runs or swings a weapon in there wakes him, is thrown out, and the yard knows. Behind his chair hangs the **golden key**.
- With the golden key, violet flames burn on the way to the boatman's boat (end of the small road in the south). It goes back to the golden door in the cave.
- 20 ogres (one Brute). Mossblade in the chest behind the small bridge, lily font in the ruins, three healing potions, one mana potion.

**Secret: The Lily Grave** (`secret_1.tscn`), after `level_6_secret.png`. A piece of the land of death: hollow wanderers, lost wisps and one spectral guardian instead of the ogres in the picture.
- **The Sleeping Knight** (`lily_knight.gd`, sprite by `build_lilyknight.py`), "just one of the enemies in the death land, a middle enemy" (owner): 260 health. He steps out of his statue and tells the prophecy (owner): every thousand years a new form of Death comes to exist. Moves: wide scythe cut, falls apart into petals and appears beside you, rings of light on the floor, below half health a fan of light.
- Reward (owner): the **Reaper's Scythe**. In the chest: the **Cloak of the Lilies** (looks only).
- The dark cave behind the lilies leads back to the camp; before the fight you can also leave through it.
- Every place stays as you left it while you are away (`kept` in the save file). The golden key is kept for good, so the secret place can still be done later.

**Level 3** (new in 0.10.0, 2026-12-25). The owner sent two pictures and asked to build them directly: "it will only be 2 ones", first the sword field, then the fortress, a mini boss at the end ("not a big one"), and on the field a mission to free people who were buried alive. It is the second last level of the ogres, so Palace Bridge and Gorath's Palace became **level 4** on the map. All names and words are my working texts.

**Place 1: Field of the Great Sword** (`level_6.tscn`), after `level_7_sword.png`:
- Mission: the Sergeant behind the bridge. The army of the lily lost here on the day Death fell; nobody died, they only stopped getting up. The ogres could not sleep because of the voices, so they bury them. Five are in the ground: west, north (shrine), old graves in the north-east, south, and one in a cloth beside the open grave. You hear them knock. Dig three times (E). Not while an ogre stands beside it. When all five are out, the gate in the north-east opens at once.
- Seven soldiers sit and lie on the field and can be spoken to.
- 15 ogres: Raiders, two Brutes with the cloth, and the new **Ogre Spearman**. The rules of sneaking from level 2 work here too, but fighting is just as possible. Greatsword in the chest in front of the cave in the south-east.

**Place 2: The Horned Fortress** (`level_7.tscn`), after `level_8_fortress.png`:
- Mission: the Old Captain. The front gate is barred from the inside. The road goes around the wall to a hole in the rock that comes out in the yard. The key of the cells hangs in front of the feast hall, on the third floor. Four people sit in the cells on the second floor. When they are free, the bars at the great stairs go down.
- 17 ogres (Spearmen, Raiders, a Brute, two Palace Ogres). War Hammer in the chest under the ruined arch outside.
- **Mini boss: Morr, who keeps the chair warm** (`ogres/throne_keeper.gd`, sprite by `build_keeper.py`): 290 health. He sits on the throne of the King, who left a hundred years ago, with a crown that is too big. Moves: wide cut, jump with a ring over the floor, below half health he calls the guards: nobody comes, his crown falls off, and he stands there with hanging arms (hit him then). After that a whirl with the halberd that leaves him dizzy. He asks you to come back for him when you have learned how to end things. Reward: the **Stair Guard's Halberd**.
- Behind the throne: "Level 3 complete".

**Level 4, the last one of the ogres** (new in 0.11.0, 2026-12-25). The owner sent two pictures (castle inside, castle outside) and asked to build it directly: the final castle with the biggest enemy, a really moving cinematic for his entrance, a second phase with its own cinematic, and at the end a gate to the outside with a cinematic of a boat and the next island. The level starts outside, the inside is separate "like the inside of houses", and a little bigger than the other places. All names and words are my working texts.

**Place 1: The King's Bridge** (`level_8.tscn`), outside at dusk:
- One way: stone bridge, road, great wooden bridge over the moat, great stairs, palace door. Two waterfalls come out of the walls. A side path east leads to a garden with the **Royal Guard's Spear** (fast, long, narrow) in a chest.
- 10 ogres. The door opens when the two Palace Ogres in front of it kneel. The Bread Woman stands at the start.

**Place 2: Gorath's Palace** (`palace.tscn`), after `level_9_palace_inside.png`. 3840 x 1984 pixels, the biggest place so far:
- Bottom hall with the inner gate (push it), corridors with red carpets around the barracks, stores, three cells, feast hall, forge, great corridor, armoury, cellar, the great stairs, the throne hall. Dark, with warm light only where a fire burns. No weather inside.
- Mission: the Old Servant. Three chains hold the bars at the great stairs: guards' room, forge, feast hall. A winch cannot be turned while a guard of that room is on his feet.
- Not needed: the key of the cells in the armoury and the three people in the cells. The front door leads out to the bridge again; everything stays as you left it.
- 20 guards.
- **King Gorath** (`ogres/gorath.gd`, sprites by `build_king.py`), 168 pixels high, the biggest enemy so far. He waits for an end like everybody else, and he cannot simply kneel: the potion makes his body get up again. **First life** (480 health): three-hit combo, leap, ground fissure, roar with falling rocks; faster below half. **Second life** (460 health), burning, without armour: combo with fire that runs on, three leaps in a row, pillars of light under you and in a ring around you, two fans of flames, and near the end four heartbeats that go through the floor as rings. After the three leaps and after the heart he is out of breath: hit him then. Own music.
- Falling down in the fight: you stand at the foot of the great stairs, he starts again from his first life, the films do not come back.
- After the fight he gives you **the King's Cloak** (looks only) and asks you to come back to him first when you have learned how. The gate behind the pillars opens to the sea.

**Films in the levels** (`scripts/ui/film.gd`, `films.gd`): three, about 95 seconds together, drawn by code like the opening but with more movement (camera through the columns, fires that light one after another, falling stones, armour that breaks into pieces, waves, a boat that is rowed). 1: the King stands up (7 pictures). 2: he breaks (4). 3: the gate, the boat, the crossing, the next island (4). E = next picture, Esc = skip. Texts only, no voices.

**Going back** (new in 0.11.1, owner): with the map you go to any place you have reached, at any moment, and the place you leave waits as it is. A finished place is a visit: ogres kneel, gates are open, no arrow, no mission. Behind the last gate the road goes on to the next place; the gate to the sea opens the map. After King Gorath is beaten everybody on the island, also Vargun, Morr, the Sleeping Knight and the King himself, calls out when you come near and has at least two things to say about it (`king` and `call` in `data/npcs.json`).

**A theme for every boss** (new in 0.11.2, owner), written and calculated in `Tools/art_pipeline/build_boss_music.py`: Vargun, a proud march with horns and war drums; Morr, a limping music-box waltz with a horn call that nobody answers; the Sleeping Knight, glass bells, harp and voices; Gorath, a slow lament with organ and a bell; burning Gorath, the same lament twice as fast. Which one plays: `music` of the boss in `data/npcs.json`, the second life in `king_fight.gd`. Nobody has listened to them yet except the owner. `music_boss` is not used any more.

**How people talk** (owner, 0.11.1): like people, not like a book. Short forms (I'm, don't), interruptions, own habits, and jokes where they fit; the sadness stays underneath. All texts in `npcs.json` and `quests.json` were rewritten. **The films are told by an outside voice**, a storyteller who tells it later on the island, not by the King; as text, no sound.

**Weather** (since 0.10.0, owner): sun, rain or thunderstorm, by chance per place: 64, 23 and 13 out of 100 (`scripts/world/weather.gd`, `CHANCE`). Chosen when you enter a place, saved with it, never changes while you are there; a new visit rolls again. Rain and thunder have their own volume in Settings (Weather). In houses the rain is dull and no drops fall. In the rain ogres hear you less (65 %, in a storm 45 %). No rain falls in the gold cave. The Lily Grave has no weather. Y changes the weather in the test room.

**Sadder words** (owner: the game should feel dark, many people want it to end): every villager, giver of a quest and freed prisoner got at least one line about a life that does not stop. No ways to end it are ever named; they are tired and wait for Death.

**Houses you can enter:** all 18 houses and the mill (seven until 0.13). One standard room (exit mat, fireplace, windows and table always in the same place) in four looks: purple, blue, green, and the mill. Walk up into a door to go in, walk down on the mat to leave. Two villagers live inside, two stand on the square. Shelves, beds, drawers and crates can be looked at; four of them hide a potion. The village outside stands still where you left it.

**Player:** sprint (Shift), a press just before you can act still counts, carries only weapons that were found.

**Ogres:** chunkier pixels (1 sprite pixel = 2 game pixels, same size on screen), 180 to 345 frames each, and their own moves:
| Ogre | Moves | Weakness |
|---|---|---|
| Raider | double jab, flying tackle, stone throw, keeps circling and backing off | slow to get up after a tackle |
| Spearman | long straight thrust, spear throw, keeps you at the length of the shaft | step beside the point; without his spear he runs |
| Brute | backhand sweep, ground pound with shockwave, bull rush | hits a wall: dizzy, takes 1.5x damage |
| Palace Ogre | guard, uppercut counter, hook, stomp that sends rock spikes | hit from behind, or use a heavy weapon |
| Vargun | wide cut, vine slam, shoulder charge, vines underfoot (below half health) | catches his breath after every move |
| Morr | wide cut, jump with a ring, calls guards who do not come, whirl | the moment after the call, and dizzy after the whirl |
| Gorath, first life | three-hit combo, leap, ground fissure, roar with falling rocks | every blow is announced long before |
| Gorath, second life | combo with fire, three leaps, pillars of light, flames, heartbeat | out of breath after the leaps and after the heart |

**Ironfang weapons:** Battle Axe, Twin Hand Axes, Spiked Mace, Stone Maul, Mossblade, Green Stone Greatsword (rock spikes and vines, for mana), Reaper's Scythe, Greatsword, War Hammer, Stair Guard's Halberd and Royal Guard's Spear. All usable in the test room, all to be found in the story; where is in `Game/data/world.json` (`weapon`) and in the reward of each boss.

**Test Room:** all 29 enemies, all weapons, all test keys. Does not touch the save.

## Tested
**The owner tests himself: no long test runs unless he asks for one.** 0.11.1: only a short check of the new parts (map, going back, every place opened once as a visit), 34 of 34. The expectations in `self_test.gd` were updated for 0.11.1, but the full test was not run. The one failure of 0.11.0 whose cause was unknown was a mistake in the test (it counted a weapon the robot never picks up). 0.11.0: level 4 passed from start to end in its own run. Older result: `tests/self_test.tscn` on Linux with the same Godot version: **All 621 checks pass** (0.10.0: full run 620 of 621; the last one still expected the War Hammer to be a test-room weapon, was corrected and passed in its own run). New in 0.10: both places of level 3 walked over every road, stairs and bridge with the keys, all five graves, the hole in the rock, the front gate, four cells, every move of Morr and of the Spearman, a fair fight against Morr; the weather (how often, own volume, kept after falling down, lightning, dull in houses). New in 0.9: both rooms and the secret place: every goal, road, pair of stairs and bridge walked with the keys, every rule of sneaking on its own, a bot that gets to both keys and out through the horn gate without being seen once, the hall, the boat, the golden door, every move of the knight and a fair fight against him. For level 1 it checks: start place, camera, the whole main road walked with the real keys over the bridge to the gate, every goal and hidden place reachable on foot, nothing reachable outside the level or behind the shut gate, house, well, river, fence and forest are solid, patrols, a real fight with sword blows, an incapacitated ogre does not block, villagers talk and cannot be hit, every house can be entered and left, everything in the rooms can be reached, hidden potion works once, chest, font, potion, falling and restarting, guards and gate, end panel. For level 2: every goal reachable, both roads walked with the keys, cliffs and pillars solid, three ogres on the square, a real fight against the Brute, gate, end panel, and going from level 1 to level 2 by itself. Also the menu, opening scene, maps, saving, every ogre move, guard break, stone sword, and all 26 enemies in the test room.
The owner has played version 0.2 on Windows. Versions 0.3 to 0.11 were not started on Windows by me.

## NOT tested
- This version on Windows
- How sounds and music sound (nobody listened)
- Real gamepad, fullscreen, AZERTY key labels
- Balance: damage, health and speeds are first guesses

## Left alone on purpose
- Final boss (owner: leave alone for now)
- Enemies of the other chapters: still the detailed first version with simple moves. They get the same treatment as the ogres when their chapter is up
- Fire Gauntlet: belongs to the volcano chapter. Only in the test room
- Molten sword from the ogre weapon sheet: belongs to the volcano chapter

## Needs polish
Level 4:
- Difficulty is a first guess. The test robot needs about 20 seconds and all its potions for the first life and about 30 for the second. `hp` in `data/enemies.json`, damage in `gorath.gd`
- The first, smaller Gorath sprite (`enemies/gorath`) is not used any more
- The films were checked picture by picture; how the timing feels with sound has to be seen by a human
- The bodies of the people in the cells and of the Bread Woman and the Servant are existing villagers
Level 3:
- Difficulty is a first guess: health and damage of the Spearman (`ogre_spear.gd`) and of Morr (`throne_keeper.gd`, `hp` in `data/enemies.json`). The test robot beat Morr in about 12 seconds with the battle axe
- The Spearman uses the body of the Raider
- How often it rains and how strong the lightning is, is a first guess (`weather.gd`)
- The map picture still shows the old idea of these places
Level 1:
- Hero and villagers have smaller pixels than the level. The owner was asked and has not chosen yet
- The potion pedestals and the lily font are from the first version and do not have the new style yet
- The reference shows green ogres with axes and villagers who sit or kneel; those sprites do not exist yet
- Balance (17 ogres, damage, number of potions) is a first guess
- Ogres do not walk around obstacles, they slide along them
- The map pictures of the other four islands are an idea of the owner's chapter maps; their levels have no names yet
Level 2:
- The picture shows a green big ogre; the game uses the existing Ogre Brute sprite
- Level name and texts are working titles
- Difficulty is a first guess

Level 2:
- The test robot beat the knight in about 15 seconds with the battle axe. If he is too easy: `hp` in `data/enemies.json`, damage in `lily_knight.gd`
- The souls in the Lily Grave are still the first-version sprites of the third chapter
- How hard sneaking is, is a first guess: `sight` per ogre in `build_cave.py` and `build_camp.py`, the speed of noticing in `_watch()` in `ogre.gd`, noise in `stealth.gd`
- Ogres do not walk around obstacles; when they search they can end up behind a fence

The keep:
- The boss fight was won by the test in about 25 seconds with the battle axe, by a robot that uses all its potions. If it is too easy or too hard: `hp` in `data/enemies.json`, damage in `warden.gd`
- The Smith and the three people in the cells are recoloured versions of the first villagers
- On the map picture this place still looks like the old quarry (the owner said the map may stay)

Everything else:
- Ogre animations are made by moving cut-out parts, not hand-drawn. Weakest: the far arm in side view is a darker copy of the near arm
- Level names, villager lines and the weapon name "Mossblade" are my working titles

## Next steps
1. Owner plays level 4 and says what has to change (the King, the films, the palace)
2. Then the volcano chapter, the Ashen Furnace: the last film already shows it
3. At the very end: credits page (Godot and font licences)
