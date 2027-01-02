# Notes on the game

**This document:** facts about *Soul Land: New World* that the site depends on, observed in-game or read
from the game's tables: regions, exploration counts and rules, loot, bosses, quirks of the game's texts.
Each fact says where it comes from, and observations carry their date. **Not here:** how the site models
these facts (`docs/SPEC.md`), how they get into the data (`docs/DATA.md`), and what is still to collect
(`docs/ROADMAP.md` "Waiting on the owner"). **Which document holds what:** README "Documentation".

## Regions

The game has eight regions; the site maps the first seven:

1. Nuoding City Area
2. Suotuo City Area
3. Xing Dou Great Forest
4. Tian Dou City Area
5. Sunset Forest
6. Mixed Area of Xing Dou Forest
7. City of Slaughter
8. Dragon Island

- The first seven follow the same category pattern; Dragon Island has no exploration and is not on the
  site ("Dragon Island" below, SPEC §4.9).
- City of Slaughter also has portals to Hell Road and Hell Arena, areas the player goes to in some quests.
  They are not regions: neither has exploration nor a map. In Hell Arena the game says "The map cannot be
  opened in the current scene.", and in Hell Road its map is blank, with only the player's arrow (owner,
  2026-12-17). The site does not map them (SPEC §4.9).
- Each region is fully separate, linked to the others by portals with loading screens. Going through a
  portal changes nothing in the game: unlike a teleport point, it is not activated and gives no exploration
  value (owner, 2026-11-26).
- The Mixed Area's magic mechanisms build a bridge with the right Blue Silver Grass seed. The bridge goes away
  after 5 minutes (owner, 2026-12-21), and the seed is not used up, so the same mechanism can be used again on
  every visit (owner, 2026-11-26). "Mechanism" is the site's  word: the NPCs have no name in the tables, and
  the game's texts speak of the bridge ("Blue Silver Bridge" in its guide, "The Blue Silver Grass Bridge has
  been opened." on activation) and of a "sealed Blue Silver Grass soul power" that resonates only with the
  right seed.
- Their map images in the game's assets: three are 4096², Nuoding's among them; five are 2048², Suotuo's
  among them.
- The game tables have every region's data and calibration.
- The map images are approximate drawings of the 3D world, not faithful to it (owner, 2026-11-22). Standing
  on the middle of a chimney at (340, 257) in Nuoding, the game's own map draws the player 3 to 4 units from
  the chimney it shows; Nuoding's chests at (566, 777) are south of a fence in 3D, while the map draws them
  inside it. The site places markers as the game's map does (`docs/DATA.md` "Calibration").

## Exploration counts

The counters of the game's exploration UI, per region and category (SPEC §4.2):

| Region | Normal Chest | Decryption Chest | Divine Trial | Divine Mind Crystal | Encounter | Other |
| --- | --- | --- | --- | --- | --- | --- |
| Nuoding City Area | 264 | 16 | 65 layers (10 pillars) | 28 | 5 | 10 (6 teleports, 4 viewpoints) |
| Suotuo City Area | 247 | 12 (2 of them Wolf Thief chests) | 51 layers (10 pillars) | 30 | 9 | 12 (8 teleports, 4 viewpoints) |
| Xing Dou Great Forest | 49 | 7 (all Coffers) | 20 layers (2 pillars) | 5 | 0 | 1 (1 teleport, no viewpoints) |
| Tian Dou City Area | 251 | 14 (2 cooperative, 2 challenge, 10 Coffers) | 45 layers (8 pillars) | 20 | 18 | 16 (11 teleports, 5 viewpoints) |
| Sunset Forest | 201 | 10 (2 cooperative, 2 Pillar of Empty Path, 6 Coffers) | 48 layers (9 pillars) | 20 | 0 (no Encounter counter) | 10 (6 teleports, 4 viewpoints) |
| Mixed Area of Xing Dou Forest | 172 | 9 (2 cooperative, 2 Pillar of Empty Path, 2 Coffers, 3 High-Level Chests) | 12 layers (4 pillars) | 20 | 2 | 14 (8 seeds, 6 teleports, no viewpoints) |
| City of Slaughter | 170 | 10 (3 cooperative, 7 Coffers) | 32 layers (6 pillars) | 15 | 10 | 12 (8 teleports, 4 viewpoints) |

- **Nuoding's entries:** 20 normal-chest sets (sum 264); 16 decryption chests (4 cooperative, 6 Pillar of Empty
  Path, 6 Coffers), each an entry of size 1; 6 crystal sets (sum 28); 5 encounters; 2 "Other" entries (Light
  Up! Teleport 6, Enjoy the Scenery 4). Outside the counters: 150 respawned chests ("Respawned chests").
- **Suotuo** (from the game tables): exploration value cap 3245. Its normal-chest entries add up to 217. The
  other 30 chests (14 in the south-west, 16 in the south-east) belong to NoteIds 1109 and 1110, which have no
  entry and no name in the game tables. Checked on a 247/247 character: every entry complete, 217/217. The
  site puts them in entries of its own (SPEC §4.3).
- **Xing Dou Great Forest** (from the game tables; the counters checked in-game by the owner on 2026-11-22):
  exploration value cap 565, every point in the north-west corner, the only part of the map image not under
  fog (the region is the forest's outskirts). 7 normal-chest sets (sum 49), 7 Coffers, 1 crystal set, 1
  teleport entry, no encounters.
- **Tian Dou City Area** (from the game tables; the counters and milestones match the owner's screenshot of the
  exploration panel, 2026-11-22): exploration value cap 3975. 10 of its 18 encounters are started by a task or
  an item, so the tables give them no position. It also has 16 lore books.
- **Tian Dou's naming errors** (owner, in-game, 2026-11-22). Its decryption chests put the place before the
  kind ("Moon Pavilion Cooperative Chest One"). Two of the four "Cooperative" ones are challenge chests (a
  jumping puzzle with a pillar): Moon Pavilion Cooperative Chest Two and Blue Tyrant Academy Cooperative
  Chest, which also needs the Grappling Hook to jump between the platforms. Tang Sect Chest Three's entry says
  Xuanyu Hand, but its second chest needs none.
- **Sunset Forest** (from the game tables, scene 23; the counters and milestones match the owner's screenshot
  of the exploration panel, 2026-11-23): exploration value cap 2085. 14 normal-chest sets (sum 201), 3 crystal
  sets, 6 puzzle trials of 3 layers and 3 combat trials of 10. Its exploration panel has no Encounter counter.
  Its two co-op entries share one name, "Cooperative Chest" (one in the Ancient Battlefield, one in the
  Geothermal Cavern); only the description tells them apart. Its Disguised Chests are inside things the
  player breaks to reveal the chest, like the `hidden` ones elsewhere (owner, in-game, 2026-11-23).
- **Mixed Area of Xing Dou Forest** (from the game tables, scene 8; the counters and milestones match the
  owner's screenshot of the exploration panel, 2026-12-08): exploration value cap 1635. 14 normal-chest sets
  (sum 172), 2 crystal sets, 4 puzzle trials of 3 layers, 2 encounters, and the seeds in the "Other" counter.
  Owner, in-game, 2026-12-08:
  - Its jumping mushrooms throw the player only about 2 m up, unlike those of every other region, unless the
    player uses Wind Chime Feather (the entry descriptions say "Wind Bell Feathers"). That skill, and Lizard
    Skeleton Fire, which lights the Mist Forest's lamps for good, come from the encounter "Wind Feather,
    Vulture Fire", started by a main story quest of level 60. So part of the region, 2 of the 8 seeds among
    it, is out of reach before level 60.
  - Its 3 High-Level Chests each open after a puzzle of their place: a Blue Silver Bridge built with the
    seeds, the Mushroom Forest's mushrooms with Wind Chime Feather, and a lamp of the Mist Forest lit with
    Lizard Skeleton Fire, which makes the chest appear.
  - It has the first frost seals seen: Xuanyu Hand chests in an icy mist with snowflakes forming around it.
    The entry descriptions do not name them; Xuanyu Hand opens them at the level that opens fire seals.
  - Each seed's number is its `[Location N]` in the Answer, and each of the 8 magic mechanisms takes one
    seed (the owner, partly from a video, 2026-12-08; the tables link neither).
  - The encounter "The Blue Silver Emperor's Gift" starts when the player picks up any seed, and is complete
    when the chest at (241, 376) is opened. The chest stays sealed until all 8 seeds are collected.
- **City of Slaughter** (from the game tables, scene 84; the counters and milestones match the owner's
  screenshot of the exploration panel, 2026-12-17): exploration value cap 2590. 15 normal-chest sets (sum
  170), 1 crystal set, 4 puzzle trials of 3 layers and 2 combat trials of 10. Its 3 cooperative chests are for
  4 players. 4 of its 10 encounters are started by a kill count, an item or a task, so the tables give them no
  position; the owner gave their places and triggers (2026-12-17). It also has 8 lore books.
  - Killing Intent is the region's own mechanic (the owner, 2026-12-20). In some places it rises every
    second and raises the damage of the player's hits; at 100 the player can use no skill and loses health
    until death. Herbs found in those places take away 30, and so do stone statues, which work only with at
    least 30.
  - Each statue breaks the seal of a chest nearby: the 9 chests of "Killing Intent Guard Chest". They are
    `BoxType` 8, the type of chests guarded by monsters, but no monster guards them, so their tag is
    `killing_intent`, not `guarded`.

## Cooperative chests

- Pads on the floor near the chest unlock it while a player stands on each, so it takes one player per pad and
  one more to open it. In Nuoding's Cooperative Chests One and Two (tutorials) the pad is so close that the
  player on it reaches the chest.
- A pad stays active for a while after the player leaves it, so fewer players can manage by running and dashing
  between the pads and the chest (owner, in-game). The first number of `operation_npc.UnactivateCondParams` is
  that time in seconds: 0 in Nuoding and Sunset Forest, 40 in the Suotuo chest at (402, 128), and 3 in all the
  others. Measured on the owner's video of Tian Dou's (193, 589), a 3 (2027-01-02, two runs): the glow starts
  to fade about half a second after the player leaves and is cut off 3 seconds later, and the chest's seal is
  back 4 to 4.3 seconds after the player left.
- The glow does not tell how long the Suotuo pads last. In the owner's video of one (2027-01-02) it has shrunk
  to nothing about 27 seconds after the player leaves, which fits the same effect at a quarter of its speed
  (`SpecialUnactivateEffect` `90191,0.25`, only on these pads). By the table the pad still counts until 40
  seconds; that was not seen in-game, since the chest's seal only reacts to its three pads together.
- The Suotuo pads last that long because they are far apart in a field of tall wheat, hard to see unless the
  camera looks down from above (owner, in-game).

- Nuoding's Cooperative Chest Four has no pads and no seal: one player walks up the cliff and opens it (owner,
  in-game, 2027-01-02).
- **Pads that raise platforms:** two of Nuoding's challenge chests use pads in another way. While a player stands
  on one, platforms appear for the others, and they vanish at once when the player leaves; a second pad at the
  top lets the one left behind come up. They are Pillar of Empty Path I, with pads at (282, 263) and (248, 213),
  and Pillar of Empty Path V, with pads at (351, 399) and (333, 401). Both can be done alone by jumping up the
  rock wall; V can also be reached by jumping down from the Flower Sea, which skips its pillar too (owner,
  in-game, 2027-01-02).

## Chests outside the counters

Some chests (`TreasureBox` NPCs in `scene_static_npc`) are not in `scene_explore`, so no exploration counter,
exploration value or entry counts them, and `game_data.py` never sees them. Found by listing, per scene, the
`TreasureBox` NPCs missing from `scene_explore` (2026-11-27). The site shows none of them, since none counts
for exploration.

| Region | NPC | Position | What it is |
| --- | --- | --- | --- |
| Nuoding City Area | `Adventurebox_09` | (507, 830) | the story's first chest, which the player must open; it gives the first green torso equipment. It counts for the achievements of chests opened |
| Suotuo City Area | `st_luolu097` | (555, 132) | a normal chest that spawns on some characters only |
| Suotuo City Area | `Adventurebox_05` to `_07` | about (457, 68) | not there |
| Suotuo City Area | `Adventurebox_08` | (664, 171) | not there; it is in `sub_task` |
| Tian Dou City Area | `tasknpc_11080090_box_01` | (450, 651) | not there; a task's, by its name |
| Sunset Forest | `lrsl_luolu137` to `140` | (556, 492), (614, 424), (781, 425), (572, 513) | normal chests, always there |
| Mixed Area of Xing Dou Forest | `xdzq_box116` | (241, 376) | the goal of the encounter "The Blue Silver Emperor's Gift": sealed until all 8 seeds are collected, and opening it completes the encounter |

- What each one is comes from the owner, in-game (Suotuo's on 2026-11-24, the rest by 2026-12-01). Opening
  any of them changes no counter and no exploration value.
- **Suotuo's `st_luolu097`:** every normal chest from `st_luolu090` to `st_luolu125` is in `scene_explore`
  except this one, and its rows in `box_npc`, `nofight_npc`, `interactive_npc` and `magic_pupil_npc` match
  its neighbours' (`st_luolu120` is `suotuo-0313`). Where it has not spawned and has not been opened, the
  Purple Demon Eye shows a chest for a split second before the mark goes away. What decides whether it spawns
  is not in the client tables.
- **Sunset Forest's four** are the last of its normal-chest series (`lrsl_luolu001` to `140`; the first 136
  are in `scene_explore`). The Purple Demon Eye shows them like any other chest, and their loot is the most
  basic of any chest (owner, in-game).
- Sea God Island, which the site does not plan, has three more, all of tasks (`tasknpc_<task>_box`).

## Respawned chests

Nuoding only; how the site shows them is in SPEC §4.5.

- After every normal chest of the region is open, 150 chests appear a single time, all invisible (seen only
  with the Purple Demon Eye), with better loot. The game lists them in no entry and has no counter for them,
  and they give no exploration value.
- 119 stand where a normal chest stood and 31 at new places; the owner checked all 31 in-game (2026-11-21).
- In the tables: `box_npc.BoxType` 23 (`ActivityTreasureBox`), listed in `activity_explore_value`, and Type 2
  in `magic_pupil_npc` (needs the Purple Demon Eye). What makes them appear, and their loot, are not there.
- The game groups them as `normal_A`, `normal_B`, `good_A`, `good_B` and `good_C` (50, 50, 21, 21 and 8
  chests). Normal and good are two chest models. In the tables the letters differ only in position, but the
  loot differs by letter ("Loot observed in-game").

## Exploration value

From the game's rules popup: EN "Area Exploration", PT "Exploração da Área", ZH 区域探索. The points are EN
"exploration points" or "exploration value", PT "valor de exploração", ZH 探索值. The last three columns are
the popup's own wording for each item; its "essences" are the Divine Mind Crystals and its "scenic spots" the
viewpoints.

| Item | Points | EN | PT | ZH |
| --- | --- | --- | --- | --- |
| Chest (any) | +5 each | Opening treasure chests | Abrir baús de tesouro | 开启宝箱 |
| Teleport point | +35 each | Activating Teleport Points | Ativar Pontos de Teletransporte | 激活传送点 |
| Viewpoint | +35 each | Activating scenic spots | Ativar pontos panorâmicos | 激活观景点 |
| Divine Mind Crystal | +10 each | Collecting essences | Coletar essências | 收集精粹 |
| Divine Trial | +10 per layer | Completing divine trials (each layer counts as 1 trial in multi-layer challenges) | Concluir Provações Divinas (em desafios com várias camadas, cada camada conta como 1 provação) | 完成神意试炼（多层挑战时，每层算作1个试炼） |
| Encounter | +80 each | Completing encounters | Concluir encontros | 完成奇遇 |

- Seeds are not in the list, but count +5 each: their `ExploreValue` in `scene_explore` is 5, and the Mixed
  Area's cap of 1635 is its other objects' 1595 plus 8 seeds at 5. Checked in-game: picking up one seed
  took the value from 210 to 215 (owner, 2026-12-08).
- Nuoding totals 3080 exactly; Xing Dou Great Forest 565 (56 chests, 20 layers, 5 crystals, 1 teleport);
  Sunset Forest 2085 (211 chests, 48 layers, 20 crystals, 10 teleports and viewpoints); City of Slaughter 2590
  (180 chests, 32 layers, 15 crystals, 10 encounters, 12 teleports and viewpoints).
- Reward milestones: 250, 500, 1000, 1500, 2000 and 2500 (Nuoding, Suotuo and Tian Dou); 150, 300, 400, 500
  and 550 (Xing Dou Great Forest, seen in-game on 2026-11-22); 150, 300, 600, 900, 1200 and 1500 (Sunset
  Forest, seen in-game on 2026-11-23, and City of Slaughter, on 2026-12-17); 75, 150, 300, 600, 900 and 1200
  (Mixed Area). In the tables they are `scene_explore_reward`; the `Push` column of `scene_explore_control`
  lists other values in Xing Dou Great Forest and the Mixed Area (150 to 1500 in both).

## Loot observed in-game

How the site will model loot: SPEC §4.8 (not implemented yet). What the owner saw:

- **Normal chests:** one table for all, plus a fixed number of blue gems by the chest's look: 2 for the common
  one, 5 for the intermediate, 10 for the most elaborate.
- **Decryption chests:** each its own table, even when two give the same.
- **Respawned chests** ("Respawned chests"): one table per game group. A sample of 5 chests per group, on 2026-11-21;
  the ranges are what came out, not the game's limits:

| Group | The same in all 5 | Varies |
| --- | --- | --- |
| `good_A` | 6 Blue Crystal, 20 Fine Gold Fragments, 20 Hidden Weapon Polishing Stone, 500000 Silver Soul Coin, 1 Summon Voucher | Orange Soul Essence Shard 5–10 |
| `good_B` | 6 Blue Crystal, 1 Recruitment Crystal | Fading Soul Essence 3–4, Gold Obsidian Shard 6–10, Life Essence 10–14, Soul Crystal Shards 3–5 |
| `normal_A` | 3 Blue Crystal, 100000 Silver Soul Coin | Earth Breath 2–4, Life Essence 2–3, White Stone Residue 10 or 14, one item (Electric Crystal or Bursting Fungus Umbrella seen) |
| `normal_B` | 3 Blue Crystal, 100000 Silver Soul Coin | Earth Breath 3–5, Footprint Dust 10–17, Shimmering Crystal 1–2, one Spirit Crystal (Stalwart, Shackles, Overlord, Swift Wind seen) |
| `good_C` | 100000 Silver Soul Coin | everything else, see below |

Each `good_C` chest was a `normal_A` or a `normal_B` chest without its 3 Blue Crystal, plus one big bonus:
60 Blue Crystal, 10 Recruitment Crystal, 60 Life Essence (next to the base's 3, checked by the owner), 30 Soul
Crystal Shards or 30 Fading Soul Essence. Both kinds were in the same area, so the base looks like a draw,
not the place. One of them had a Hallucinogenic Fungus Umbrella, so the `normal_A` pick has at least three
options.

**Open, to settle when loot is implemented** (by opening more chests in-game, or from the tables if the loot
turns out to be there after all):

- which normal chest (entry or marker) has which gem look, and `nuoding-0105`'s;
- whether "Blue Crystal" is the blue gem of the normal chests (3 in the respawned normal ones, 6 in
  `good_A` and `good_B`, which fits a fixed amount per kind);
- whether `normal_A` and `normal_B` differ by the letter or by the area (all 5 `normal_A` sampled were in the
  north, all 5 `normal_B` in the south-east);
- the full option lists of each pick (the `normal_A` item, the Spirit Crystal, the `good_C` base and bonus),
  the real ranges and the weights;
- the class equipment's level cut-offs (low priority).

## Christmas event (2026)

A time-limited event, "Christmas Treasure Hunt" (圣诞寻宝, activity 92059, opened by `func` 2108). The site
does not show it. Snow Dolls in Suotuo and 12 NPCs give items; none counts for exploration. Read from the
tables and checked in-game by the owner on 2026-12-25.

- **Snow Dolls** (NPC `tasknpc_blessingbag_05`, EN "Snow Doll", ZH 庆典礼盒, script `NewYearBlessNpc`): the
  event's text says many appear around Suotuo City Area. They are not in `scene_static_npc`. Their possible
  places are `scene_static_position` ids `60000020001` to `60000020050` (scene 6, numbered 1 to 50): 26 in the
  city, 24 elsewhere in the region. No client table refers to those ids, so the server picks the places. On
  2026-12-25 the owner checked all 50: only 10 had a Snow Doll, all in the city, and they matched the tables
  exactly. The rest are also good hiding places, such as behind houses or under trees.

  | # | Position | # | Position |
  | --- | --- | --- | --- |
  | 1 | (388, 437) | 14 | (341, 453) |
  | 2 | (403, 417) | 15 | (270, 439) |
  | 4 | (444, 363) | 17 | (269, 369) |
  | 6 | (370, 362) | 20 | (354, 314) |
  | 13 | (482, 424) | 22 | (410, 313) |

  Open: whether the 10 places are fixed for the event, or change by day, server line or after being
  collected. The tables do not say how many appear.
- **NPCs that give items:** `newyear_blessingnpc_list`, rows of activity 92059, each with drop `126000096`.
  The list has exactly the 12 NPCs the owner found giving items in-game. The rows of earlier events of the
  same kind have up to 51 NPCs, including all 25 Celebrities. Drop `126000096` gives 1 Sanpao Coin plus one
  of White Stone Residue, Earth Breath (4400 each), Life Essence (1000) or Orange Soul Essence (200), weights
  out of 10000; quantities are not in the drop table.

  | NPC | Region | Position | Id |
  | --- | --- | --- | --- |
  | Tang San | Suotuo | (482, 340) | `famous_106906` |
  | Xiao Wu | Suotuo | (498, 404) | `famous_106907` |
  | Dai Mubai | Suotuo | (280, 394) | `famous_106901` |
  | Ma Hongjun | Suotuo | (292, 343) | `famous_106905` |
  | Ning Rongrong | Suotuo | (294, 445) | `famous_106902` |
  | Oscar | Suotuo | (412, 325) | `famous_106904` |
  | Zhu Zhuqing | Suotuo | (299, 360) | `famous_106903` |
  | Yu Xiaogang | Suotuo | (430, 329) | `npc_10600301` |
  | Frander | Suotuo | (269, 352) | `npc_10601001` |
  | Liu Erlong | Tian Dou | (264, 750) | `famous_106002` |
  | Zhao Wuji | Tian Dou | (596, 518) | `famous_106006` |
  | Dugu Bo | Tian Dou | (968, 915) | `famous_106003` |

  Yu Xiaogang and Frander give items as the plain Suotuo NPCs above. Their Celebrity NPCs are other NPCs, in
  Tian Dou: `famous_106908` at (594, 517) and `famous_106001` at (592, 517). The Celebrities screen leads to
  those, and they are not in the list. The owner saw that Yu Xiaogang's gives nothing.

## Dragon Island

Why the site leaves it out (owner, 2026-11-26):

- It has no exploration: clicking the region's name on the game's map opens no exploration panel, as it does
  in the other regions, and there are no chests, crystals or anything else to collect.
- Its map shows a whirlpool portal to Tian Dou City Area, a teleport point next to it at Silent Beach (Safe
  Zone), active from the start, and the bosses.
- The bosses respawn 90 minutes after they die. The game's Dragon Island screen lists them with their status,
  who holds the reward and a "Go" button, and the first item of a boss's rewards lists the soul rings it can
  give, so players do not open the map to find them.
- Ancient Tooth Peak, in the centre, is an arena used once so far, in an event with a world boss that
  appeared every two hours.

## The game's texts

- The official English is inconsistent (Norton/Nuoding, Fugold/Floating Gold, Sunset Forest/Radiant Light
  Forest). The official PT is translated from Chinese and does not match the English names. How the site
  handles that: SPEC §5.
- The game's UI is laid out for Chinese and cuts off some translated strings: a few in English (added for the
  global release, and apparently reviewed), many in Portuguese (seen: "Rec.", "Adicionar", the trial window's
  "Mecânica de"). Do not take a cut-off string as the full official text (owner, 2026-11-21).
- The trial window's terms, and the site's wording for them: SPEC §4.6.
- Dragon Island has two map names in the tables, `MapName47` (combat zone) and `MapName50` (safe zone):
  "Dragon Island" and "Dragon Island (Safe Zone)" in English, "Ilha do Dragão (Zona de Combate)" and "(Zona
  Segura)" in Portuguese, 龙牙岛（战斗区） and （安全区） in Chinese. The game's own portal text names the island
  alone ("Go to Dragon Island", "Vá até a Ilha do Dragão.", 前往龙牙岛; `npc_door_longyadao1`), and so does
  the site's `map.dragon-island`.
- Hell Arena has two Portuguese names in the tables: "Arena de Matança Infernal" as a map (`MapName12`) and
  "Arena Infernal" on its portal (`Name_door_100081_1`). The site's `map.hell-arena` uses the map's name.
- City of Slaughter's two "Golden House" encounters are one series with two English names: "The Golden House
  in the Diary - One" and "Gold room in the diary · Two" (the Portuguese and Chinese names match: "A Casa
  Dourada no Diário · Um/Dois", 日记里的黄金屋·一/二). The site keeps both official names (owner, 2026-12-17),
  and the second's id, `the-golden-house-in-the-diary-2`, pairs with the first's.
- City of Slaughter's Killing Intent has two Chinese names (the owner, 2026-12-20). The gauge on screen says
  杀气, and so does the site's `tag.killing_intent`; the entry (杀意守护宝箱) and the statue's texts say 杀意.
  English and Portuguese have one name each: Killing Intent, Intenção Assassina. The statue's texts:
  - 石像似乎只会对大量的杀意产生回应,或许我该想办法提升杀意
  - 石像吸收杀意后短暂恢复了昔日的光彩,宝箱上封印的力量也随之解除了
- A puzzle trial is named after its kind of puzzle, so one map can have two trials with the same name
  (owner, 2026-11-23). Every "Trial of Wisdom: Path of No Regrets" is crossing every square without
  stepping on one twice; every "Trial of Wisdom: Reversing the Chessboard" is a Lights Out puzzle.
- The game's English says "hidden" for two kinds of chest that the Chinese and the site keep apart: 遮蔽
  (inside a box, a bush or under a rock; the site's `hidden`) and 隐形 (invisible until the Purple Demon Eye
  shows it; the site's `purple_demon_eye`). SPEC §4.4 has the tags.
- The Mixed Area's two skills, `SkillNameskill0919_lv0` and `SkillNameskill0920_lv0`, are "Wind Chime
  Feather" and "Lizard Skeleton Fire" in the skill table; the game's other texts say "Wind Bell Feather(s)"
  and "the fire of Lizard Corpse". The site's tags use the skill names (SPEC §4.3).
- An exploration entry with no name in the tables shows its object's own name in the list: every encounter,
  and Xing Dou Great Forest's teleport entry, "Teleport Point of Xing Dou Forest Outskirts" (owner,
  2026-11-22). Entries that have a name, size 1 included (the decryption chests), show it.
