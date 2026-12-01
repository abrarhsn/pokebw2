# Blank canvas: every zone, with travel kept

Status: ready-for-human

Built on 2026-12-01, with the code review's fixes. Tickets 03 and 06 are resolved; the emulator checks of the other
fifteen are left for the user, and ticket 17's comments list them all.

Agreed with the user on 2026-11-30, in a grilling session. It extends `.scratch/blank-canvas/`, which made Stage 1,
Aspertia, a blank canvas, to every zone of the game. Terms are those of `GLOSSARY.md`, which the user asked to leave
unchanged: where this spec needs all the zones together it says "every zone", and it uses **Blank canvas** for a zone
whose vanilla content is out of play, as `docs/stages.md` already does zone by zone.

## Problem Statement

Only Aspertia's twelve zones are free of vanilla content. Past the gate, Route 19 and the other 603 zones still hold
the whole vanilla game: its NPCs, signs, items, triggers, cutscenes, trainers and wild Pokémon. Three guards block the
gate so that the player never meets any of it, which also means that neither the user nor an agent can walk into any
other zone to plan or build a stage there. Every later stage would have to be emptied one at a time before work on it
could start, and until then a stage under construction borders vanilla zones on every side.

## Solution

Every zone of the game is a blank canvas. The player walks a Unova with nobody in it: no vanilla NPC, sign, item,
trigger, cutscene, trainer or wild Pokémon anywhere, in any building, route or cave. Nothing blocks the way between
places, so the three guards in Aspertia's gate are gone too.

What still works is what a person needs to get around and stay alive:

- Each Pokémon Center's nurse heals, and its PC works.
- Travel works everywhere and is free: the ferries, the cargo plane, the boats to the islands, lifts, elevators, warp
  pads, the gyms' rides and switches, quicksand and mine carts. Only the NPCs that run a way of travelling are kept,
  and they ask one neutral question with no story condition, no price and no time of day.
- Strength boulders are where vanilla put them, so the holes they fill can be crossed.
- The player can Fly to every destination from the first step, and can Surf, climb waterfalls, Dive and push boulders.

No place a player would call a place is out of reach. From there, Gauntlet's stages are built one at a time into zones
that are already clean.

## User Stories

The player:

1. As a player, I want no vanilla character anywhere in the game, so that nothing of the old story reaches me in any
   zone.
2. As a player, I want no vanilla cutscene to start wherever I walk, so that I keep control everywhere.
3. As a player, I want no sign, item ball or hidden item left in any zone, so that everything I find later was placed
   by Gauntlet.
4. As a player, I want no vanilla trainer to challenge me, so that every battle is one Gauntlet designed.
5. As a player, I want no wild Pokémon in grass, caves, water or when fishing, so that walking a route starts no
   vanilla battle.
6. As a player, I want Aspertia's gate open, so that I can walk on to Route 19.
7. As a player, I want no guard, roadblock or story event to stop me between any two places, so that the whole region
   is open.
8. As a player, I want every Pokémon Center's nurse to heal my party, so that I can recover in any city.
9. As a player, I want the nurses at the Pokémon League and on Victory Road to heal too, so that every healing
   counter in the game works the same.
10. As a player, I want every Pokémon Center's PC to work, so that I can change my team in any city.
11. As a player, I want the nurse to be there when I white out to a Pokémon Center, so that the healing scene plays.
12. As a player, I want the ferry between Virbank City and Castelia City to run both ways, so that I can cross from
    the starting corner to the rest of Unova.
13. As a player, I want the cargo plane between Mistralton City and Lentimas Town to fly both ways, so that the trip
    still exists.
14. As a player, I want the boats to Liberty Garden and Unity Tower to run both ways, so that I can visit the islands
    and come back.
15. As a player, I want the plane to the Nature Preserve to fly both ways, so that the preserve is reachable.
16. As a player, I want the train to Anville Town to run both ways, so that the town is reachable.
17. As a player, I want to walk from Victory Road into the Pokémon League, so that the League is reachable on foot.
18. As a player, I want the League's statue lift and room pads to work, so that I can reach every room of the League
    and leave it again.
19. As a player, I want building elevators to take me to every floor, so that no floor of a building is cut off.
20. As a player, I want the Plasma Frigate's warp pads and gangplank to work, so that I can cross the ship and leave
    it.
21. As a player, I want Castelia's gym rides to carry me, so that I can cross the gym.
22. As a player, I want Nimbasa's roller coaster to carry me, so that I can cross the gym.
23. As a player, I want Driftveil's gym elevators, Icirrus's gym switches and Opelucid's gym statues to work, so that
    I can reach the far end of each gym.
24. As a player, I want Mistralton's fans and cannon, Driftveil's pads, Chargestone Cave's stones and Humilau's
    platforms to work as they always did, so that those places can be crossed.
25. As a player, I want Relic Castle's quicksand and Clay Tunnel's mine carts to work, so that every room they lead
    to is reachable.
26. As a player, I want to leave Gear Station by the way I came in, so that entering it never traps me. I also want
    to walk into each Hidden Grotto and out again, to reach each of the Underground Ruins' rooms and Nimbasa's
    stadium rooms by using their doorway again, and to climb between the Abyssal Ruins' floors, so that none of
    those rooms is cut off.
27. As a player, I want every way of travelling to be free of story conditions, so that it works from the first
    minute of a new game.
28. As a player, I want no way of travelling to cost money or depend on the time of day, so that it always works.
29. As a player, I want a travel NPC to ask me before taking me somewhere, so that I don't leave by accident.
30. As a player, I want Strength boulders to be where they were, so that I can push them into the holes that block
    Victory Road, N's Castle, the Underground Ruins and Relic Castle.
31. As a player, I want no Cut tree left, so that those paths are simply open.
32. As a player, I want to Fly to every destination from the start, so that I can reach any city at once.
33. As a player, I want to Surf from the start, so that the water routes can be crossed.
34. As a player, I want to climb waterfalls from the start, so that the places above them are reachable.
35. As a player, I want to Dive from the start, so that the Abyssal Ruins are reachable.
36. As a player, I want to push boulders from the start, so that the boulders are of use.
37. As a player, I want the maps to look as they always did, so that Unova is still Unova with nobody home.
38. As a player, I want a room I can enter to be one I can leave, so that no door ends my save.
39. As a player, I want the game never to hang or corrupt itself when I walk somewhere unusual, so that an empty zone
    is safe to explore.
40. As a player, I want to save and continue anywhere, so that a session can be picked up where it stopped.

The stage designer:

41. As the stage designer, I want every zone to have its own empty Gauntlet script file and text bank already, so
    that building a stage starts with writing, not with clearing.
42. As the stage designer, I want every zone's events to list only what Gauntlet kept or placed, so that what stands
    on a map is exactly what the file says.
43. As the stage designer, I want to walk or fly into any zone in the emulator, so that I can look at a place before
    designing its stage.
44. As the stage designer, I want the vanilla scripts, text banks and encounter tables kept in the tree, so that I
    can read how vanilla did something when writing my own.
45. As the stage designer, I want each kept travel script to be a short Gauntlet script, so that I can read and
    change it without untangling story checks.
46. As the stage designer, I want each kept travel line to be a Gauntlet message, so that no vanilla dialogue is
    mixed into a zone's text.
47. As the stage designer, I want a gimmick that draws nothing by itself left in place, so that I can use it later
    without putting it back.
48. As the stage designer, I want a gimmick that shows vanilla content by itself removed, so that a gate's news board
    or Join Avenue's visitors do not appear in an empty zone.
49. As the stage designer, I want the placeholder starting state to stay in one obvious place and stay marked as a
    placeholder, so that the field moves and Fly destinations given now are easy to take away when the real ones are
    designed.
50. As the stage designer, I want Aspertia to stay declared as Stage 1 with its exit named, so that the Memory
    Shard's check still has its door when the stage loop is built.
51. As the stage designer, I want the steps for making a stage a blank canvas to say what is already done for every
    zone, so that the next stage starts from the right step.
52. As the stage designer, I want the places left out of reach listed with the reason, so that I know what each one
    needs when its turn comes.

An agent or developer on the branch:

53. As a developer, I want the build to stop when any zone of the game names a vanilla script file or text bank, so
    that a merge from `main` or a mistake cannot bring vanilla content back unnoticed.
54. As a developer, I want the build to stop when any zone's event runs a script that is neither its own Gauntlet
    script nor an allowed global one, so that one leftover NPC anywhere is caught.
55. As a developer, I want the build to stop when a zone has wild encounters, so that an encounter table cannot come
    back unnoticed.
56. As a developer, I want the build to stop when a place that should be reachable is not, so that "no area out of
    reach" is checked by a tool and not by walking 615 zones.
57. As a developer, I want the zones that are meant to be out of reach written in one list with a reason each, so
    that the reachability check has an explicit exception list and nothing is skipped silently.
58. As a developer, I want one command to make any number of zones blank canvases, keeping what this spec keeps, so
    that the whole game is done by a tool and not by hand.
59. As a developer, I want that command to be safe to run again, so that a zone Gauntlet has already built on is
    never emptied twice.
60. As a developer, I want starting a script that a zone's file does not have to do nothing, so that an empty script
    file can never run garbage.
61. As a developer, I want the engine's code that starts a zone's script by number to find a Gauntlet script at that
    number wherever the mechanism is kept, so that a gym's ride runs what it should.
62. As a developer, I want every global script that kept events run to be on the allowed list with what it is kept
    for, so that the list stays the one place that says which vanilla scripts are still in play.
63. As a developer, I want the corrections to the earlier ticket's findings written down, so that nobody builds on a
    wrong reading of the whiteout's script or the Abyssal Ruins' table.
64. As a developer, I want Gauntlet's C in its own files with thin hooks in the game's, so that merges from `main`
    touch little.

The decompilation's maintainer:

65. As the maintainer, I want the vanilla script files, text banks and encounter tables left byte for byte as they
    are, so that merges from `main` never conflict on them.
66. As the maintainer, I want `main` untouched by this work, so that both ROMs still match there.

## Implementation Decisions

Scope:

- Every one of the game's 615 zones is made a blank canvas, with no exception list. Aspertia's twelve are already
  done; the other 603 follow. Zones that only vanilla scripts led into are emptied like the rest.
- No new stage is declared. Which zones make up each stage, and where its exit is, is decided when that stage is
  designed. Aspertia stays the one declared stage, with the gate's door as its exit.
- Nothing physical marks a stage's edge for now. The three guards leave the gate's events. Their script and message
  stay in the gate's Gauntlet files, as the pattern for the exit's block, which comes back with the Memory Shard's
  check. The stage document changes to say that blocking the exit belongs to the stage loop, not to making a blank
  canvas.
- `GLOSSARY.md` is not changed.

Disconnect, not delete, as before:

- Each zone gets its own Gauntlet script file, map script file and text bank, appended to the lists, and its header
  names them. The vanilla files stay in the tree unchanged.
- Each zone's events are rewritten in place, keeping its warps and what this spec keeps.
- Wild encounters go out of play the same way: each zone's header names no encounter table, and the table files stay
  in the tree unchanged.

What every zone keeps:

- Its maps, unchanged, with the scripts their tiles start (furniture lines, TVs, the PCs), as decided for Stage 1.
- Its warps.
- A nurse, wherever an NPC runs the global nurse script. That is twenty zones: the eighteen Pokémon Centers and the
  ones at the Pokémon League and on Victory Road. The rule is the script, so no list of zones is kept. Each nurse
  keeps her tile and facing, since the whiteout's healing scene finds her by position, and gets id 0.
- Its Strength boulders, where vanilla put them.
- The events that run a way of travelling, in the form given below.

What every zone loses: every other NPC, including mart clerks, every other healer, trainers, item balls and Cut
trees; every sign and hidden item; every trigger and map script that is not part of travelling.

Travel:

- Travel means every way the vanilla game moves the player, between places and through a place. Between places: the
  Virbank and Castelia ferry, the Mistralton and Lentimas cargo plane, the Nature Preserve's plane, the boats to
  Liberty Garden and Unity Tower, the train to Anville Town, the walk from Victory Road into the League, and Gear
  Station's way out. Through a place: lifts, elevators, warp pads, gym rides, switches and statues that scripts drive,
  quicksand and mine carts.
- Each kept way of travelling is written again as a script of its zone's Gauntlet script file, with a message of its
  Gauntlet text bank. It keeps the NPC or the trigger that runs it, one yes or no question in neutral words where an
  NPC is asked, the vanilla boarding or riding animation, and the map change. It drops every story flag, price, item
  requirement, time-of-day condition and line of vanilla dialogue.
- A trip between two zones is two scripts: the departure, and a script of the zone it arrives in that fades the
  screen back in. Both are Gauntlet scripts, and the departure reserves the arrival by its Gauntlet number.
- A way of travelling that is a global script run by an event stays global and goes on the allowed list with what
  it is kept for: the building elevators, the Hidden Grottoes' entrances and the Strength boulders. Their events are
  kept as vanilla has them, and nothing is rewritten. The Anville train is the exception: its global script speaks
  vanilla lines, so it is written again in its two zones' Gauntlet files like the other trips.
- Where the engine starts a zone's script by number for a kept mechanism (Castelia's gym rides, Nimbasa's roller
  coaster), the zone's Gauntlet script file has a Gauntlet script at that number.
- Where a kept mechanism needs its state set when the zone loads, which vanilla did in a map script, a Gauntlet map
  script does only that.
- A kept mechanism starts no battle. Where vanilla tied a trainer battle to a ride or a statue, the Gauntlet script
  does the movement alone.
- Where vanilla picked the room for the player, the rooms come in a fixed order: each use of the doorway leads to
  the next room, and after the last to the first again. That is the Underground Ruins' doorway, which led to one of
  five rooms by a key and the clock, and Nimbasa's two stadium pads, which led to one of three and one of two rooms
  by a daily state. The user chose this over asking the player which room.
- Hidden Grottoes are reachable and empty: the way in and the way out are travel, and the Pokémon and items inside,
  which a script command created, are vanilla content.
- The Plasma Frigate keeps its warp pads only. Its barriers are triggers that push the player back, so with the
  triggers gone nothing blocks, and the barrier switches and the password device are not kept.
- The complete inventory of vanilla scripts that move the player, with what runs each and what it tests, is beside
  this spec (`travel-inventory.md`), and the travel tickets are cut from it.

Not areas of the world, and left out of reach:

- Rooms the game puts the player in for one activity: Battle Subway cars, the PWT arena, Black Tower and White
  Treehollow floors, the Musical's stage, Pokéstar Studios' film sets, the Royal Unova, the Entralink, the Union Room
  and the Hall of Fame.
- Flashback and cutscene rooms, and the 61 unused zones left over from Black and White.
- The lobbies and buildings around those rooms stay walkable.
- These zones are written in one list, each with its reason, which the reachability check reads.

Gimmicks:

- A gimmick stays unless it shows vanilla content by itself. That removes the gates' news board from the seventeen
  gates that still have it, and Join Avenue's two, which spawn shop and visitor NPCs. Before Join Avenue's are
  removed, the one remaining reader of their state outside Join Avenue's own script commands is read, and anything
  found is raised with the user.
- Every other gimmick stays. That settles the open decision on Aspertia City's seasonal models: they stay.
- The four puzzles that work without any script stay as part of the map: Mistralton's fans and cannon, Driftveil's
  pads, Chargestone Cave's stones and Humilau's platforms.
- Castelia's gym rides and Nimbasa's roller coaster stay, since they are travel, with Gauntlet scripts at the numbers
  they start.
- Caitlin's room keeps its gimmick, which hides an NPC that no longer exists when the room loads. The gimmick is
  guarded so that a missing actor is skipped.

The engine:

- Starting a zone's script by a number its file does not have runs nothing. Today nothing checks, and the script
  system jumps to whatever bytes follow. The check is a small Gauntlet function, in Gauntlet's own file, called from
  the one place where the script system finds a script's entry.
- The script packer rejects an entry whose encoding could be mistaken for the end of a file's entry table, so that
  the check can rely on that mark.
- No other engine change is planned. Field moves need only a party Pokémon that knows the move, and their prompts
  are global scripts the engine starts.

The placeholder starting state, in the new-game setup script, marked as a placeholder like the starters:

- The three starters between them know Fly, Surf, Waterfall, Strength and Dive.
- All 24 Fly destinations are unlocked. The engine unlocks 18 of them on arrival; the other six were only ever
  unlocked by scripts. Setting each destination's arrival flag was chosen over the engine's mode that makes all 85
  places of the town map flyable, routes and dungeons included.
- Fly is the vanilla town-map Fly until the free-flight rework replaces it.

The tools:

- The disconnect command also sets a zone's encounters to none, and keeps every event that runs a global script
  the allowed list marks as kept: the nurse, who gets id 0, the Strength boulders, which keep their ids because a
  boulder's saved position is found by its zone and id, the elevators and the grottoes' entrances. It still leaves
  alone a zone that is already disconnected.
- The stage check gains rules that hold for every zone of the game, in a stage or not: the header names the zone's
  Gauntlet script file and text bank, every event runs a script of that file or an allowed global script, and the
  header names no encounter table. The rules about warps and the exit stay for declared stages only.
- A reachability check is added beside it and run by the build. It builds the graph of zones from warps, map
  borders, the map changes in Gauntlet's scripts and the Fly destinations, and fails when a zone that is not on the
  out-of-reach list cannot be reached from where a new game starts. It works on zones, not on tiles, so it can
  overstate what is reachable; the tile-level flood fill stays a tool for a stage's own border check.

Left as they are, since each belongs to a stage that will be rebuilt:

- The Plasma Frigate can be boarded from four places where no ship is drawn, because its boarding warps are plain
  events.
- Victory Road's nine badge gates are drawn closed and can be walked through.
- Route 10 stays closed by its collision, and the Day Care's door stays closed by the no EXP work.

## Testing Decisions

A good test here checks what the player or the designer can observe: that a zone with a leftover vanilla NPC is
rejected, that a place is reachable, that a nurse is still there after the command runs. It does not check how files
are arranged or which function was called.

- **The stage check, automated.** Tested as it is today, on small made-up trees: one that passes, and one for each
  new way of failing (a zone outside any stage with a vanilla script file, with a vanilla text bank, with an event
  running a vanilla script, with an encounter table). The real tree is checked by every build.
- **The disconnect command, automated.** Tested as it is today, on a made-up tree: a zone with a nurse keeps her
  with id 0 at her tile, a zone with boulders keeps them, a zone with encounters loses the table's name and not the
  table, and a zone already disconnected is left alone.
- **The reachability check, automated.** Tested on small made-up trees: a zone reached by a warp, by a border, by a
  script's map change and by Fly; a zone reached by nothing, which fails; and the same zone on the out-of-reach list,
  which passes. The real tree is checked by every build.
- **The built data.** Once, at the end: the built events archive is dumped back and shows, across all 615 zones, no
  NPC other than the nurses, the boulders and the travel NPCs, and no background event, trigger or map script that is
  not part of travelling.
- **The build.** The ROM builds with no compiler warnings, and the packers keep stopping on an events file past its
  size limit, a script label that does not resolve and a message name that does not exist.
- **The built ROM, by hand.** The engine's guard and the travel scripts can only be seen in the emulator. The user
  walks a route of their choosing from a new game that takes in at least: a Pokémon Center, a gate that had a news
  board, the ferry, a gym with a kept mechanism, a cave, one Fly, one Surf, and a save, reset and continue.
- **`main`.** Unchanged, since nothing is pushed to it.

Prior art: `tools/gauntlet`'s two test modules, which run the stage check and the disconnect command on made-up trees
with `--root`; the Python tests beside the data tools; and the emulator checklists of `.scratch/blank-canvas/`.

## Out of Scope

- Declaring any stage beyond Aspertia, and deciding any stage's zones, entrance or exit.
- The stage loop: required trainers, the Memory Shard, the boss, the exit's real check and its block.
- The whiteout's rollback.
- Any Gauntlet NPC, trainer, item, secret or dialogue beyond the travel questions.
- The real starting party, the key-item field moves and the free-flight Fly. What this spec gives the starters is a
  placeholder for all three.
- The activity rooms listed as not areas of the world, and the facilities that fill them.
- Changes to maps, terrain or collision.
- Removing the story's flags and variables, or the vanilla files that nothing uses any more.
- A walkable replacement for any way of travelling. Travel stays what vanilla had.
- Putting back anything this spec leaves as it is: the frigate's boarding warps, the badge gates, Route 10, the Day
  Care.
- White 2.

## Further Notes

Found while planning, on 2026-11-30:

- **Size.** The work adds about 1,800 small files (three for each of 603 zones) and takes out of play 3,092 NPCs,
  2,872 background events, 563 triggers and 524 map scripts, less what travel keeps. The 1,089 warps stay. Each zone
  already has its own vanilla script file and text bank, so no two zones share one. The header's fields for the
  script file and text bank are 16 bits wide and the lists grow by appending, as Stage 1 showed.
- **Without travel, the wipe would strand the player.** A flood fill over every map's collision, following warps,
  reaches 39 zones from Aspertia on foot: Aspertia, Route 19, Floccesy Town and its ranch, Route 20, Virbank City and
  its complex, and Pokéstar Studios. The only link to the rest was the ferry's script. The mainland is one walkable
  region of 339 zones once reached: every bridge, tunnel and the Marine Tube is plain warp data, nothing is closed on
  a new save, and Lentimas Town is reachable through Reversal Mountain.
- **Seasons** move two things: which of two Castelia Sewers zones is open, and one Icirrus City zone that is open in
  winter only.
- **A missing script entry is undefined behaviour.** The script system adds the entry's number to the file's start
  and jumps to the offset it reads there, with no count and no bounds check. On an empty file that reads the end
  mark as an offset. The result is often nothing, and sometimes a hang or corruption.
- **Corrections to ticket 06 of `.scratch/blank-canvas/`.** The whiteout runs the respawn zone's script 2 for respawn
  index 1, which is Nuvema Town's and not the League's Pokémon Center, and only a script can set that index. The
  Abyssal Ruins' table holds global script numbers, not a zone's own.
- **The new-game setup script already sets story state.** Its two vanilla routines set dozens of flags and
  variables, one of which picks the Plasma Frigate's interior maps. The rest hide NPCs or arm triggers that no longer
  exist. They are left alone.
- **Chargestone Cave's stones are actors the gimmick spawns,** not NPCs of the events, and pushing them is the
  engine's work. They stay with their gimmick.
- **Strength holes** are solid until a saved boulder sits in them, which is why the boulders are kept rather than
  the holes changed.

From the travel inventory (`travel-inventory.md`, beside this spec), which lists every vanilla script that moves the
player: 15 are travel between places, 95 are traversal inside a place, 58 lead into activity rooms and 43 are story
warps.
The first two groups are what this spec keeps. What it showed:

- **A trip is two scripts.** The departure fades out and reserves a script of the zone it arrives in, which fades
  back in. Each kept trip therefore has a Gauntlet script on both sides.
- **Elevators, grotto entrances and boulders are global scripts** run by background events and NPCs. They need no
  rewriting: the events are kept and the scripts go on the allowed list.
- **Hidden Grottoes are reachable and empty.** The entrance is a global script and the way out a trigger, both
  travel. The Pokémon and items inside are created by a script command that nothing runs any more.
- **A boulder's saved position is keyed by its zone and NPC id,** so a kept boulder keeps its vanilla id. Four of
  Victory Road's boulders have a hide flag, whose state on a new save is checked when the zones are disconnected.
- **The Plasma Frigate's barriers are triggers that push the player back.** Without the triggers nothing blocks, so
  the barrier switches and the password device are not needed. The barrier models may still be drawn.
- **The Anville train is a global script with vanilla lines.** It is written again in its two zones' Gauntlet files
  like the other trips, so that it asks a Gauntlet question.

Still to settle while building, each raised with the user if it turns into a decision. Each item is marked with what
the build found, on 2026-12-01 (ticket 17), and the ticket that has the details:

- **Unity Tower's floors.** Its elevator lists floors from the Wi-Fi history's countries, which a new save does not
  have.
  **Settled.** The user kept the floor select and opened every floor: a thin Gauntlet change in
  `EventUnityTowerFloorSelect_Create` marks every country visited, and the attendants take the player up and back down
  (ticket 08). Unity Tower is also on the town map, and can be flown to, on every save: its place's `shown_by` is
  cleared (ticket 02).
- **The Abyssal Ruins' step limit.** The engine counts steps there and, at the limit, starts a global script that
  washes the player out. It is vanilla's rule and not a way of travelling, and whether it stays is the user's to
  decide once it is seen what it does with the zone scripts gone.
  **Settled.** The user switched it off: a Gauntlet hook in `UpdateAbyssalRuinsSteps` keeps counting but starts none
  of the step scripts (the "Click!", the three warnings, the torrent). The Flash and Strength offers at the old walls,
  which start vanilla's global lines too, are off with it. The entrances' underwater shimmer is back as Gauntlet map
  scripts (ticket 15).
- **Not traced:** whether the Abyssal Ruins' wall puzzles gate the stairs, whether Nimbasa's gym walkway needs its
  triggers, whether Mistralton's later cannons fire without a script, and what each Elite Four room's second trigger
  must do for the room to be crossed.
  **Settled, each traced.** The ruins' walls were NPCs, gone with the rest, and a flood fill over each floor reaches
  every stairs, so nothing of the puzzles is kept (ticket 15). Nimbasa's walkway is open ground and needs no trigger;
  the gym is drawn foggy, as before its first trainer (ticket 13). Mistralton's gym has one cannon, which its step check
  fires with no script; the trigger the inventory took for a cannon blew the gym guide at the player and is dropped
  (ticket 13). Each Elite Four room's second trigger closes the stairs behind the player and sets the top's camera;
  Gauntlet's keeps both, and drops the member's entrance (ticket 10).
- **Kept mechanisms that read story state.** Driftveil's gym turns its pads off for one value of a story variable,
  and Opelucid's and Nimbasa's gyms take their starting state from a map script. Nimbasa's roller coaster plays a
  first ride with two trainer battles whenever its zone is entered fresh. Each is checked when its travel is written.
  **Settled, each checked.** Nothing writes Driftveil's variable, so its pads work (ticket 12). Opelucid's statues are
  reset by a Gauntlet map script, and the user chose a thin Gauntlet change so that a tier needs only its button and not
  its Veterans' trainer flags (ticket 13). Nimbasa's gym only draws from its state, and nothing blocks (ticket 13). The
  roller coaster's "first ride" was one trainer and no ride; a Gauntlet map script marks both stops seen, so every car
  can be boarded at once (ticket 11).

Found while building, and settled by the user (2026-11-30 to 2026-12-01):

- **Icirrus's gym keeps its nine invisible barrier objects,** moved by the switch scripts as vanilla did, under a
  Gauntlet "does nothing" NPC script (ticket 13).
- **Victory Road 20's boulders follow vanilla Black 2:** a Gauntlet map script sets
  `EVENT_FLAG_VICTORY_ROAD_HIDE_BOULDER_AND_ACE_TRAINERS_B`, so boulders 0 and 1 show and 2 and 3 are hidden. Ticket 04
  read the version switch backwards and gave `_A` (tickets 04 and 10).
- **Join Avenue's off-by-one is fixed in every build:** `SetBGEntityLocation` wrote into the zone's first warp once
  Join Avenue had no background events (ticket 05).
- **White Forest is out of reach**, in a group of its own, and the PWT's and Pokéstar Studios' rooms stay reachable;
  see the corrections below (ticket 06).

Still open, carried forward to the stage that needs each:

- **Clay Tunnel's mine cart workers are not reset** when Driftveil City, Mistralton Cave or Twist Mountain 6 is
  entered, as vanilla's map scripts did there. Nothing strands the player today, since a cart is the only way off
  Clay Tunnel 3's cart-only caves, but a stage that brings an Escape Rope, Dig, Teleport or a whiteout into the tunnel
  must put the reset back, or the caves can be locked with both workers inside. The user accepted leaving it for then
  (ticket 14).
- **The reachability check's limits.** It does not follow a warp back to where the player came in (zone 65535), so with
  `--no-fly` the League's plaza shows no way out, though its door has one (ticket 10). It counts two zones as reached
  that the game does not let the player into: Route 10, whose cells in the overworld's grid are the filler map of
  trees, and the Day Care (`ZONE_ROUTE_3_3`), whose one warp Gauntlet's C skips. Both are on this spec's list of what is
  left as it is, and neither is on the out-of-reach list (ticket 17). The second half was settled on 2026-12-01 by the
  code review of this work: the check crosses no border with a cell of a filler map and skips the Day Care's warp as
  the C does, and both zones are on the out-of-reach list with their reasons, 139 zones in 16 groups.
- **What Anville Town's platform draws** with its map scripts gone was not read from the data (ticket 09).
- **Castelia's gym shortcut stays shut:** the ride back to the ground floor no longer opens the cocoon that vanilla
  opened the first time (ticket 11).
- **Join Avenue's background events 0 to 7 are moved on every load** by its map's shops, so a stage there puts its own
  from index 8 (ticket 05).
- **The game clear starts script 0x20 of Aspertia City** (`event_game_clear.c`), which matters once a stage after the
  League exists (ticket 06 of `.scratch/blank-canvas/`).

Corrections to this spec, written on 2026-12-01 (ticket 17), where the agreed text above no longer holds:

- **"The seventeen gates that still have it"** (Gimmicks): the news board was on eighteen gates, vanilla having
  nineteen with Aspertia's. All eighteen lost it (ticket 05).
- **"The PWT arena ... Pokéstar Studios' film sets"** (Not areas of the world): plain warps lead to the PWT's and
  Pokéstar Studios' rooms, so they are reachable, empty rooms, and the user chose to leave them off the out-of-reach
  list (ticket 06).
- **"The 61 unused zones left over from Black and White"**: they are 96, counted as the zones that vanilla's own data
  never leads to. White Forest's four zones, White 2's town, which Black 2 shows as Black City, are a group of their
  own on the list, and so is White 2's room of the Plasma Frigate's pads. The list holds 137 zones in 14 groups
  (tickets 06 and 14).
- **"The building elevators, the Hidden Grottoes' entrances and the Strength boulders"** (Travel) are not all the
  global scripts kept: the nurse's is too, and the PC's is allowed for its map tile. Unity Tower's elevator is not a
  building elevator but its attendants' Gauntlet scripts (ticket 08).
- **"No other engine change is planned"** (The engine): five thin Gauntlet changes to the game's C were made, each
  where the data alone could not keep a way open or the game from corrupting itself: Caitlin's missing actor (ticket
  10), Unity Tower's floors (08), Opelucid's tiers (13), the Abyssal Ruins' step limit and wall offers (15) and
  `SetBGEntityLocation`'s off-by-one (05), beside the planned missing-entry check (01).
