# Website of Ashes of Eternity

Plain HTML, CSS and JavaScript. Nothing to install or build.

The background of every page is painted by the browser with the real tiles and things of the game, around the panels with text, so it fits every screen and language. The pictures of the game throw things out: click them to kick them away. On the road the traveler follows the mouse and beats the ogres he meets.

## Put it online with Cloudflare Pages (free)
1. Push the project to GitHub.
2. Cloudflare: *Workers & Pages*, make a **Pages** project and connect it to the repository.
3. Build command: empty. Build output directory: `Website`. Deploy.

Every push puts the new version online. One file may be at most 25 MiB there; `build_release.py` warns when the game gets bigger. The file `_headers` is only for Cloudflare. A domain of your own goes under *Custom domains*.

**The picture in Discord and other chats** needs the full address: replace `content="assets/share.jpg"` by `content="https://your-address/assets/share.jpg"` in every `.html` file once you know it.

## Or with GitHub Pages
GitHub Pages can only show the top folder of a repository, or a folder called `docs`. This website is in the folder `Website` of a bigger project, so there are two ways:

- **A repository only for the site.** Put everything that is **inside** this folder in it (also `.nojekyll`). Then: Settings > Pages > *Deploy from a branch*, branch `main`, folder `/ (root)`.
- **From this repository, with GitHub Actions.** Then: Settings > Pages > Source: *GitHub Actions*, with a workflow that uploads the folder `Website`.

After a few minutes the site is online. Your own domain goes in the same place, under *Custom domain*.

No file here is bigger than 11 MB.

## Try it on this computer
Double-click `start-local.bat`. The pages also open by double-clicking `index.html`, but then the game itself cannot start.

## Where is what
| Folder or file | What |
|---|---|
| `index.html` `codex.html` `play.html` `community.html` `credits.html` `404.html` | the pages; `community.html` is the Discord page |
| `lang/en.js` | **every text of the site and all lore, in English.** Change it here |
| `lang/nl.js`, `fr`, `de`, `es`, `pt`, `it`, `ru`, `zh`, `ja` | the same texts in the other languages |
| `data/codex.js` | facts of the codex: damage, health, where to find it, which entries are secret |
| `css/style.css` | colours and layout; the colours are at the top |
| `js/world.js` | paints the ground: forest, road, houses, river, battlefield |
| `js/life.js` | what moves: people, ogres, fire, clouds, petals, and the things that fly out |
| `js/` | how the pages work |
| `assets/` | pictures and fonts, made from the files of the game |
| `game/` | the beta in the browser (level 1, up to the first boss) |
| `data/download.js` | the address of the beta for Windows. Empty = no button on the page Play. The `.exe` is too big for Cloudflare, so put it in a *Release* on GitHub and write that address here |

## Change the lore
Open `lang/en.js`, find the line, for example `vargun: ["Vargun, Warden of the Ironfang", "He guards the keep..."]`, change the text between the quotes and save. Do the same in the other languages; a line you delete there appears in English.

## Change the credits
The names are in `credits.html`, the sentences are in `lang/en.js` (lines that start with `m_`). What the people on the road say: `w_1` to `w_5`. The copyright line is at the bottom of every `.html` file.

## A new entry in the codex
Add one line in `data/codex.js` and one line with the same id in `lang/en.js`.

## A new version of the game
In the project folder: `python Tools/website/build_release.py <path to Godot> beta`. It writes the files in `game/` and the beta for Windows (`Builds/Beta`) again. With `main` it only makes the main game; the website stays as it is. New pictures: `python Tools/website/build_site_assets.py`.
Then upload the changed files to GitHub.
