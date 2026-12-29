# Game design summary

Working direction, not final. Only the owner of the project changes names or story.

## Premise
A thousand years ago the previous symbol of Death was killed. Since then nobody can die, but people still age, sicken and suffer. The protagonist crosses five regions to become the new symbol of Death and restore the natural cycle. Death is a necessary part of life and a possible mercy, not simply evil.

## Lore told in the opening scene (from the owner)
A potion of infinite life was found: whoever drinks it does not grow old. Because of the system of death it did not work, until one day a figure killed Death. Since then nobody can die.
The figure is **Dray** (owner, 2026-12-25). Open: why there are still old people (they may have been old already, or never had the potion).

**The prophecy** (owner, told by the Sleeping Knight in the secret place of level 2): every thousand years a new form of Death comes to exist. The old one was struck down a thousand years ago. The knight kept the scythe for whoever would come. He does not say that it is the traveler, only that it may be.

**The old wanderer** (owner, 2026-12-28; the last sentence is my addition, he said yes): he appeared beside the road by the first village a hundred years ago, just like you, with your face, and does not know who he is. He protected the village, went to the volcano, lost against Sylval and sat in the cave with a wound that cannot close. The Sleeping Knight looked at him once and said "not yet": he may have been the first try. Until volcano level 3 nobody says that out loud; there Azrael does.

**Azrael** (owner approved the mix, 2026-12-28; seen for the first time in the film after the Magma Knight): he was always the right hand of Death. When Dray broke Death he was the only one left, and he looks for somebody who can carry the scythe. Every time he puts somebody down beside the road: no name, no memory, and the only face he remembers, the face Death had. That is why the traveler and the old wanderer have the same face. Many of them came further than the old wanderer and failed; they became the **Hollow Wanderers** of the Hollow Crossing. He is not evil, he is sorry, and he fights the traveler so that it does not happen again. Afterwards he kneels and shows the way; at the very end he walks beside the new Death. **Answered (owner, 2026-12-28): he says it himself**, in the cave of the volcano, level 3. He never says who broke Death (that is Dray, much later). He leaves his black cloak behind, and the player can tell the old wanderer.
His look (chosen by the owner, 2026-12-28): a fallen angel, number 4 "My mix" with a **golden** halo: one whole wing, one torn to the bone, silver hair, a cloth over his eyes with light running out from under it, and a greatsword version of the Sword of Death ("very important"). In the game since 0.27.0, redrawn in the pixels of the ogres; the pictures are in `Docs/designs/azrael`, made by `Tools/pixel_kit/azrael_kit.py` and `design_azrael.py`.

**The King of the Volcano** (looks and moves by the owner; the owner wants him serious, no jokes): he sits on the mountain to keep it down; when he stands up, it stands up too. Every sword raised against him melts, so he fights with his fists. One night he was angry that he could not die, and a village burned; he still hears them. When he falls, the mountain sleeps and his hands are cold for the first time.

**The old Death** (0.31.0; the house is the owner's idea, the rest mine, shown to him): before he was Death he was a gardener. He has the face that all the travelers have. The one before him gave him a lantern. He knew the one who killed him from when that one was small ("you cried over a bird once"), had made tea for two, and wrote a letter to whoever would come after him. In the game nobody says that it was Dray. His scythe is with the Sleeping Knight, his lantern stood on the bench in his garden.

**The crossing** (0.28.1, owner): Azrael brings you to his island himself, in a black boat. The ones before you (the Hollow Wanderers) are still there; they have your face.

**Volcano, level 2** (owner, 2026-12-28; second round of designs in `Docs/designs/volcano_level2`, approved, in the game since 0.26.0): no quest. (1) The ruins: find the key of the volcano. (2) Inside the volcano: the Magma Knight, "the most beautiful boss fight so far". Halfway there is a film: his cape catches fire and becomes **wings** (owner wants wings in the second half); he flies then. After the fight a film: the volcano breaks out and we see Azrael for the first time; he looks over from his island and sees that there is another one trying. (3) Behind the door of the arena a cave system: the lava only follows you, **no streams and no special armor** (owner), and you come out of the cave at the point on the world map. Then the "Level 2 complete" screen (owner), and on to the first place of level 3. Only enemies the game already has. **After the eruption the island is damaged** (owner): one house of the burnt village is destroyed (the House of Paper Stars) and big glowing rocks lie everywhere, never on the road. **Who he is** (owner): the right hand of the King of the volcano island. He stands there to stop pests like the player from ever getting near his King. Mine: the King told him to be careful with the mountain, and when he stops being careful it breaks open; in the ruin of the house you find one paper star with 999 on it.

**Wounds** (mine, approved): small wounds close and potions help you as always. A wound that should have ended somebody stays open forever; only the golden water closes it.

**Volcano, level 3 "Peace"** (owner, 2026-12-28): no fight at all. (1) A road; people are shut in by stones after the eruption, you destroy the stones. (2) A straight road with a cave on the left: Azrael tells you who you are and that he is ready for the day you come to him, then you walk on and the level is done. You get his cloak, black like Death. "This is a boring level, but it is needed for the lore."

## Rules that must hold
- Every level has a quest from somebody in need; the gate opens after you report back. In the infiltration level (2) nobody has to be visited again.
- Armor sets are looks only and are hidden as easter eggs, the first one in the Old Ruins.
- Houses can be entered and share one standard room, like in Pokemon.
- Level 1 is not a dungeon. Outdoor chapters get outdoor levels.
- **One chapter at a time.** Ironfang first.
- Every enemy needs its own moves. No two should feel alike.
- Levels are open: several things to do, but always one clear main path.
- In a story level only what is needed is on screen. Test keys stay in the test room.
- Weapons are found in the chapter they belong to.
- High-class weapons have a skill that costs mana. Only one mana skill at a time.
- **The game feels dark and sad** (owner, level 3). Many people are tired and want it to end; at the end a lot of them ask for Death. They say it quietly, and nobody ever names a way to do it. That is what the traveler is walking toward.
- Weather belongs to a place: chosen on entering, never changes in the middle, mostly sunny (owner).
- Vargun, Morr and King Gorath are the only ogres who speak so far. Gorath drank the potion first, and his people after him; he asks the traveler for an end, does not get it, and lets him promise to come back. The Sleeping Knight, a servant of the land of death, speaks too.
- **Enemies do not die in the main story.** Defeated enemies are *incapacitated*: they kneel or settle on the ground, their light dims, they keep breathing. No corpses, no death animations.
- The player is also only incapacitated.
- The NPC villagers of the Ironfang Dominion are never hostile and cannot be attacked.
- Weapons are separate from the character sprite.

## Structure
Not open world. **A level is three places** (owner, sixth session). The places follow each other without stopping; after the third one: Next level or Save game. Level 1 ends with the first boss, Vargun. No walking on a map between levels. The map (5 islands, own style, not Mario-like: no castle on the way, no discs, no flags) is for looking and for playing earlier levels again. Level 2 is different (owner, seventh session): two rooms and one secret room, played as an infiltration mission. Level 3 has two places and ends with a mini boss (owner). Level 4 is the last level of the ogres: Palace Bridge and Gorath's Palace. Every island has 9 places in 3 levels, and 1 hidden place; the last place is the boss of the island. The City of the Dying appears only after the fifth island.

| # | Region | Boss in the enemy concept art |
|---|---|---|
| 1 | Ironfang Dominion | King Gorath |
| 2 | Ashen Furnace | the King of the volcano (new, no art yet); the Magma Knight is his right hand and the boss of level 2 |
| 3 | Hollow Crossing | Azrael (secret boss of level 1: Vorath, the first star; easter egg after him: The Unclaimed on the Forgotten Landing) |
| 4 | Gilded Expanse / Eternal Island | The Immortal King |
| 5 | Veil of Shadows | no enemy art yet |

After the five regions: the City of the Dying, a short emotional final area.

## Open questions for the owner
1. **Title.** The home-screen concept says "The Last Mercy", the build brief says "Ashes of Eternity". The game uses *Ashes of Eternity*.
2. **Bosses.** The first story text named Solkara (Ashen Furnace), the Ferryman (Hollow Crossing), Aurelian (Gilded Expanse) and the Knight of the Last Dawn (Veil of Shadows). The later enemy list and art use Magma Knight, Azrael and the Immortal King. The game follows the later list.
3. **Region 4 name.** Both "Gilded Expanse" and "Eternal Island" are used. The game shows "Gilded Expanse".
4. **Two Immortal King designs.** One with a golden staff, one with a red sash and plumes. The staff version is the main boss because it is the newer file and has a matching weapon sheet. The other is included as "earlier design".

5. **Final boss (answered 2026-12-25, corrected the same evening).** His name is **Dray** and he is **evil**, not a tragic good man. He was one of the people who drank the golden potion of infinite life. It did not work as long as Death existed, so he wanted to kill Death and broke it. He does not care that others suffer. He feels that the protagonist is turning into the new Death and tries to stop that. He never regrets anything; when he loses he begs and bribes. **Ending (answered 2026-12-25):** Dray was never Death. Death is in the scythe he broke. The protagonist picks it up, it mends, and he becomes Death in the hooded robe of his character sheet; Dray has to go first, although he drank the potion, and the people who could not die can finally sleep.

## Visual direction
Visible, intentional pixel clusters. Soft muted palette. Clean silhouettes. **No outlines:** things stand apart by colour and light, as in Hyper Light Drifter (same as the characters). Shadows are blue-violet, never black. One pixel size everywhere.
