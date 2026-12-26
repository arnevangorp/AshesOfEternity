# Game

The Godot project. Open `project.godot` with **Godot 4.7.2** and press **F5**.

| Folder | What is in it |
|---|---|
| `assets/` | Pictures, sounds, music and fonts |
| `data/` | Weapons, enemies, people, quests and maps as text files. Change numbers and lines here, no code needed |
| `scenes/` | The levels, figures and things you can place |
| `scripts/` | The code (GDScript) |
| `shaders/` | Small picture effects |
| `tests/` | A test that plays the game by itself |

## Useful
- **One level only:** open it in `scenes/world/` and press **F6**.
- **The last boss:** `scenes/world/dray_hall.tscn`, then F6.
- **What people say:** `data/npcs.json`. The final boss is in `data/ending.json`.
- **Make a program:** Project > Export. "Island 1 (browser)" and "Island 1 (Windows)" are the public versions without the other islands and the ending.

The folder `.godot/` is made by the editor and is not in git. The `.import` and `.uid` files next to the pictures and scripts **do** belong in git.

More: [`../Docs/TECHNICAL.md`](../Docs/TECHNICAL.md)
