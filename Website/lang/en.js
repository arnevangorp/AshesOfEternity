// English. This is the main file: change a text here and it changes on the site.
// ui = buttons and headings. codex = one line per entry: id: ["Name", "Text"].
// A text that is missing in another language falls back to the English one.
window.LANG = window.LANG || {};
window.LANG.en = {
  ui: {
    // credits page (m_) and what the people on the road say (w_)
    credits: "Credits", t_credits: "Credits: Ashes of Eternity",
    w_1: "Did we just fall out of the game?", w_2: "Would somebody put my house back?", w_3: "A thousand years of waiting, and now I live on a website.", w_4: "Wait. There are ogres on the internet too?", w_5: "This river was not on my map.",
    m_arne: "Idea, story, direction and concept pictures. He decides what is good, and he plays everything himself.", m_claude: "Programming, pixel art, levels, music, sounds, translations and this website.", m_claude_note: "Claude is an AI made by Anthropic. Arne asked, Claude built, and Arne sent it back until it was right.",
    m_games: "Games it learned from", m_hld: "The soft colours, the big pixels and no black outlines.", m_elden: "The opening scene, told with pictures and few words.", m_poke: "Houses you can walk into.", m_games_note: "Nothing was taken from these games, and their makers have nothing to do with this one. The names belong to their owners.",
    m_tools: "Made with", m_godot: "The engine the game runs on.", m_python: "The tools that drew the pictures and wrote the music.", m_fonts: "Letters", m_ofl: "All four are free to use under the Open Font License. In Jersey 15 the K was redrawn.", m_last: "And thank you for playing.",
    // the Discord page
    d_title: "Thank you for playing the beta", d_text: "The beta stops at the first boss, but the road is much longer. On the Discord you hear it first when something new is ready, and you can say what you think of the game.", d_join: "Join the Discord", d_help: "What helps most", d_1: "Where you got stuck, or what you could not find.", d_2: "Which fight was too hard, or too easy.", d_3: "Mistakes: what happened, where you were and which browser you use. A picture helps.", d_note: "Discord is another website. You need a free account there.", t_discord: "Discord: Ashes of Eternity",

    skip: "Skip to the content", home: "Home", codex: "Codex", play: "Play", language: "Language", menu: "Menu",
    t_home: "Ashes of Eternity: a world where nobody can die", t_codex: "Codex: Ashes of Eternity", t_play: "Play Ashes of Eternity",

    h_line: "Nobody has died for a thousand years. It is not the gift people hoped for.",
    h_play: "Play the beta", h_codex: "Open the codex", h_free: "Free, in your browser, with nothing to install. The beta is the first level, up to the first boss.",

    s_title: "How the world lost its end", s_next: "Next", s_back: "Back",
    s_1: "Long ago, Death walked beside every living soul. A quiet guide, waiting at the end of the road.",
    s_2: "Then people found a golden potion. Whoever drank it would never grow old. But Death still came.",
    s_3: "Until one day, a lone figure raised his blade and struck Death down.",
    s_4: "Now nobody can die. Not the old. Not the sick. Not those in endless pain.",
    s_5: "A thousand years have passed. One traveler sets out to bring mercy back to the world.",

    i_title: "The Ironfang Dominion", i_text: "The first island belongs to the ogres. Nine places, from a small village to the palace of a king who cannot end. Choose a stone on the map.",
    i_more: "Read more in the codex", i_secret: "A hidden place", i_secret_text: "There is one more place on this island. The map does not say how to get there.",

    p_title: "How you play",
    p_1: "You fight from above, in real time. Watch the blow coming, step aside, strike back. Every enemy has moves of its own.",
    p_2: "Nobody can die here, so nobody is killed. Enemies you beat go down on their knees and stay there, breathing.",
    p_3: "You find thirteen more weapons on the way. Some have a skill that costs mana, like vines that burst out of the ground.",
    p_4: "People need you. They are tied up, locked in or buried alive. Set them free and listen to them. They have had a long time to think.",

    p_shot: "The Green Stone Greatsword at work in the Horned Fortress.",

    c_title: "Controls", c_move: "Walk", c_run: "Run", c_strike: "Strike, hold it for a heavy blow", c_skill: "Skill", c_red: "Red potion", c_blue: "Blue potion", c_talk: "Talk, open, take", c_bag: "Weapons and clothes", c_map: "Map", c_menu: "Menu",
    c_or: "or", c_left: "left mouse button", c_right: "right mouse button", c_note: "On an AZERTY keyboard you walk with ZQSD. A gamepad works too.",

    n_title: "Four islands are still under the clouds", n_text: "This is a beta. You play the first level of the first island, up to the first boss. The rest of the road comes later.",
    f_version: "Ashes of Eternity, beta 0.22",

    x_title: "Codex of the Ironfang Dominion", x_search: "Search a weapon, a person, a place", x_groups: "Groups", x_back: "Back to the list",
    x_all: "Everything", x_weapon: "Weapons", x_armor: "Clothes", x_boss: "Bosses", x_enemy: "Enemies", x_person: "People", x_place: "Places", x_lore: "The world",
    x_count: "{n} entries", x_none: "Nothing found for “{q}”. Try a shorter word or another group.",
    x_secret: "A secret", x_secret_text: "This entry gives away something you may want to find yourself.", x_reveal: "Show this entry", x_reveal_all: "Show all secrets",
    x_damage: "Damage", x_speed: "Speed", x_reach: "Reach", x_push: "Push", x_health: "Health", x_skill: "Skill", x_where: "Where", x_from: "Given by", x_start: "You start with it", x_looks: "Only changes how you look",
    k_twice: "Every swing strikes twice", k_heavy: "Breaks a guard", k_quake: "Shakes the ground around it", k_spikes: "Stone spikes, 15 mana", k_vines: "Vines from the ground, 30 mana", k_shoot: "Shoots arrows",
    x_drag: "Drag the map to look around", x_in: "Closer", x_out: "Further away", x_people: "Who you meet here", x_things: "What you find here",

    g_start: "Start the beta", g_win: "Download the beta for Windows", g_loading: "Loading the game", g_waking: "Waking up the world", g_full: "Full screen",
    g_save: "Your progress is saved in this browser. If you clear your browser data, it is gone.", g_lang: "The game itself is in English for now.", g_device: "You need a keyboard or a gamepad. It does not work on a phone yet.", g_esc: "In full screen, P opens the menu. Hold Esc to leave full screen.",
    g_tip1: "Ogres pull back before they strike. That is your moment to step aside.", g_tip2: "Lure a Brute into a wall. The wall does the work for you.", g_tip3: "Hold the strike button to gather strength. The blow is much heavier.", g_tip4: "Look behind the things everybody looks at.", g_tip5: "The map takes you back to every place you know.",
    e_file: "The game cannot start from a folder on your computer. Put the site online, or open it with start-local.bat.", e_webgl: "This browser cannot show the game, because it needs WebGL 2. Try a newer browser, or turn on hardware acceleration in the settings.", e_load: "The game did not load. Check your connection and load this page again.",
    e_404: "This road does not lead anywhere", e_404_text: "The page you are looking for is not here.", e_404_link: "Go to the home page"
  },
  codex: {
    // --- weapons
    sword_basic: ["Traveler's Sword", "The sword you wake up with. There is nothing special about it, and that is its strength. It is quick, it is honest, and it never surprises you at the wrong moment."],
    hand_axes: ["Twin Hand Axes", "One for each hand. They barely scratch, but they never stop scratching. They were lying in the old ruins as if somebody had only put them down for lunch."],
    battle_axe: ["Battle Axe", "A woodcutter's idea of an argument. Slower than a sword, but an ogre remembers it. The village kept it in a chest and hoped nobody would ever need it."],
    mace: ["Spiked Mace", "Short, heavy and rude. It goes straight through the guard of a Palace Ogre. The miners say it was used to knock on doors."],
    stone_maul: ["Stone Maul", "Half a boulder on a stick. No weapon on the island hits harder, and none is slower. Where it lands, everybody standing around feels it."],
    sword_earth: ["Mossblade", "Moss grows on it, however often you wipe it off. Point it at somebody and stone spikes climb out of the earth. The sword seems to think this is normal."],
    greatsword_earth: ["Green Stone Greatsword", "Vargun carried it for two hundred years, and it never once listened to him. For you the ground opens and vines burst out. He gives it to you himself, on his knees, and he is not ashamed of it."],
    war_hammer: ["War Hammer", "Made in the forge of the Horned Fortress to bring down gates. Swing it early, because by the time it arrives the fight has moved on."],
    greatsword: ["Greatsword", "A soldier left it on the field, not far from the giant one that gave the place its name. Wide and heavy, and good against many at once."],
    halberd: ["Stair Guard's Halberd", "Morr held it for a hundred years, next to a chair that was not his. It is meant for whoever guards the stairs, and he is done with stairs."],
    spear: ["Royal Guard's Spear", "The longest arm on the island. It only stings straight ahead, but it does so from a place where most ogres cannot touch you."],
    scythe: ["Reaper's Scythe", "The Sleeping Knight kept it for a thousand years, for whoever would come. It sweeps almost all the way around you. It was never his, he says. He was only holding it for somebody."],
    // --- clothes
    traveler: ["Traveler's Clothes", "The clothes you woke up in. A scarf, worn boots, and pockets with nothing in them."],
    ironfang_armor: ["Ironfang Armor", "An ogre hunter hid it in the old ruins, right behind the thing everybody looks at. His daughter still tells people how clever he thought that was."],
    lily_cloak: ["Cloak of the Lilies", "Pale cloth, a thousand years old, without a single hole. It lay folded in a chest, very neatly, as if somebody meant to come back for it."],
    kings_cloak: ["The King's Cloak", "Gorath wore it for six hundred years at his window. He gives it away, because he is not going to stand there any more. It is warm, and far too heavy."],
    // --- bosses
    vargun: ["Vargun, Warden of the Ironfang", "He guards the keep, and he admires anybody who makes it up his stairs alone. He cuts wide and charges with his shoulder. From half his health on, he calls up vines under your feet. A very good loser."],
    morr: ["Morr, Who Keeps the Chair Warm", "The King told him to sit here for a moment. That was a hundred years ago. The crown is too big for him, so there is a sock in it. He jumps, he whirls and he calls for his guards. Nobody comes."],
    gorath: ["King Gorath, the Unyielding", "They gave him the golden cup first, because the King had to live. So he drank, and his people drank after him. He fights in heavy armor, leaps, splits the floor and roars. He would not mind losing."],
    gorath_burning: ["Gorath, Who Cannot End", "When his armor breaks, the light inside him comes out. Three leaps, pillars of light, fire behind every blow. After the leaps he is out of breath. That is your moment."],
    sleeping_knight: ["The Sleeping Knight", "On the day Death fell, everybody ran. He stayed, because somebody had to look after the lilies. He fights you to find out who you are. He would like to know too."],
    // --- ogres
    ogre_raider: ["Ogre Raider", "Small for an ogre, and fast. He strikes twice, throws himself at you, or throws a stone from where you cannot reach him. Do not chase him. He comes back by himself."],
    ogre_brute: ["Ogre Brute", "He sweeps, pounds the ground and charges like a bull. The charge is his weak spot. Stand in front of a wall, step aside, and the wall does the work for you."],
    ogre_spear: ["Ogre Spearman", "He keeps you at the end of his spear, and throws it when you walk away. The point is dangerous, the side is not. Step beside it and he has nothing left."],
    ogre_palace: ["Palace Ogre", "The King's own guard. He blocks everything from the front and answers with a blow from below. Walk around him, or bring something heavy enough to break his guard."],
    // --- people
    chief: ["Village Chief", "The only one in the village who still makes plans. Bad ones, says the Elder, but still. He waits at the well and asks you to bring down the ogres around his village."],
    elder: ["Elder", "She stopped counting birthdays after the third century, because the cake got ridiculous. Every evening her husband asks her to let him go. Every evening she says: tomorrow, love."],
    runaway: ["Runaway", "She got away from the ogres, and as far as the first bush. Now she hides at the edge of the ruins and sends you to the three who did not get away."],
    grandmother: ["Grandmother", "Tied up in the ruins, she told the biggest ogre exactly what she thought of his mother. Her father hunted ogres here. He left his armor where nobody looks."],
    miller: ["Miller", "The same bread, every day, for six hundred years. Yesterday he put in a raisin, just to feel something. The mill stands still until he is back, and he walks slowly."],
    smith: ["Smith", "The ogres made him forge their armor, even the King's. His daughter sits in a cell of the keep. He stands by the road and tries not to cry too loudly."],
    boatman: ["Boatman", "He pulled at his bars for a year, and all he got was big arms. He had a boat once. If it still floats, you can have it when you need it."],
    weaver: ["Weaver", "She made the banners of the ogres, and made sure they fall down when somebody sneezes. She also wove a shroud for her mother, who wears it as a shawl now."],
    old_miner: ["Old Miner", "When you free him he is nearly through the wall, after a thousand years. His knees gave up six hundred years ago. Nobody told the rest of him."],
    miners_daughter: ["Miner's Daughter", "She once put her ear on the golden door in the cave. It was not empty in there, so she moved her bed. She says the little blue flames only came on when you walked in."],
    sergeant: ["Sergeant of the Lily", "He and his men have been lying on the field for centuries. They cannot get up, and they cannot leave. He still gives orders, very quietly. Mind his legs."],
    captain: ["Old Captain", "He waits by the bridge of the Horned Fortress and looks at you a little longer than the others do. He thinks he knows what you are. He hopes he is right."],
    counting_man: ["Counting Man", "He sits in the King's cells and counts his days. He was at two hundred and nineteen thousand and forty-one when you said hello. Now he has to start again."],
    singer: ["Singer", "She sang when the King laid his queen among the lilies. The queen did not die either, she only stopped answering. The King locked the singer up, so that nobody would hear that song again."],
    bread_woman: ["Bread Woman", "Every morning for three hundred years she has carried bread over the bridge. They do not even need it. But if she stays at home she hears the clock, and she hates that clock."],
    old_servant: ["Old Servant", "He meets you in the hall of the palace. Three chains hold down the way to the King, and he knows where all of them are. He would like you to hurry, politely."],
    // --- places
    level_1: ["The Village", "Straw roofs, a mill and a well, and ogres on the road. The people here are hundreds of years old and still have to water the carrots. You can walk into the houses."],
    level_2: ["The Old Ruins", "Nobody remembers who built this. Three villagers are tied up between the stones, and something is hidden behind the big one."],
    level_3: ["The Warden's Keep", "A torture chamber, a row of cells below it, and at the top a round arena where Vargun is waiting. The big jailer has the key."],
    level_4: ["The Gold Cave", "A wooden fortress, and behind it a cave full of gold that nobody can eat. High grass hides you here. At the end of the cave stands a golden door, and your key does not fit."],
    level_5: ["Last Hearth", "An ogre camp with round huts around a fire. Sneak to the stone hall and take the key of the gate. If they see you, they call the others."],
    level_6: ["Field of the Great Sword", "There was a battle here, and nobody could die of it. The soldiers are still lying where they fell. The ogres bury them alive. Some of them asked for it. Five graves are waiting for you."],
    level_7: ["The Horned Fortress", "A market, a forge, a feast hall, a garden, and at the top a throne with the wrong ogre on it. The key of the cells is in the feast hall."],
    level_8: ["The King's Bridge", "Lamps along the road, so that nobody gets lost, and at the end of it the palace. The royal guard stands at the bridge day and night."],
    palace: ["Gorath's Palace", "The biggest house on the island, and the quietest. Loosen three chains, in the guards' room, the forge and the feast hall, and the way to the throne is open."],
    secret_1: ["The Lily Grave", "Behind the golden door lies a meadow of white lilies. The blue flames have been showing you the way the whole time. Somebody has been standing here for a thousand years."],
    // --- the world
    death: ["Death", "A quiet guide who walked beside every living soul and waited at the end of the road. A thousand years ago Death was struck down. Death was kind. People always leave that out."],
    golden_potion: ["The Golden Potion", "It was found deep below a golden city. Whoever drank it would never grow old. But Death still came, and no potion could change that. Until somebody made sure that Death stopped coming."],
    endless: ["A World without an End", "Nobody can die. But people still get old, sick, tired and hurt. An ogre you beat kneels down and keeps breathing. Many people ask you for something that you cannot give them yet."],
    ogres: ["The Ironfang", "The ogres of this island drank from the golden cup because their King had done it first. One sip, six hundred years ago. Since then they hold on to everything: the road, the gold, the people."],
    traveler_lore: ["The Traveler", "White hair, a scarf and bad boots. Nobody knows where the traveler comes from, and the traveler does not know either. Flames light up nearby. Old soldiers look a little too long."],
    prophecy: ["The Prophecy", "Every thousand years, a new form of Death comes into the world. The old one was struck down a thousand years ago. The Sleeping Knight does not say that it is you. He only asks you to count."],
    // --- the village and the missions after the King (0.18)
    bow_wood: ["Marla's Bow", "She shot her first deer with it, and her last. Now she gives it away, because she never wants to let go of her husband's hand again. It is the only weapon on the island that strikes from far away."],
    star_asleep: ["The Sleeping Star", "A big purple sword, made by Hesta and Nyx out of iron, cold fire and a stone that fell from the sky. Something in it is asleep. It looked at you once, and decided to wait."],
    wanderer_garb: ["The Wanderer's Garb", "A blue mantle, a dark coat and a long bone key on the belt. It hung in his wardrobe for centuries, neatly folded. Nobody knows which door the key belongs to."],
    eternal_sentinel: ["Eternal Sentinel", "Big, white, golden, and it does not talk. It came down in a beam of light for one stone. Twice it hides behind a shield of light until its helpers kneel. After that it gets angry."],
    lost_wisp: ["Lost Wisp", "A little blue flame that used to be somebody. It keeps its distance and spits cold light. Alone it is almost sweet. They are never alone."],
    hollow_wanderer: ["Hollow Wanderer", "He walks without knowing where he was going. He is slow, and he strikes slowly. But he is still going to strike."],
    spectral_guardian: ["Spectral Guardian", "The biggest of the grey ones at the Lily Grave. He charges straight through everything that stands in his way. What he guards, he forgot long ago."],
    paladin_recruit: ["Paladin Recruit", "White armor, very clean shoes. He came down from the clouds with a list of questions. He is quick with his sword, and he has never been to a place with mud."],
    halo_sentinel: ["Halo Sentinel", "A helmet, two shoulders and a ring of light, and nobody inside. It floats at a distance and shoots. Walk toward it, not away."],
    radiant_knight: ["Radiant Knight", "The recruits stand up straight when he walks by. He swings wide and charges with his whole weight. His cape has more holes than he would like to admit."],
    old_man: ["Old Man", "He has been sitting at the well for six hundred years, waiting for his wife. The last thing he said to her was that the soup needed something. The soup was good. He only wanted to say something."],
    marla: ["Marla", "She went after a white deer, one evening six hundred years ago. She thinks she was gone for a night or two. She could always smell his soup from the bridge."],
    old_wanderer: ["The Old Wanderer", "He protected the village and never told anybody his name. One morning he walked up the road, and nobody saw him again. No one remembers his face. Everyone remembers his evening round."],
    innkeeper: ["Innkeeper", "He runs The Last Cup, but there is always another cup. He hears everything, because it is the only thing that still happens to him. If you are stuck, lean over his bar."],
    bram: ["Bram", "He cooks for the ogres. They eat anything, and that is what hurts. Once he made a really good soup, and nobody noticed. In the evening his street smells of fish."],
    wenna: ["Wenna", "The same bees for a thousand years, and she knows all their names. People tell her their troubles, and she tells the bees. Do not look at Margaret."],
    pip: ["Pip", "He is going to be a knight. He has been seven for nine hundred years, and when he is eight, he is leaving. His mother wants the helmet back on pancake days."],
    corvin: ["Corvin", "The gravedigger. No work for a thousand years, but his shovel is clean. He dug one grave for himself, and on Sundays he lies down in it for an hour. He says it is a very good hole."],
    nonna: ["Nonna Grey", "She is knitting a scarf for her husband, who was always cold. It goes once around the house now. If she stops, she starts to think. So she does not stop."],
    emil: ["Emil", "The postman. He walks his round and then he walks it again. You do not open other people's letters, that is his only rule. Somebody writes to Death every week. He keeps those letters warm."],
    fennick: ["Fennick", "The jester. He ran out of jokes in the second century, and nobody noticed. He still announces everybody who walks across the market, very loudly."],
    quill: ["Master Quill", "The tax collector. No house, no field, one sword: with interest you owe him nine hundred and twelve years. He knows it makes no sense. He likes it when the columns add up."],
    vane: ["Doctor Vane", "He has not lost one patient. He has not cured one either. His waiting room has been full since the day it all stopped."],
    osmund: ["Osmund", "He watched the stars until his eyes gave up. Now he sits outside and listens to them. They still die, he says. It sounds like somebody putting down a cup in another room."],
    twins: ["Ada and Ode", "Twins. She talks, and he says what she means. She says he never says what she means. They have been having this conversation for a very long time."],
    maribel: ["Sister Maribel", "She prays for an ending, quietly, because some people do not like that. Every day she brings a fresh lily to the chapel. The old ones she presses in a book. She is on book three hundred."],
    hesta: ["Hesta", "The blacksmith. If it is hot, it works. If it is not hot, hit it. Her grandmother left her a rhyme about a star, and she has been thinking about it for nine hundred years."],
    dov: ["Dov", "He blows glass and sells it at the market. Careful: these are the only things here that still break. That is why people buy them."],
    nyx: ["Nyx", "She sells moths. They only come to things that are nearly over, and they like you. Hesta still owes her a drink from the year three hundred."]
  }
};
