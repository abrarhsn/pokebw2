# Recruitment scene: the debt overheard, the walk, the firm's offer

Status: ready-for-human

Built on 2026-12-01, with the code review's fixes. Ticket 01 is resolved; 02 to 07 wait for the user's emulator
checks, and 08 is the user's own.

Agreed with the user on 2026-12-01, in a grilling session. Terms are those of `GLOSSARY.md`, where **Recruitment
scene** and **Real world** were added in the same session and **New game opening** was changed to end where this scene
starts. `BRAINSTORM.md`'s Story section was brought up to date the same day: the Musharna is the player's own. This
spec changes one decision of the new game opening's spec (`.scratch/new-game-opening/`), which put the player outdoors
in Aspertia with control at once.

## Problem Statement

A new game of Gauntlet tells no story. After choosing a gender and entering a name, the player stands outdoors in an
empty Aspertia with three starters and nothing to say why they are there. Every zone of the game is a blank canvas, so
nothing stands in the way of Gauntlet's own content, but none exists yet: the designer has a story on paper (a family
in debt, a firm that needs the player's Musharna, a comatose champion's memories) and no scene that begins it. Until
the first scene exists, nothing built after it has a reason behind it, and the designer cannot judge how the game's
dialogue, staging and tone feel in the engine.

## Solution

A new game opens on the Recruitment scene, which is scripted from its first frame to its last and plays at night
whatever the console's clock says.

It starts in the bedroom of the player's house in Aspertia, with the player's own Musharna beside them. Two lines
come through the wall: the parents, in the kitchen, talking about an overdue notice, believing the player asleep. The
player and the Musharna go to the bedroom doorway, the view slides over to the parents, and the rest of their talk
plays out: they cannot pay, they have been refused more time, and at the end of the month the house goes. The view
comes back, the Musharna cries softly, and the player crosses the room for the front door. Mom sees them and asks how
much they heard. The player leaves without answering.

Outside, the player and the Musharna walk through an empty Aspertia towards the outlook. At the foot of its stairs
the player stops and says to themselves that they wish they could help, and that they need to clear their head; then
they climb to the rail and look out. A voice calls from behind: two men in suits have come up the stairs. The player
turns, walks back to them, and asks who they are. The men know the player's name, they remark on the Musharna, they
know about the debt, and they offer to make it disappear if the player and the Musharna come with them; the player
answers each of these with a question. The player answers yes or no. On yes,
the men lead the way and the player follows as the screen fades to black. On no, each man sends out a Machamp, the two
appear at the player's left and right, the player looks from one to the other and jumps, and the player and the
Musharna are carried off as the screen fades to black. The game remembers which answer was given.

What follows the fade is a stand-in, since where the men take the player is later work: the player fades back in
with control in their bedroom, in an empty house, on the real clock, with today's placeholder party and the whole
world open as it is now. The scene never plays again on that save.

The designer, who starts a new game for every change tried in the emulator, can build a ROM whose new game starts
past the scene.

## User Stories

The player, in the house:

1. As a player, I want the new game to open in my bedroom at night, so that the story starts at home before anything
   is asked of me.
2. As a player, I want my Musharna to be beside me from the first frame, so that I know it is mine before anyone
   remarks on it.
3. As a player, I want the scene's characters to be standing in place when the screen fades in, so that nobody pops
   into view.
4. As a player, I want the first two lines to arrive as voices through the wall, each marked with who is speaking, so
   that I understand I am overhearing something not meant for me.
5. As a player, I want the house's music to stop when the voices start, so that the talk has my whole attention.
6. As a player, I want my character and the Musharna to go to the bedroom doorway by themselves, so that I see the
   decision to listen.
7. As a player, I want the view to slide over to my parents in the kitchen, so that I see who is talking without
   leaving the house.
8. As a player, I want each parent's line to come from a speech balloon pointing at them, so that I can tell Mom from
   Dad without reading a label.
9. As a player, I want the parents to speak as people who think I am asleep, so that what they say is unguarded.
10. As a player, I want to learn that the family cannot pay, that more time was refused and that the house is lost at
    the end of the month, so that I know what is at stake.
11. As a player, I want the parents to name no creditor and no cause for the debt, so that the story can reveal both
    later.
12. As a player, I want my parents to call me by the name I entered, so that the scene is about me.
13. As a player, I want nothing in the parents' lines to call me a son or a daughter, so that the lines are right for
    either gender.
14. As a player, I want my character to say nothing in the house and to have no narration there, so that their worry
    is shown and not told. (Amended on 2026-12-01, after the user's first emulator run: the character speaks outside,
    stories 26a and 29a.)
15. As a player, I want the view to come back to my character once the parents have finished, so that I see how they
    take it.
16. As a player, I want the Musharna to cry softly in the house, and again as it is carried off on a refusal, each
    cry shown as a line in the box the game uses for a Pokémon's cry, so that I feel it react to my character's
    distress.
17. As a player, I want my character to walk across the main room to the front door, past the parents, so that
    leaving is a choice made in front of them.
18. As a player, I want Mom to see my character and ask how much they heard, so that the parents know they were
    overheard.
19. As a player, I want my character to leave without answering, so that the walk-out carries the feeling.
20. As a player, I want to hear the front door, so that leaving has weight.

The player, in the city:

21. As a player, I want to arrive outside my own front door, with the Musharna still beside me, so that the two
    places join up.
22. As a player, I want the city to be lit as at night, so that it is the same night as indoors.
23. As a player, I want the city to be empty, so that the walk feels lonely.
24. As a player, I want a quiet piece of music for the walk, starting in the house when I see my parents and running
    on unbroken outside, so that the mood holds.
25. As a player, I want my character to walk a set route up to the Aspertia outlook, down the middle of each street,
    with the Musharna following, so that I am taken somewhere a troubled person would go.
26. As a player, I want my character to stop at the outlook's rail for a moment before anything happens, so that the
    men interrupt a pause.
26a. As a player, I want my character to stop at the foot of the outlook's stairs and say to themselves that they
    wish they could help and need to clear their head, so that I know why they climb up there.
27. As a player, I want two men in suits to come up behind my character, on the only way down, so that I feel
    cornered before they speak.
28. As a player, I want the music to turn tense when the men appear, so that I know they are not friends.
29. As a player, I want my character to turn and walk back from the rail to the men, with the Musharna beside them,
    so that the talk happens where I can see everyone and reads as a confrontation.
29a. As a player, I want my character to answer the men with questions (who they are, how they know my name, what
    they mean about my Musharna, how they know about the debt), so that the offer does not go unchallenged.
30. As a player, I want the men's lines to come from speech balloons with no names, so that they stay anonymous.
31. As a player, I want one man to do the talking and the other to watch the Musharna, so that the two are distinct.
32. As a player, I want the men to know my name, so that I understand they came looking for me.
33. As a player, I want the men to say that my Musharna can do something no other can, without saying what, so that I
    know why they want me and still have something to find out.
34. As a player, I want the men to repeat what my parents said about the notices, the end of the month and the house,
    so that I wonder how they know.
35. As a player, I want the men to offer to make the debt disappear, so that the stakes of the story are set.
36. As a player, I want the men to name neither themselves nor who they work for, so that the firm is revealed later.
37. As a player, I want to be asked whether I will come with them and to answer yes or no, so that the answer is
    mine.

The player, answering:

38. As a player who says yes, I want two closing lines and then to see the men lead the way with my character and the
    Musharna following, so that I leave willingly.
39. As a player who says no, I want the men to say they were not really asking, so that I understand what follows.
40. As a player who says no, I want each man to send a Machamp out of a Poké Ball, with the ball's sound and the
    Machamp's cry, so that I see they came ready for a refusal.
41. As a player who says no, I want the two Machamp to appear at my character's left and right, so that there is
    nowhere to go.
42. As a player who says no, I want my character to look left, look right and jump with an exclamation mark, so that
    their fright is plain.
43. As a player who says no, I want my character and the Musharna to be carried off, so that I see they are taken
    against their will.
44. As a player, I want the screen and the music to fade to black on either answer, so that the scene ends the same
    way.
45. As a player, I want the game to remember whether I went willingly or was taken, so that the story can treat me
    accordingly later.
46. As a player, I want no way to skip the scene, so that I do not miss the story's beginning by accident.
47. As a player, I want to hear sound effects only where something happens (the emotes, the door, the Musharna's cry,
    the Poké Balls and the Machamp), so that the scene is not noisy.

The player, afterwards:

48. As a player, I want to fade back in with control in my bedroom, so that I can play on while the story's next part
    does not exist.
49. As a player, I want the house and the city to be empty of the scene's characters afterwards, so that nothing
    contradicts having left with the men.
50. As a player, I want the time of day to follow the clock again afterwards, so that the game is as it was.
51. As a player, I want the placeholder party, the Running Shoes, the field moves and every Fly destination to be
    there as they are now, so that the whole world is still open.
52. As a player, I want the scene never to play again on my save, so that entering my house later is ordinary.
53. As a player, I want to save after the scene, reset and continue in the same place with the scene still over, so
    that a game started this way is a normal save.
54. As a player of either gender, I want my own model to appear in the scene, so that the scene is about the
    character I chose.

The designer:

55. As the stage designer, I want one flag at build time that starts a new game past the scene, so that trying a
    change in the emulator stays quick.
56. As the stage designer, I want that build to leave exactly the state the scene leaves, with the answer recorded as
    yes, so that testing past the scene sees what a player sees.
57. As the stage designer, I want the scene to play by default, so that the ROM I hand to someone tells the story.
58. As the stage designer, I want every line of the scene in Gauntlet's text banks, so that I can rewrite the dialogue
    without touching a script.
59. As the stage designer, I want Dad's sprite and the two pieces of music to be single values, so that I can change
    my mind after seeing and hearing them.
60. As the stage designer, I want a sheet of the unnamed sprites to choose Dad from, so that I pick by eye.
61. As the stage designer, I want the Musharna's and the Munna's sprites to have names, so that later scenes find
    them by name.
62. As the stage designer, I want the scene's scripts, text and C in Gauntlet's own files, with thin hooks in the
    game's code, so that merges from `main` touch little.
63. As the stage designer, I want the stage check and the reachability check to keep passing, so that the scene does
    not open a way for vanilla content to come back.
64. As the stage designer, I want an automated test that reads the built ROM's data and tells me a new game starts
    the scene and that both answers end in the same state, so that a later change that breaks either is caught
    without playing it through.
65. As the stage designer, I want the Aspertia stage's declaration left as it is, so that deciding what Stage 1
    becomes waits until the story's next part is designed.
66. As the stage designer, I want the branch to build with no compiler warnings, as every change on it must.

## Implementation Decisions

Where the scene sits:

- **Real world, no Stage.** The scene uses the zones of the player's house and of Aspertia City, which the Aspertia
  stage also lists. No Stage rule is in play during it, and the stage's declaration does not change.
- **Where a new game starts.** In the bedroom of the player's house, not outdoors at the city's fly position. This is
  the one change to the first-field event; whatever in the tools assumes the old start (the reachability check's
  starting zone, the new game's test) follows it.
- **One saved work of Gauntlet's holds the scene's state**, with four values: not in play, to be played, went
  willingly, taken by force. The new game's setup script sets it to "to be played"; the scene's last script sets one
  of the two outcomes. Nothing reads the outcome yet. A save with the work at "not in play" never starts the scene.
- **What starts it.** A map script condition of the house on that work, the same mechanism that starts Gear Station's
  walk-in. The player has no control before it runs.

How it is staged:

- **Three scripts over two map changes.** The house's part ends by reserving the city's arrival and changing the map
  to the tile outside the front door. The city's part ends, on either answer, by writing the outcome, reserving the
  bedroom's arrival and changing the map back. The bedroom's arrival fades in and gives control. The outcome is
  written before the last map change, so that the bedroom loads on the real clock and without the scene's actors.
- **The house's actors are in place before the first fade-in.** The parents and the Musharna are zone events of the
  house, hidden by flags of Gauntlet's own, the first it declares, which are set when the scene is over. The city's
  actors (the Musharna, the two men, the two Machamp) are either zone events hidden the same way or created by the
  arrival script before it fades in, whichever is simpler; in both cases none of them is left afterwards. Any event
  added to a zone runs only a Gauntlet script, as the stage check requires.
- **The Musharna is a separate actor in each zone,** moved by the script alongside the player; the game has no
  follower system and none is added.
- **The overhearing.** The two through-the-wall lines are plain message boxes with "Dad:" and "Mom:" written in the
  text. The camera then moves within the house's zone to the kitchen, the parents speak in speech balloons, and the
  camera returns. No map change is needed: the house is one zone on one floor, with the bedroom on its east side and
  the kitchen along the main room's west wall, where the parents face each other across the dining table.
- **The walk.** A fixed route from the front door to the outlook, which is part of the city's own zone: north through
  the city, up a lower stair one tile wide, across a terrace, up the upper stairs three tiles wide, to the rail at
  the top. It goes down the middle of each street, not along its edges (amended on 2026-12-01, after the user's first
  emulator run). It is about 80 tiles; whether it is shown in full or shortened with a cut is judged in the emulator.
  The player stops at the foot of the lower stair for their two lines of thought. The men come up the same way, so
  they stand between the player and the only way down.
- **Where the talk happens** (amended on 2026-12-01). At the rail, Aspertia's camera widens to show the view, which
  left the men at the edge of the screen under the text boxes. So the player pauses at the rail on that view, and when
  the first man calls from behind, the player turns with an exclamation mark and walks a few tiles back to the men,
  out of the wide view; everything after that happens where the camera is the field's usual one. The Musharna stands
  directly beside the player, on their right, not diagonally behind.
- **The answer.** The yes or no window the ferry's attendant already uses. Yes: two lines, the men turn and walk off,
  the player and the Musharna follow, fade. No: two lines, then the Musharna backs away behind the player and the
  Machamp appear on the player's left and right (amended on 2026-12-01, because the talk's row at the top of the upper
  stairs is three tiles wide), each on the Poké Ball's opening sound and with its cry, with no ball
  drawn (amended on 2026-12-01: the field's ball effect needs 3D models that Aspertia does not load, so the balls are
  heard, not seen, for now); the player faces left, faces right and jumps in place with the exclamation emote and
  cries out, then the Machamp, the player and the Musharna move off together, fade.
- **The player's worry** is staging only in the house: emote bubbles, pauses, turning, the Musharna's cry, and no line
  for the player. Outside, the player speaks (amended on 2026-12-01, the user's call after the first emulator run):
  two lines of thought at the foot of the stairs, questions to the men, and a cry on a refusal, each a speech balloon
  on the player with no name, as the men's are. Still no narration box.
- **The Musharna's cries** each show a line, "Musharna: Munnaa...", in the box the game uses for a Pokémon's cry
  (vanilla's `ScreamMessage` with the cry), as vanilla shows the Latios and Latias at the Dreamyard.

Night:

- **Forced only while the scene is to be played.** The field reads the time of day for its lighting when a zone loads
  and on every frame, for the lens flare when a zone loads, and for the props' time-of-day animations on every frame.
  A thin hook at each, marked as Gauntlet's, asks a function in Gauntlet's own C whether the scene's work says "to be
  played", and if so uses a fixed hour that is night in every season (23:00). The props are forced too (amended on
  2026-12-01) because Aspertia's sky is a prop with a morning, day, evening and night animation: unhooked, the city
  would be lit at night under a midday sky. The console's clock, the save's adventure time and the season are
  untouched, and nothing else that reads the period of the day changes.

Who is in it:

- **The Musharna:** the object code numbered 127, which vanilla shows in White Forest. It and the Munna's, 126, are
  given names with the constants' renaming tool as part of this work.
- **The men:** both the male clerk, a dark-suited man with a briefcase.
- **The muscle:** two walking Machamp.
- **Mom:** the mother's own object code. **Dad:** the user's choice from a sheet of the unnamed sprites, which this
  work produces; a provisional pick stands in until then.
- **Not in the party.** The Musharna is an actor of the scene only. The placeholder party and everything else the new
  game gives are unchanged.

Sound:

- **Music:** the house's own theme plays as the bedroom fades in and fades out at the first through-the-wall line; the
  quiet track starts when the camera shows the parents and runs on unbroken through the map change into the walk; a
  tense one starts when the men appear; it fades with the screen. (Amended on 2026-12-01: the first build silenced the
  house from its first frame, so the house had no music at all.) The tracks are the user's choice by ear from the
  candidates below; provisional picks stand in until then.
- **Sound effects:** the emotes' own sounds, which the emotes play by themselves; the front door's, which its
  animation plays; the Musharna's cry in the house, and again as it is carried off on the no branch (amended on
  2026-12-01); and on the no branch the Poké Ball's opening sound and the Machamp's cries. Nothing else is added.

The dialogue, as agreed, for the user to edit. `{player}` is the entered name:

1. Dad (through the wall): ...That's the third notice this month.
2. Mom (through the wall): Keep your voice down. {player} is asleep.
3. Dad: I've been through the numbers again. Even with the extra shifts, we can't cover it.
4. Mom: Then we ask for more time.
5. Dad: We asked. They said no.
6. Mom: ...How long do we have?
7. Dad: The end of the month. After that, they take the house.
8. Mom: And {player}? What do we tell {player}?
9. Dad: Nothing. Not yet. Our kid shouldn't have to carry this.
10. Mom, seeing the player: {player}...?
11. Mom: Wait. How much did you hear?
12. Player, early on the walk, at a short stop: ...I wish there was something I could do.
13. Player, halfway along the walk, at a short stop: I can't think straight.
13b. Player, near the outlook's stairs, at a short stop: Maybe the outlook will help.
14. First man, from behind the player at the rail: Quite a view. Hard to enjoy with so much on your mind, I'd imagine.
15. Player, having turned and walked back to the men: Wait... Who are you?
16. First man: {player}, isn't it? Don't be alarmed. We've been hoping to meet you.
17. Player: How do you know my name?
18. First man: We make it our business to know things.
19. Second man: That's the one. Look at the mist coming off it.
20. Player: My Musharna...?
21. First man: Your Musharna is remarkable. It can do something no other Musharna can.
22. Player: What are you talking about?
23. First man: We represent people who need exactly that, and who pay for what they need.
24. First man: We know about the notices. The end of the month. The house.
25. Player: Wait, what? How do you know about that?
26. First man: That isn't important. What's important is that we can help.
27. First man: Help us, and your parents' debt disappears. All of it.
28. Player: ...All of it?
29. First man: All we ask is that you and your Musharna come with us. Will you?
30. Yes. First man: A sensible answer. Your parents raised you well.
31. Yes. Second man: The car is waiting. This way.
32. No. First man: ...That's a shame. I wanted this to be pleasant.
33. No. Second man: We weren't really asking.
34. No, as the Machamp appear: Player: H-hey! Let go!
35. The Musharna, at each of its two cries: Musharna: Munnaa...

Lines 12, 13, 15, 17, 18, 20, 22, 25, 26, 28, 34 and 35 were added on 2026-12-01, after the user's first emulator
run; the rest kept their words and were renumbered. Line 13b is line 13's second sentence, said at a stop of its own
since 2026-12-02. Lines 30 and 31, gone after the second emulator run, are back since 2026-12-02, after line
29's yes or no.

### Amended after the user's second emulator run (2026-12-01)

Agreed in a grilling session; ticket 10 builds it. Where this section and the text above disagree, this section wins.

- **No yes.** Lines 30 and 31 and the yes ending are gone. After line 29 a two-item menu offers two ways of saying no,
  "I'm not going anywhere with you." and "Stay away from me and my Musharna!"; both get lines 32 and 33. Every
  playthrough records "taken by force", and so does the designer's switch. "Went willingly" stays defined, unused.
- **Krookodile, not Machamp.** After line 33, three Poké Balls are heard opening off screen down the stairs, and three
  Krookodile walk up into view: one to the player's left, one to the player's right, one behind the Musharna, which has
  backed away behind the player.
- **A rigged triple battle.** Then a triple battle: the player's Musharna alone (level 20; Psychic, Rest, Calm Mind,
  Shadow Ball) against three Krookodile (level 30; Crunch, Earthquake, Taunt, Protect). Psychic cannot touch them
  (Dark) and Shadow Ball lands at half damage, so it is lost. The opponent is one trainer shown as a stranger, with the
  suited man's battle sprite and no other name, introduced in words like "You are challenged by a stranger!"; the
  default trainer battle music. Losing does not white out or cost money, and the script goes on. Gauntlet's C gives
  this one battle a party of just the Musharna and keeps the battle from copying it back: the player's real party is
  never touched. If a triple battle will not start properly with one Pokémon, it falls back to a single battle against
  the three Krookodile in turn.
- **After the battle,** line 34, then the Krookodile drag the player and the Musharna to the gate to Route 19: a
  Krookodile at each side of the player where the path is wide, single file through the one-tile lower stair, the third
  pushing the Musharna; the player and the Musharna move without stepping, facing back the way they came; the men lead.
  The screen is black as they reach the gate's door. The Musharna's cry there keeps the cry box.
- **Music.** The house's own theme plays through the whole of the house's part. The quiet track starts as the player
  steps outside, and keeps playing through line 14; the tense track starts the moment the men are on screen.
- **The house.** The Musharna's cry in the house is a speech balloon on the Musharna, not the cry box. The two lines
  through the wall make the same sound on advancing as every other box.

### Amended after the user's third emulator run (2026-12-02)

Where this section and the text above disagree, this section wins.

- **The escort is single file.** All the way to the gate: one Krookodile in front of the player, one behind the player,
  the Musharna, then one Krookodile behind the Musharna, the men leading. It replaces the wide and narrow formation.
- **The player's thoughts spread over the walk.** Lines 12, 13 and 13b are said at three short stops spaced evenly
  along the walk from the front door to the outlook: early, halfway, and near the stairs. Line 13b is the old line 13's
  second sentence; no words are new.
- **Yes or no again.** After line 29, a yes or no in place of the two ways of saying no. Both answers end with the
  Krookodile escorting the player and the Musharna to the gate in the same file and the same fade, black at the gate's
  door.
  - **Yes:** lines 30 and 31, the one ball sound, the three Krookodile walk up, then the escort. No battle, no line 34,
    no Musharna cry; the player and the Musharna walk on their own feet. The outcome is "went willingly".
  - **No:** lines 32 and 33, the ball sound, the Krookodile, the battle, line 34, the Musharna's cry, then the escort
    with the player and the Musharna moved without stepping. The outcome is "taken by force".
  - The designer's switch records "went willingly" again.

The designer's switch:

- **A flag of the configure step,** which `./melon-run.sh` passes through as it does every other, off by default. A
  ROM built with it starts a new game in the bedroom in exactly the state the scene leaves: the work at "went
  willingly", the scene's actors hidden, the real clock. There is no skip inside the game.

Where the code goes:

- Gauntlet's script files, map script files and text banks of the house and the city, which exist and are empty; the
  new game's setup script; Gauntlet's own C file for the night, with the hooks in the game's field code; the house's
  and the city's events. `docs/stages.md` and `docs/scripts.md` are brought up to date where they say where a new game
  starts and what Gauntlet's flags and works are.

## Testing Decisions

A good test here checks what a player or the designer can observe: that a new game begins with the scene, that either
answer ends in the same playable state, that the scene does not come back. It does not check which commands a script
uses to get there, how many lines the parents have, or which tiles the actors stand on.

Three seams, all of which exist, agreed with the user:

- **The built ROM, by hand,** which is the only place staging, timing, night and sound can be judged, through
  `./melon-run.sh` at a new game. The checklist:
  1. After the name entry, the screen fades in on the bedroom at night with the Musharna beside the player, and the
     player has no control.
  2. The two lines through the wall, the walk to the doorway, the view of the parents and the view's return play in
     that order, with the parents' balloons pointing at the right parent.
  3. Mom's two lines play as the player crosses the room, and the door is heard.
  4. The city is lit as at night with the console's clock set to midday, and is empty.
  5. The player and the Musharna walk to the outlook without stopping on anything or walking through anything.
  6. The men come up behind, the music changes, and their lines play with no name shown.
  7. Yes: the closing lines, the walk off, the fade.
  8. No, on a second new game: the Poké Balls, the Machamp at left and right, the look left and right, the jump, the
     carrying off with the Musharna, the fade.
  9. After either: the bedroom, with control, on the real clock; the house and the city empty; the placeholder party
     and the Fly destinations as before.
  10. Leaving the house and coming back does not start the scene again; nor does saving, resetting and continuing.
  11. Both genders: the player's model in the scene matches the choice, and no line is wrong for either.
  12. A ROM built with the designer's flag starts a new game in the state of item 9.
- **The built data, automated,** in one new test beside the new game's, which already reads the built new-game
  script and follows its calls. It needs a build and skips without one. It checks that the new game's setup leaves the
  scene to be played; that the house starts the scene's script on that state and on no other; that following the
  scene's scripts from that start, through both map changes, every way through ends with the scene marked as played
  and the outcome recorded, yes as "went willingly" and no as "taken by force"; and that the house's and the city's
  events show none of the scene's actors once the scene is over. The new game's existing test keeps passing, since the
  placeholder state does not change.
- **The build's own checks, unchanged:** the stage check (every event of a zone runs a Gauntlet script, every
  reserved arrival exists), the reachability check (every zone is still reached from where a new game starts), the
  packers (a label or a message name that does not exist stops the build) and the compile of every file with no
  warnings.

Prior art: the new game's test in `tools/gauntlet`, which traces the built setup script; the stage check's and the
reachability check's tests on small made-up trees; and the emulator checklists of `.scratch/new-game-opening/` and
`.scratch/blank-canvas-every-zone/`.

## Out of Scope

- Where the men take the player: the firm, its machine, the champion, the first Stage. The return to the bedroom is a
  stand-in for all of it.
- Any consequence of the answer. It is recorded and nothing reads it.
- The Musharna as a party Pokémon, and the starting party, which stays the placeholder.
- The Real world's Aspertia beyond this scene: its residents, the parents after the scene, anything to talk to.
- Who the debt is owed to and what caused it.
- What Stage 1 becomes, and the Aspertia stage's declaration.
- A skip for players, and replaying the scene.
- Forcing the season, or the time of day anywhere but in this scene.
- The New game opening (gender and name) and the title screen.
- The service NPCs. The two men are not them.
- A follower system.
- White 2.

## Further Notes

- **This changes the new game opening's spec**, whose player arrived outdoors at Aspertia's fly position with control
  at once. That spec called itself a stand-in and left the story's opening free to come after the spawn.
- **Checked in the tree on 2026-12-01:** the house is one zone on one floor, and all three of its Gauntlet files are
  empty, as are the city's; the outlook is in the city's own zone, and a walk of 80 tiles on the terrain's own
  collision data reaches its rail from the front door; the Musharna's, the clerk's and the Machamp's sprites, by eye;
  the field's reads of the time of day; that a scripted movement checks no collision, so the carrying off can go
  wherever it is drawn; that the configure step's flags pass through `./melon-run.sh`; and that vanilla's own opening
  put the player in this bedroom and walked the mother in, so the engine supports the scene's shape.
- **The movement actions' names are two off from the value 44 up.** The engine's table has two jumps in place that
  the constants' header leaves out, so each name from there on stands for the action two entries earlier: the
  exclamation emote is the value 75, which the header calls a six-frame walk down, and vanilla's scripts use that
  value before every surprised line. The jumps in place, the waits, the emotes and the hidden flag are all past 44.
  Ticket 01 puts the header right first, which is `main`'s work and comes here by a merge, so that the scene's
  emotes and jumps are written under names that stay true; until it lands, each is checked against the engine's
  table, not taken from its name.
- **Not checked, to watch in the emulator:**
  - Whether the house's interior lighting changes with the time of day at all. If it does not, night indoors is told
    by the dialogue alone, and the user decides whether that is enough.
  - Whether anything outdoors other than the lighting and the lens flare shows the time of day (the sky, lit
    windows).
  - That a map script condition starts its script on the first field of a new game before the player can move, as it
    does after an ordinary map change.
  - That the Poké Ball's opening sound plays from a script. The game plays it from C only.
  - **Open, carried forward on 2026-12-01: show the balls opening.** For now the Machamp appear on the ball's sound
    and their cries with no ball drawn, since the field's ball effect needs 3D models that Aspertia does not load.
  - Whether the parents can sit on the table's chairs, which are collision tiles, or stand beside the table.
- **Three choices are the user's, by eye and ear in the emulator,** and do not block the work: Dad's sprite, the walk's
  music and the men's music. Each is built with a provisional pick and offered with its alternatives.
- **The music's candidates,** named by where vanilla plays them, since nothing in the tree says what they are. Quiet:
  `SEQ_BGM_E_EMOTION` (Hugh's story of his sister's Purrloin, and several quiet houses), `SEQ_BGM_E_N_SWAN` (N's
  scenes in his castle), `SEQ_BGM_SW_D_N_ROOM` (N's room), `SEQ_BGM_D_06` (Lostlorn Forest). Tense:
  `SEQ_BGM_DARK_TRINITY` (the Shadow Triad), `SEQ_BGM_E_ACHROMA` (Colress), `SEQ_BGM_E_7_SAGE` (the Plasma Frigate),
  `SEQ_BGM_E_PLASMA` (Team Plasma appearing). The provisional picks are `SEQ_BGM_E_EMOTION` and
  `SEQ_BGM_DARK_TRINITY`; Team Plasma's own theme would point the player at the wrong villains.
- **The men repeat the parents' words** (the notices, the end of the month, the house). This is deliberate: it hints
  that the firm is closer to the debt than it says, without settling it.
- **Vanilla calls the place the outlook,** on its sign and in its scripts; the grilling session said "lookout".
