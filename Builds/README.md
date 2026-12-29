# Builds

Finished programs for Windows. They are bigger than 100 MB, so GitHub does not accept them in the project and `.gitignore` leaves them out. On the computer of the maker they are here:

| Folder | What it is |
|---|---|
| `Release/` | **The main game**: everything that is finished. New islands go in here. One file |
| `Beta/` | **The beta**: level 1 up to the first boss (the Warden), then "Thank you for playing the beta". The same as the game on the website. One file |
| `Windows/` | The test version with everything. Keep the `.pck` file next to the `.exe` |
| `FinalBoss/` | Only the fight with the final boss |

**Share a program on GitHub:** make a *Release* on the page of the repository and add the `.exe` there. A file in a release can be up to 2 GB.

**Build it again:** `python Tools/website/build_release.py <path to Godot> main` or `beta`, or in Godot, Project > Export.
