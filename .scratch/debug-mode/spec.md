# Debug mode: the question, the Debug island, the Sparring Pokémon

Status: ready-for-agent

Agreed with the user on 2026-12-02, in a grilling session of 21 questions. Terms are those of `GLOSSARY.md`, where
**Debug mode**, **Debug island** and **Sparring Pokémon** were added in the same session. The **New game opening**
keeps its definition: the debug question comes before it and is absent from a build for players. Its four tickets are
in `issues/`, written the same day at the user's request; nothing is built yet.

## Problem Statement

The opening is built, and the next work is Gauntlet's mechanics: battles, moves, held items, healing, trainers. The
designer has nowhere to try them. A new game leads through the gender selector, the name entry and two scripted
scenes into a bedroom, with three level 5 starters and no opponent anywhere in the game, since every zone is a blank
canvas with no trainers and no encounters. Every mechanic that is tried needs a strong party and something to fight,
again and again, within a few button presses of New Game, and none of that exists. The designer's switch that starts
past the two scenes still asks for a gender and a name, and still ends in an empty bedroom.

## Solution

From now on a new game asks one question first: "Enter debug mode?", with Yes and No. No plays the game as it is
today, starting at the gender selector. Yes starts a game in Debug mode: no gender selector, no name entry and no
scene. The player is a girl named "Debug", standing on the Debug island, a flat, empty, rectangular slab floating in a
void, with control.

The debug player's party is six Pokémon at level 50, each with a full competitive set: four moves, a held item, an
ability, a nature, EVs and maxed IVs. In front of the player, in a row, stand the six Sparring Pokémon, which are the
same six species with the same six sets. Talking to one plays its cry and asks whether to fight it. Yes starts a
battle against that one Pokémon, which plays its set as a good trainer would. Afterwards, won or lost, the party is
fully healed and the player stands where they stood, so the same fight, or the next, starts at once. A loss is not a
Whiteout.

The island is closed but for Fly: every Fly destination is unlocked, so the designer can leave for any city to try
something there. A Debug mode game saves and continues like any other, and remembers that it is one.

A build for players does not ask the question: one option of the build removes it.

## User Stories

The designer, starting a Debug mode game:

1. As the designer, I want a new game to ask "Enter debug mode?" before anything else, so that I choose between the
   story and the debug environment at the first screen.
2. As the designer, I want the question to come before the gender selector, so that Debug mode costs me no choices I
   do not care about.
3. As the designer, I want the cursor to start on Yes, so that reaching the Debug island is New Game and one press.
4. As the designer, I want B to answer No, so that leaving the question is as quick as accepting it.
5. As the designer, I want Yes to skip the gender selector, so that I am not asked for a gender each time.
6. As the designer, I want Yes to skip the name entry, so that I am not asked for a name each time.
7. As the designer, I want the debug player to be the girl, so that the less-tested player model is the one I see
   daily.
8. As the designer, I want the debug player named "Debug", so that a Debug mode save is recognisable on the Continue
   screen and in every text that names the player.
9. As the designer, I want Yes to skip the Recruitment scene and the Briefing scene, so that I am playing at once.
10. As the designer, I want the screen and the music to fade out after Yes and the island to fade in from black, so
    that the hand-off looks as deliberate as the normal one.
11. As the designer, I want the save to be created as in a normal new game, with "Creating save data…" only when it
    is not ready, so that saving later works.
12. As the designer, I want the rival's name to be "Hugh" in a Debug mode save too, so that vanilla text that names
    the rival never shows a blank.

The designer, on the Debug island:

13. As the designer, I want to start on a flat, empty, rectangular piece of ground, so that nothing of the game's own
    maps is in the way of what I am trying.
14. As the designer, I want the island to have no warps, no signs, no furniture and no vanilla scripts, so that
    everything on it is something I put there.
15. As the designer, I want to be unable to walk off the island's edge, so that I cannot end up outside the map.
16. As the designer, I want the island to be 32 by 32 tiles, so that there is room for the NPCs and battles that come
    later.
17. As the designer, I want the island to be a Zone of its own with its own script file and text bank, so that later
    debug features have a place to go.
18. As the designer, I want the island not to be a Stage, so that no Memory Shard, exit or Whiteout rule applies to
    it.
19. As the designer, I want the island to show the real time of day and not the scenes' night, so that it looks as a
    played game does.
20. As the designer, I want control the moment the fade ends, so that I can move at once.
21. As the designer, I want the Running Shoes, the Pokémon menu entry and the starting money as in a normal new game,
    so that the menus I test are the ones a player has.
22. As the designer, I want the island's place name to say "Debug Island" if that takes no code, so that the banner
    and the Continue screen do not name a city I am not in.

The designer, with the debug party:

23. As the designer, I want a party of six Pokémon at level 50, so that I can fight the Sparring Pokémon on even
    terms.
24. As the designer, I want each party Pokémon to have its four set moves, so that I am testing moves that matter
    and not a level-up list.
25. As the designer, I want each party Pokémon to hold its set's item, so that held items can be tried from the first
    battle.
26. As the designer, I want each party Pokémon to have its set's ability, including a hidden one, so that abilities
    can be tried from the first battle.
27. As the designer, I want each party Pokémon to have its set's nature and EVs, so that its stats are what the set
    was planned around.
28. As the designer, I want every IV to be 31, so that the party follows Gauntlet's rule for IVs.
29. As the designer, I want the party to be the same six species and sets as the Sparring Pokémon, so that every set
    can be tried from both sides and there is one list to maintain.
30. As the designer, I want the debug party in place of the three level 5 starters, so that the party is six Pokémon
    I can use.
31. As the designer, I want my Flygon to know Fly, so that I can leave the island for any city.
32. As the designer, I want every Fly destination unlocked, so that any city is one flight away.
33. As the designer, I want no other field move taught, so that the sets lose only one move to travel.
34. As the designer, I want the sets to be six different play styles, so that a mechanic can be tried against the kind
    of Pokémon it matters for.

The designer, with the Sparring Pokémon:

35. As the designer, I want six Pokémon standing in a row in front of where I start, so that I see what there is to
    fight without looking for it.
36. As the designer, I want each to look like its species in the field, so that I know which set I am about to fight.
37. As the designer, I want talking to one to play its cry, so that the interaction reads as talking to a Pokémon.
38. As the designer, I want to be asked "Fight …?" with the species' name before the battle, so that pressing A after
    a battle does not start the next one by accident.
39. As the designer, I want No to end the interaction with nothing changed, so that a wrong press costs nothing.
40. As the designer, I want Yes to start a battle against that one Pokémon at level 50, so that I fight exactly the
    set I chose.
41. As the designer, I want the Sparring Pokémon to have its full set (moves, item, ability, nature, EVs, 31 IVs), so
    that it is a realistic opponent.
42. As the designer, I want the Sparring Pokémon to choose its moves as the game's best trainers do, so that it plays
    its set as the set is meant to be played.
43. As the designer, I want to be unable to catch it or run from it, so that the fight is always played out.
44. As the designer, I want to fight the same Sparring Pokémon again right after a battle, any number of times, so
    that I can repeat one situation until I understand it.
45. As the designer, I want a full heal after every battle, of HP, status and PP, so that each fight starts from the
    same state.
46. As the designer, I want a loss to return me to where I stood, healed, so that losing costs nothing but the
    battle.
47. As the designer, I want a loss on the island not to be a Whiteout, so that I am not sent to a Pokémon Center or
    a stage entrance.
48. As the designer, I want the Sparring Pokémon to stay where it stands after a battle, won or lost, so that the row
    never changes.
49. As the designer, I want no EXP, no EVs and no money from these battles, so that the party stays exactly the set
    it was built as.
50. As the designer, I want the six sets kept in one place, so that changing a set changes both the party and the
    opponent.

The designer, beyond the island:

51. As the designer, I want to fly from the island to any city, so that I can try something in a real zone with a
    strong party.
52. As the designer, I want the two scenes marked as played in a Debug mode game, so that flying to Aspertia and
    entering the player's house starts nothing and no zone is lit as the scenes' night.
53. As the designer, I want a Debug mode game to save and continue like any other, so that a long test survives a
    reset.
54. As the designer, I want the save to remember that it is a Debug mode game, so that later debug features can ask
    one question of it.
55. As the designer, I want Continue to return me to where I saved, on the island or anywhere else, so that Debug
    mode does not change what a save is.

The player, and the branch:

56. As a player, I want No to lead to the gender selector, the name entry and the story exactly as today, so that
    Debug mode costs the story nothing.
57. As a player of a release build, I want no debug question at all, so that the game opens as its story does.
58. As a player of a release build, I want no way onto the Debug island, so that the designer's tool is not part of
    my game.
59. As the designer, I want the question in every build by default and one build option to remove it, so that I never
    have to remember to turn it on.
60. As the designer, I want the switch that starts a normal game past the two scenes to keep working as it does, so
    that I can still start in the bedroom when the story's state is what I am testing.
61. As the designer, I want the three tests that play a new game to pass unchanged, so that I know the No path did
    not move.
62. As the designer, I want the game to keep its 615 zones, so that nothing of the engine that counts them has to
    change.
63. As the designer, I want Debug mode's C in Gauntlet's own files with thin hooks in the game's, so that merges from
    `main` touch little.
64. As the designer, I want the branch to build with no warnings and both of the build's checks to pass, as every
    change on the branch must.

## Implementation Decisions

How things run today, found while grilling:

- The new game's proc alternates the intro, a table-driven script of commands, and the name entry proc. After the
  intro's first run it goes to the name entry unconditionally, then runs the intro again, then copies the player, the
  settings and the rival's name into the save and starts the game system.
- The intro has a command that prints a message with nobody on screen, and a yes or no command over the intro's own
  list menu, whose Yes and No strings are in the opening's text bank. The yes or no command is reached by nothing
  since the New game opening was cut down, but its code is intact. The intro also has a command that sets the gender
  with no selector.
- The first-field event picks the spawn in C before any script runs, always the bedroom, then runs the new-game setup
  script, then loads the zone and fades in from black.
- The engine's static wild battle always uses the level-up moves and random IVs, lets the Pokémon be caught or fled
  from, and whites out on a loss. A trainer battle has a flag for no whiteout, sets and checks no defeated flag unless
  the script does, and takes its party's level, moves, item and ability slot from data, but no nature and no EVs.
- Gauntlet's battle module already gives one trainer battle a party of its own built in C, the Recruitment scene's
  Musharna with four fixed moves.
- Every species from 1 to 493 has a field sprite, and 53 of Generation 5's do.
- Zone number 615 is the engine's "no zone" value in about ten C files and one data packer, so a 616th zone would take
  exactly that number. The ROM carries unused flat ground: fully walkable 32 by 32 planes with no props, used by no
  zone. Sixty-eight unused zones are already blank canvases on the out-of-reach list, all showing one placeholder
  house.

The question:

- **Where it is asked.** In the intro's first script, after the fade in from black and the start of the music, and
  before the gender selector. It is a message, "Enter debug mode?", then the intro's yes or no menu with the cursor on
  Yes, cancelable, B meaning No. The message is a new line of the opening's text bank, added at the end, since one
  place in the game's code names a line of that bank by its number.
- **No.** The message is cleared and the intro goes on to the gender selector, as today. Nothing else of the No path
  changes.
- **Yes.** The intro sets the gender to female with no selector, sets a result of its own that means Debug mode, and
  ends as the normal opening ends: it waits for the save to be created, with "Creating save data…" when it is not
  ready, fades the music and the screen out, and ends.
- **The new game's proc.** On the Debug mode result it runs neither the name entry nor the intro's second run. It
  writes the name "Debug", loaded from a new line of the opening's text bank as the rival's "Hugh" is, the female
  gender and the rival's name, and passes on that the game is a Debug mode game.

Debug mode in the save and at the first field frame:

- **One saved flag,** Gauntlet's own, taken from the unused flags as the scripts' documentation says, set once when a
  Debug mode game starts and never cleared. It is the one thing later debug features test.
- **The spawn.** The first-field event's choice of where a new game starts goes through a Gauntlet function: the
  Debug island for a Debug mode game, the bedroom otherwise. It is a thin hook; the bedroom's path is untouched.
- **The starting state.** The new-game setup script is not changed for a normal game. A Debug mode game gets a setup
  of its own that shares the normal one's common parts: the starting money, the Running Shoes, the Pokémon menu entry
  and the 24 Fly destinations. It leaves both scenes in their end state, as the designer's switch does, so the night
  and music hooks are off and the player's house starts nothing. It does not give the three starters.
- **The debug party is built in C,** from the table of sets, when a Debug mode game starts, since script commands
  cannot set a nature or EVs, and since one of the branch's tests counts every Pokémon the new-game setup script
  gives.
- **Continue** needs nothing: a Debug mode save is an ordinary save with the flag set.

The Debug island:

- **A repurposed zone, not a new one.** One of the 68 unused placeholder zones, `ZONE_BLACK_CITY_4`, becomes the
  island. Its constant is renamed `ZONE_DEBUG_ISLAND` with the rename tool, so its Gauntlet script file, map script
  file and text bank are named after the island. The game keeps 615 zones.
- **Its ground** is one of the unused flat planes, 32 by 32 tiles, every tile walkable, with no props: the zone's
  header names that plane's matrix, an outdoor area whose textures include the plane's two, and no camera bounds. The
  look is the plain road texture in a void. Moving to the unused 96 by 96 ground later is one line of the header.
- **Its events** are the six Sparring Pokémon and nothing else: no warps, no background events, no triggers.
- **Its header** also lets the player fly from it, gives it a calm route's music, and names the place "Debug Island"
  if the place-name list takes a new entry through data alone; if that needs C, the vanilla place name stays and the
  work says so.
- **The checks.** The island stays a blank canvas for the stage check. It is reached only by C, which the
  reachability check cannot see, so it stays on the out-of-reach list, in a group of its own whose reason says it is
  the Debug island and how it is reached. It is in no Stage.
- **Where the player starts:** near the middle of the island, facing the row of Sparring Pokémon a few tiles ahead.

The sets:

- **One table of six sets in Gauntlet's C,** each with a species, four moves, a held item, an ability, a nature and
  an EV spread, all at level 50 with every IV 31 and full PP. Both the debug party and the Sparring Pokémon are built
  from it.
- **The six,** Generation 5 UU sets read from Smogon's Black and White pages on 2026-12-02. Where Smogon lists
  alternatives in a slot, the first was taken. None uses Hidden Power, whose type would be wrong with 31 IVs.

  | Species | Moves | Item | Ability | Nature | EVs |
  | --- | --- | --- | --- | --- | --- |
  | Arcanine | Flare Blitz, Extreme Speed, Wild Charge, Close Combat | Life Orb | Intimidate | Adamant | 72 HP, 252 Atk, 8 SpD, 176 Spe |
  | Nidoking | Earth Power, Fire Blast, Ice Beam, Substitute | Life Orb | Sheer Force (hidden) | Timid | 252 SpA, 4 SpD, 252 Spe |
  | Milotic | Scald, Recover, Ice Beam, Haze | Leftovers | Marvel Scale | Bold | 248 HP, 252 Def, 8 Spe |
  | Flygon | Outrage, Earthquake, U-turn, Fire Punch | Choice Scarf | Levitate | Jolly | 252 Atk, 4 SpD, 252 Spe |
  | Snorlax | Curse, Body Slam, Earthquake, Rest | Leftovers | Thick Fat | Careful | 144 HP, 188 Def, 176 SpD |
  | Sableye | Recover, Will-O-Wisp, Taunt, Foul Play | Leftovers | Prankster | Calm | 252 HP, 120 Def, 136 SpD |

- **Fly.** In the debug party, Flygon's Fire Punch is Fly. The Sparring Flygon keeps Fire Punch. This is the one
  difference between the two sides, and it goes when Fly becomes a key item.

The Sparring Pokémon:

- **Six NPCs** of the island's events, each with its species' field sprite, standing still in a row and facing the
  player's start. Each runs an entry of the island's Gauntlet script file.
- **Talking to one** plays the species' cry and shows "Fight …?", naming the species, with the field's yes or no
  window. No ends the script.
- **Yes starts a trainer battle** in the engine's terms: one unused trainer slot, renamed as Gauntlet's and named
  "Sparring", with a neutral trainer class, a single battle, no items, no prize money and the AI flags of the game's
  strongest trainers. The battle is called with the no-whiteout flag. The script says which of the six is fought, and
  Gauntlet's battle module, which already replaces a party for the Recruitment scene, builds the opponent's one
  Pokémon from the table of sets in place of the slot's stand-in party.
- **The framing is a trainer battle's:** a trainer sprite and "… would like to battle!" before the Pokémon is sent
  out. The user accepted this for what it buys: trainer AI, no catching, no running and no whiteout, with the engine
  as it is.
- **After the battle,** won or lost, the script heals the whole party (HP, status, PP) with no animation and ends.
  It sets and checks no defeated flag, so the same Sparring Pokémon can be fought again at once. The NPC is never
  hidden or moved.
- **No EXP, EVs or money** come from these battles: the first two by Gauntlet's standing rule, the last by the
  slot's data.

The build:

- **An option of the build removes the question,** named for what it does, off by default, kept across a
  reconfigure and passed on by the emulator script, in the way the designer's switch that skips the scenes is. With
  it, the intro goes from the fade in to the gender selector as it did before this spec, and nothing sets the Debug
  mode flag. The island's zone and its files stay in the ROM, out of reach.
- **The designer's switch that skips the scenes** is independent of Debug mode and unchanged.
- **Gauntlet's C goes in Gauntlet's own files,** with thin hooks marked as Gauntlet's in the intro, the new game's
  proc, the first-field event and the battle setup. The intro's and the new game's proc's changes are edits in place
  where they only choose a path.
- **The documents.** The stages' and the scripts' documentation gain the Debug island, the flag, the trainer slot and
  the build option when they are built. `GLOSSARY.md` has the three terms already.
- **No ADR.** Nothing here is hard to reverse: the zone's header can be pointed back, and the question is removed by
  one option.

## Testing Decisions

A good test here checks what the designer can observe: that Yes lands on the island with the party, that a Sparring
Pokémon asks before it fights, that a fight never whites out and always ends in a heal, that No is the game as it was.
It does not check which intro command prints the question, how the table of sets is laid out in C, or which tiles the
Sparring Pokémon stand on.

Three seams, all of which exist, agreed with the user:

- **The built ROM, by hand,** which is the only place the question's text box, the island's look and the sets in
  battle can be judged, through `./melon-run.sh` at a new game. The checklist:
  1. New Game fades in and asks "Enter debug mode?" with Yes and No, the cursor on Yes, readable, with nobody on
     screen.
  2. No, and B, lead to the gender selector, the name entry and the Recruitment scene exactly as before.
  3. Yes fades out and fades in on the Debug island with control: a girl, named "Debug" on the trainer card.
  4. The island's ground draws with its texture, with no missing or wrong-coloured tiles, and the void around it is
     clean.
  5. The camera follows the player to every edge without jumping or stopping.
  6. The player cannot step off any of the four edges.
  7. The time of day is the console's, not the scenes' night, and the island's music plays.
  8. The party is the six, at level 50, each with its moves, item, ability, nature and stats as the table says; Flygon
     has Fly where Fire Punch would be.
  9. The six Sparring Pokémon stand in a row, each with its species' sprite.
  10. Talking to one plays its cry and asks "Fight …?" with its name; No ends it.
  11. Yes starts the battle; the opponent is that species at level 50 with its item and ability showing as they
      should (Intimidate on entry, Leftovers at the end of a turn, Life Orb's recoil), and it uses the set's moves.
  12. The opponent cannot be caught or run from.
  13. After a win the party is fully healed, HP, status and PP, and the Sparring Pokémon is still there and can be
      fought again at once.
  14. After a loss the player is on the same tile, healed, with no whiteout message and no Pokémon Center.
  15. No EXP, no level up and no money after a win, and no money taken after a loss.
  16. Fly from the island reaches a city; entering the player's house in Aspertia starts nothing, and no zone is lit
      as night by day.
  17. Saving on the island, resetting and continuing returns to the same tile with the same party.
  18. A ROM built with the option that removes the question goes from New Game to the gender selector with no
      question.
- **The built data, automated,** in a new test beside the ones that play a new game on the built data, in their
  style: it needs a build and skips without one. It reads the island's built events and plays its built scripts along
  every branch, and checks: that the island has six NPCs with six different Pokémon sprites and no warps; that each
  one's script asks a yes or no question before anything else happens; that No starts no battle; that Yes starts
  exactly one battle, a trainer battle against the Sparring slot with the no-whiteout flag; that the party is healed
  after the battle on both the win and the loss; that no script of the island sets a trainer's defeated flag, changes
  the map or gives a Pokémon; and that each of the six leads to a different one of the six sets.
- **The three tests that play a new game** (the new game's start, the Recruitment scene, the Briefing scene) are not
  edited and must pass as they are, which is the check that the No path and the normal setup did not move.
- **The build's own checks, unchanged:** the stage check (the island is a blank canvas, its events run only its own
  Gauntlet entries), the reachability check (the island is listed out of reach, and nothing reached leads to it), the
  packers (a label, a message or a constant that does not exist stops the build) and the compile of every file with
  no warnings.

What no automated seam sees: the table of sets and the Pokémon built from it are C, so that each set is what this
spec's table says is checked by hand, on the summary screen and in battle (items 8 and 11).

Prior art: the new game's test, the Recruitment scene's test and the Briefing scene's test in `tools/gauntlet`, and
the emulator checklists of `.scratch/new-game-opening/` and `.scratch/briefing-scene/`.

## Out of Scope

- Any other debug feature: a debug menu, warps between zones, flags or items set by hand, a way to edit a set in the
  game. The island and the saved flag are where they would go.
- A battle that looks wild: no trainer sprite, no "would like to battle". The framing stays a trainer battle's.
- A truly new zone, a 616th. The island is a repurposed one.
- The island's look beyond the flat plane: water around it, scenery, a larger ground.
- More than six Sparring Pokémon, double battles, and Sparring Pokémon that hold a team.
- Wild encounters, catching, and trainers of any tier on the island.
- A way back to the island after flying away, other than a new game.
- Key-item field moves. Fly stays a move on Flygon until then.
- The stage loop's Whiteout. A loss on the island is simply not one.
- The title screen, Continue, and the name entry screen.
- Removing the island's zone or files from a release build. Only the question goes.
- White 2.

## Further Notes

- **Three things about the island's ground are read from code and data, not seen:** that an outdoor area's textures
  draw the plane, that the camera behaves with no bounds, and that the edge blocks the player because there is no
  terrain past it. The user agreed that the island is built first and looked at in the emulator before anything is
  built on it. A fourth, smaller one: that the intro's menu window draws correctly over the background the gender
  selector uses.
- **How the choice reaches the save** is open between two ways, for the work to settle: the new game's proc writing
  the flag into the save it is filling, if that is the same event data the field reads, or the choice travelling with
  the start of the game system and the flag being set at the first field frame. The engine has an unused debug entry
  point, which is not the way: it skips the bag's set-up and the season.
- **`ZONE_BLACK_CITY_4` is named in one table of the zone code** that nothing in the ROM reads, a list of Black
  City's and White Forest's zones. The rename follows it there. If the work finds any code that does read the zone by
  that role, another of the 68 unused zones takes its place; none of this spec depends on which.
- **The repurposed zone's header forbids flying from it** today, as an indoor placeholder. The island's must allow
  it, or the one way off does not exist.
- **Six against one.** The debug party is six Pokémon and each Sparring Pokémon fights alone. The fights are even one
  to one, and the designer chooses how many to bring by ordering the party; nothing stops a switch.
- **Three sets behave oddly alone,** which is accepted: Flygon's U-turn hits but has nobody to switch to, its
  Choice Scarf holds it to the first move it picks, and Milotic's Haze only matters against a party that sets up.
- **Sheer Force is Nidoking's hidden ability** in this generation, which is why the sets are built in C and not from
  the trainer slot's data, whose ability field is a slot.
- **The EV spreads are Smogon's level 100 spreads** used at level 50, unchanged. Speed tiers differ at 50, and nobody
  asked for them to be retuned.
- **A Debug mode save continued on a release build** would stand on the island with its party. Nothing guards against
  it, since the two are never mixed by a player.
- **The debug question's own wording and the names "Debug" and "Sparring"** are the user's, agreed in the session.
