# Briefing scene: the lab, Alder's apology, the dream machine

Status: resolved

Built on 2026-12-02 in tickets 01 to 03, with the code review's fixes, and confirmed by the user in the emulator the
same day (ticket 04), after line 0 was dropped. The provisional picks (the two pieces of music, where the last starts,
the shake's strength) and the dialogue stand as built.

Agreed with the user on 2026-12-02, in a grilling session of 31 questions. Terms are those of `GLOSSARY.md`, where
**Briefing scene**, **Dream machine** and **Alder's men** were added in the same session and the **Recruitment
scene**'s entry lost "the firm's men". `BRAINSTORM.md`'s Story section and the Gauntlet summary of `AGENTS.md` were
brought up to date the same day: the champion is Alder, awake with a failing memory, and there is no firm. This spec
changes one decision of the Recruitment scene's spec (`.scratch/recruitment-scene/`), whose fade to black led straight
to the stand-in in the bedroom.

## Problem Statement

The story stops where it starts. The Recruitment scene ends with the player led or dragged to Aspertia's gate, the
screen goes black, and the player is back in their bedroom with control, as if nothing had happened. The player does
not learn who sent the men, why their Musharna matters, what is asked of them, or what the game they are about to play
is: nothing says that Unova's former champion is losing his memory, that the places ahead are his memories, or that
restoring them pays the family's debt. The designer has all of this agreed on paper and no scene that says it, so
nothing built after it has a reason behind it, and the one decision the game records (whether the player went
willingly or was taken by force) is read by nothing.

## Solution

The Recruitment scene's fade to black now leads to the Briefing scene, which is scripted from its first frame to its
last.

It is before dawn the same night. The screen fades in on the upper floor of Fennel's old lab in Striaton City: a bed
with the dream machine at its head, Alder at the window with his back to the room, Fennel working at the machine's
console, Burgh by the desk. Alder's two men walk the player and the Musharna in, and Alder sends the men away. He
comes over; the player backs off, and the Musharna drifts in front of them.

Alder apologises. To a player who was taken by force, for the Krookodile and the dragging, which he ordered and would
order again because there is no time; Burgh, who knew nothing of it, puts himself between them. To a player who went
willingly, for the secrecy and the hurry. Burgh says who they are. Alder explains that Team Plasma is gathering again
and that he, who knows how they were stopped, is losing his memory, and has already lost that. Fennel comes over to
the Musharna, which shies and then lets her, and says what it can do that no other can, how the memories work, and
that it stays behind at the machine. The player does not believe it.

Then Alder turns from the window and asks who the youngster is. Burgh goes to his side and tells him; Fennel looks
away. The player's next line is the first that is not hostile. They ask how the men knew about the debt; Alder says he
had the family looked into, is not proud of it, and promises to pay all of it himself. Fennel tells Alder she will not
start the machine on someone who has not agreed, and asks the player herself. The player steps forward and agrees.

The player goes to the bedside, the Musharna to the machine's tank, Fennel to the console. Alder asks the player to
bring back whatever they find as it was. The Musharna cries, the room shakes once, and the screen fades slowly to
white.

What follows the white is still a stand-in, since the first Stage is later work: the player fades in with control in
their bedroom, as today. The scene never plays again on that save, and the lab is an empty room afterwards.

The designer's build that starts a new game past the Recruitment scene starts it past both scenes.

## User Stories

The player, arriving:

1. As a player, I want the Recruitment scene's fade to black to lead somewhere new, so that being taken away has a
   destination.
2. As a player, I want a line saying that hours have passed before the lab appears, so that I know I was taken far.
3. As a player, I want the lab to be lit as before dawn whatever the console's clock says, so that it is the same
   night.
4. As a player, I want Alder, Burgh and Fennel to be in place when the screen fades in, so that nobody pops into view.
5. As a player, I want to see a bed with a large machine at its head as soon as the room appears, so that I wonder
   what it is for before anyone says.
6. As a player, I want Alder to be at the window with his back to the room, so that the man in charge is the last to
   look at me.
7. As a player, I want Fennel to be busy at the machine's console and Burgh to be waiting by the desk, so that each of
   the three is doing something of their own.
8. As a player, I want the two men to walk my character and the Musharna in from the stairs in single file, one ahead
   and one behind, so that I arrive as I left.
9. As a player, I want the room to be silent as I am brought in, so that I do not know yet whether these people are
   friends.
10. As a player, I want the first man to announce my character by name, so that I know I was expected.
11. As a player who refused, I want the second man to remark that I did not come quietly, so that the room learns it
    from him.
12. As a player, I want Alder to dismiss the men without turning round, so that I see they are his.
13. As a player, I want the men to leave by the stairs and not be seen again, so that the scene belongs to the four of
    us.
14. As a player, I want Alder to turn and walk up to my character, so that he comes to me.
15. As a player, I want my character to step back and the Musharna to drift in front of them, so that their fear and
    its loyalty are shown.

The player, hearing the apology:

16. As a player who was taken by force, I want my character to be frightened and angry and to say what the men did, so
    that the scene remembers my answer.
17. As a player who went willingly, I want my character to be wary and to ask about the help that was promised, so
    that the scene remembers my answer.
18. As a player who was taken by force, I want Burgh to learn of the Krookodile in front of me, to challenge Alder and
    to stand between us, so that I know one person in the room is on my side.
19. As a player who was taken by force, I want Fennel to turn round from the console for the first time when she hears
    it, so that I see she did not know either.
20. As a player who was taken by force, I want Alder to say that the order was his, that he is sorry and that he would
    give it again, so that the apology is honest.
21. As a player who went willingly, I want Alder to thank me for coming on a stranger's word and to apologise for the
    secrecy and the hurry, so that the apology fits what happened to me.
22. As a player, I want every line after the apology to be the same whichever way I came, so that the story is one
    story.
23. As a player, I want Burgh to say who Alder is and who he himself is, so that I am not left guessing at faces.
24. As a player, I want my character to doubt that a champion could need them, so that their scepticism is said.

The player, hearing the explanation:

25. As a player, I want quiet music to start when the explaining starts, so that the room's mood changes with it.
26. As a player, I want Alder to walk back to the window as he talks about Team Plasma, so that he is not a man
    standing still reciting.
27. As a player, I want to learn that Team Plasma is gathering again, from Alder and from something Burgh has seen
    himself, so that the threat has a witness.
28. As a player, I want Alder to say he knows how Plasma was stopped and then correct himself to "knew", so that the
    problem arrives in two words.
29. As a player, I want to learn that his memory is going piece by piece and that how Plasma was stopped is already
    gone, so that I know why he cannot simply tell someone.
30. As a player, I want to learn why nobody else has been told, so that the secrecy has a reason.
31. As a player, I want my character to ask what any of it has to do with them and their Musharna, so that the
    question I have is asked.
32. As a player, I want Fennel to introduce herself and walk over to the Musharna, so that the scientist enters the
    talk by moving into it.
33. As a player, I want the Musharna to shy away from her with a cry and then let her near, so that it is a character
    and not a prop.
34. As a player, I want Fennel to say what my Musharna can do that no other can, so that what the men hinted at is
    answered.
35. As a player, I want Fennel to say that each place Alder remembers is a memory I can walk through, so that I know
    what the game ahead is.
36. As a player, I want Fennel to say that the memory's broken pieces stand in the way as trainers and that beating
    enough of them mends it, so that battling has a meaning.
37. As a player, I want Fennel to say that a mended memory leaves a shard to bring back, so that I know what I am
    collecting.
38. As a player, I want Fennel to say that if all my Pokémon fall the memory starts over and I am unharmed, so that I
    know what losing costs.
39. As a player, I want Fennel to say I will not be Alder but will walk where he walked, so that I know I go in as
    myself.
40. As a player, I want Fennel to say the Musharna stays with her because it holds the way open, so that I know why it
    is not with me inside.
41. As a player, I want Fennel to use the story's words (memory, shard) and never the game's, so that the fiction
    holds.
42. As a player, I want no tutorial and no instructions in this scene, so that it stays a conversation.
43. As a player, I want my character still not to believe it once everything is explained, so that being told is not
    enough.

The player, changing their mind:

44. As a player, I want the music to stop dead at Alder's next line, so that I feel something has gone wrong before I
    understand it.
45. As a player, I want Alder to turn from the window and ask who my character is, as if they had just walked in, so
    that I see his memory fail and do not only hear of it.
46. As a player, I want Burgh to go to Alder's side and remind him gently, so that I see this is not the first time.
47. As a player, I want Alder to realise what has happened, so that he is not a fool about it.
48. As a player, I want Fennel to go back to her console and look away, so that I see what it costs the people around
    him.
49. As a player, I want Burgh to tell my character how fast it is getting worse, so that the urgency is given a
    number.
50. As a player, I want my character's next line to be the first that is not hostile, so that I see them begin to
    turn.
51. As a player, I want my character to ask how the men knew about the notices and the house, so that it is not let
    go.
52. As a player, I want Alder to admit he had my family looked into and to explain no further, so that I am given an
    answer and left with a question.
53. As a player, I want Burgh to react to hearing of the debt, so that I see he did not know of that either.
54. As a player, I want Alder to promise to pay all of the debt himself, so that I know who stands behind the offer.
55. As a player, I want Fennel to tell Alder she will not start the machine on someone who has not agreed, so that
    somebody draws a line.
56. As a player, I want Fennel to ask my character herself and to offer to see them home if they say no, so that
    agreeing is theirs to give.
57. As a player, I want my character to step forward by themselves for the first time and to agree in their own
    words, so that the scene ends on their decision and not on mine being overruled.
58. As a player, I want no yes or no window in this scene, so that I am not offered a second choice that changes
    nothing.
59. As a player, I want Alder to thank my character and catch himself on the words "I won't forget", so that the
    scene's last word on his illness is his own.

The player, going in:

60. As a player, I want a new piece of music from the agreement to the end, so that the dive has its own mood.
61. As a player, I want my character to walk to the bedside, the Musharna to go to the machine's tank and Fennel to
    her console, so that I see everyone take their place.
62. As a player, I want Alder to ask my character to bring back whatever they find as it was, and Burgh to look at
    him a moment too long, so that there is something to remember later.
63. As a player, I want Burgh to send my character off kindly, so that I leave with one friend in the room.
64. As a player, I want Fennel's last line to tell my character how to go under, so that the machine starts on her
    word.
65. As a player, I want the Musharna to cry, the room to shake once and the screen to fade slowly to white, so that
    going in feels like something happening to my character.
66. As a player, I want never to see anyone drawn standing where they should be lying, so that the bed is not made
    silly.
67. As a player, I want the music to fade with the screen, so that the scene ends cleanly.

The player, throughout and afterwards:

68. As a player, I want every line to come from a speech balloon pointing at who says it, my own character's
    included, so that I always know who is talking.
69. As a player, I want to be called by the name I entered, so that the scene is about me.
70. As a player, I want nothing in the scene to call my character a boy or a girl, so that the lines are right for
    either gender.
71. As a player of either gender, I want my own model in the scene, so that it is the character I chose.
72. As a player, I want sound effects only where something happens (the emotes, the stairs, the Musharna's cries, the
    shake), so that the scene is not noisy.
73. As a player, I want no way to skip the scene, so that I do not miss the story's premise by accident.
74. As a player, I want nobody to hand my character a Pokémon or talk about their team, so that the scene promises
    nothing the game has not decided.
75. As a player, I want to fade in with control in my bedroom after the white, so that I can play on while the first
    Stage does not exist.
76. As a player, I want the time of day to follow the clock again afterwards, so that the game is as it was.
77. As a player, I want the placeholder party, the Running Shoes, the field moves and every Fly destination to be
    there as they are now, so that the whole world is still open.
78. As a player, I want the scene never to play again on my save, so that the lab is an ordinary room later.
79. As a player who flies to Striaton afterwards, I want the lab to be empty and to play the town's own music, so
    that nothing contradicts the scene having ended.
80. As a player, I want to save after the scene, reset and continue in the same place with the scene still over, so
    that a game started this way is a normal save.
81. As a player with a save made in the bedroom before this scene existed, I want it to keep working and not to start
    the scene, so that an old save is not thrown into the middle of the story.

The designer:

82. As the stage designer, I want the build flag that starts a new game past the Recruitment scene to start it past
    the Briefing scene too, so that trying a change in the emulator stays quick.
83. As the stage designer, I want that build to leave exactly the state the two scenes leave, with the outcome
    recorded as went willingly, so that testing past them sees what a player sees.
84. As the stage designer, I want both scenes to play by default, so that the ROM I hand to someone tells the story.
85. As the stage designer, I want the Recruitment scene's recorded outcome to stay as it is after the Briefing scene,
    so that later scenes can read it too.
86. As the stage designer, I want every line of the scene in Gauntlet's text bank of the lab, so that I can rewrite
    the dialogue without touching a script.
87. As the stage designer, I want each piece of the scene's music to be a single value, so that I can change my mind
    after hearing it.
88. As the stage designer, I want Fennel's sprite to be a single value, so that a sprite drawn for her later replaces
    the scientist's in one place.
89. As the stage designer, I want the scene's scripts, text and C in Gauntlet's own files, with thin hooks in the
    game's code, so that merges from `main` touch little.
90. As the stage designer, I want the stage check and the reachability check to keep passing, so that the scene does
    not open a way for vanilla content to come back.
91. As the stage designer, I want an automated test that reads the built ROM's data and tells me that both outcomes
    of the Recruitment scene reach the lab, that each hears its own apology, and that both end in the same state, so
    that a later change that breaks any of it is caught without playing it through.
92. As the stage designer, I want that test to tell me that every tile an actor walks is walkable, so that nobody
    walks through the bed or a wall unnoticed.
93. As the stage designer, I want Striaton to stay outside any Stage, so that deciding its Stage waits until it is
    designed.
94. As the stage designer, I want the documents that describe the Recruitment scene's ending brought up to date, so
    that the next reader is not told the story stops at the bedroom.
95. As the stage designer, I want the branch to build with no compiler warnings, as every change on it must.

## Implementation Decisions

Where the scene sits:

- **Real world, no Stage.** The scene uses one zone, the upper floor of the old lab in Striaton City. Striaton is not
  a Stage and does not become one here. No Stage rule is in play.
- **Striaton, not Castelia.** Vanilla moved Fennel to a Castelia high-rise and left this lab to other people; Gauntlet
  owes that nothing. The Striaton room has the bed and the machine built into its map, and a secret is easier kept in
  a small town.
- **One floor.** The ground floor is never shown. The men and the player come from the stairs, and the men leave by
  them.

How the two scenes join:

- **A saved state of the Briefing scene's own,** a work of Gauntlet's with three values: not in play, to be played,
  played. It is found unused by the same search as Gauntlet's other works. The Recruitment scene's work keeps its
  outcome (went willingly, taken by force) for good; nothing overwrites it.
- **The Recruitment scene's ending changes in one place.** Once the screen is black it writes its outcome as before,
  sets the Briefing scene to be played, reserves the lab's arrival and changes the map to the lab, where it used to
  reserve the bedroom's arrival and go there.
- **The Briefing scene is that reserved arrival,** as the city's part of the Recruitment scene is the house's. It
  cannot run twice, since only the Recruitment scene's ending reserves it. A new game leaves its work at "not in
  play", and so does a save from before this work, which therefore never meets the scene.
- **The scene ends on the white screen** by setting its work to "played", reserving the bedroom's arrival and changing
  the map to the bedroom tile the Recruitment scene used. The bedroom's arrival, which now has this one caller, fades
  in from white.
- **The outcome is read once,** at the two places the lines differ: the arrival and apology (lines 2, 4, 5 and 7 to
  13), and Fennel's line about consent (54 or 55). Burgh's line 50 has the same words on both branches; whatever
  difference there is in his manner is staging. A work that is neither outcome is treated as went willingly.

How it is staged:

- **Actors created by the arrival script before it fades in,** as the city's part of the Recruitment scene creates
  its own: Alder, Burgh, Fennel, the two men and the Musharna. The lab's events hold none of them, no hide flag is
  needed, and the map change at the end leaves none behind, which is what makes the lab empty afterwards.
- **The blocking,** as agreed:
  1. Opening picture: Alder at the east window with his back to the room, Fennel at the machine's console, Burgh by
     the desk in the south-east.
  2. Arrival: the men walk the player and the Musharna from the stairs down the corridor to the middle of the floor,
     one man ahead and one behind. Alder dismisses them without turning; they go back to the stairs and are gone,
     with the stairs' sound. Alder turns and walks up. The player steps back, and the Musharna moves in front of them.
  3. The apology: on taken by force, Burgh crosses the room and stands between Alder and the player, and Fennel turns
     round from the console for the first time. On went willingly, neither moves.
  4. The explanation: Alder walks back toward the window as he explains. Fennel walks over to the Musharna, which
     backs off a tile with its cry, then holds still for her.
  5. The slip: Alder turns from the window. Burgh goes to his side. Fennel goes back to the console and faces it.
  6. The agreement: Fennel turns to Alder, then to the player. The player steps forward, the first movement they make
     by themselves in the scene.
  7. The dive: the player walks to the bedside and stops, the Musharna to the head of the bed by the machine's tank,
     Fennel to the console; Alder and Burgh stand back. Burgh turns to face Alder for a held moment after line 61.
- **Reactions are the engine's emotes** (exclamation mark, question mark, ellipsis), pauses, turning and stepping.
  There is no anger, sweat or heart emote, so those are carried by movement and by the lines.
- **Nobody lies down.** The game has no lying pose for the player or anyone else. The player stops at the bedside and
  the white fade comes before anyone would be shown in the bed. A lying sprite can be drawn later and added without
  changing the scene's shape.
- **The dive's effects** are the Musharna's cry, one shake of the camera and the slow white fade, with the music
  fading alongside. Both commands exist and Gauntlet has not used them before.
- **The Musharna is an actor of the scene only,** as in the Recruitment scene. It is not in the party before, during
  or after.
- **Speech.** Every line is a speech balloon on its speaker with no name shown, the player's included, as the
  Recruitment scene's lines outside are. The Musharna's two cries are balloons on the Musharna with its cry played,
  as its cry in the house is. A line too long for one balloon is split into consecutive balloons on the same speaker;
  the text bank holds each piece.
- **Line 0 is dropped** (amended on 2026-12-02, after the user's first emulator run). Ticket 01 put it in as a box
  over black, turning the Recruitment scene's black (the master brightness of both screens, which hides a box) into
  the field's other black (a brightness blend of every layer but BG1, where a box is drawn), as vanilla's Route 21
  does. In the emulator the screen stayed black at that point, with the box waiting for a key, so the lab now simply
  fades in from the city's black.
- **No choice.** There is no yes or no window and no menu in the scene.

Night:

- **Forced while the Briefing scene is to be played,** as it is while the Recruitment scene is to be played, with the
  same fixed hour and through the same function and hooks. The lab's lighting has a setting for each of night,
  morning, day and evening, so the hour shows indoors there. The Recruitment scene's ending sets the Briefing scene
  to be played on the black screen, and the Briefing scene's ending sets it to played on the white one, so the player
  never sees the light change. The bedroom then loads on the real clock.

Who is in it:

- **Alder and Burgh:** their own object codes, each with a walk in four directions.
- **Fennel:** the female scientist's object code, which is what vanilla itself shows as Fennel. The user's decision,
  given that she has no sprite of her own. It is a single value.
- **The two men:** the male clerk, as in the Recruitment scene. The one who talked there is the one who announces the
  player here.
- **The Musharna:** the object code the Recruitment scene named.
- **Not in it:** the Krookodile, Amanita, the parents.

Sound:

- **The lab's own music must not play.** The zone's music is the town's cheerful theme. While the Briefing scene is
  to be played, the lab's music is silence, through the same override of a zone's music that gives Aspertia its quiet
  track during the Recruitment scene. Afterwards the lab plays the town's theme as its header says.
- **Four parts,** each track a single value and a provisional pick for the user to judge by ear:

  | Part of the scene | Track | Where vanilla plays it |
  | --- | --- | --- |
  | The arrival and the apology (lines 0 to 17) | Silence | |
  | The explanation (lines 18 to 40) | `SEQ_BGM_E_N_SWAN` | N's scene in his castle |
  | The slip and the debt (lines 41 to 52) | Silence, cut dead on line 41 | |
  | The agreement to the white fade (lines 53 to 64) | `SEQ_BGM_D_01` | The Dreamyard |

  The alternative for the explanation is `SEQ_BGM_E_CHAMPION`, Alder's own theme in vanilla, if it does not sound too
  hearty for a man who is failing. Where the last track starts (at line 53, or only at line 60 with the dive) is
  judged by ear.
- **Sound effects:** the emotes' own, the stairs' sound as the men leave, the Musharna's two cries. Nothing else.

The dialogue, as agreed, for the user to edit. `{player}` is the entered name. **F** lines play only when the outcome
is taken by force, **W** only when it is went willingly:

0. (Dropped on 2026-12-02, after the user's first emulator run.) Hours later...
1. First man: Sir. {player}, and the Musharna.
2. F. Second man: This one didn't come quietly.
3. Alder, not turning: ...Thank you. That will be all.
4. F. Player: S-stay back! Where is this? What do you want with us?
5. W. Player: ...Where is this? They said someone here could help my family.
6. Alder: Easy. Nobody here will lay a hand on you. You have my word.
7. F. Player: Your word? Your men set three Krookodile on us!
8. F. Burgh: ...They did what?
9. F. Burgh: Alder. Tell me that isn't true.
10. F. Alder: It's true. I told them not to come back without {player}. That was my word, not theirs.
11. F. Alder: I'm sorry. Truly. And I would give the same order again. There isn't time to do this kindly.
12. W. Alder: You came because strangers asked, and gave you no reason. That took more nerve than I had any right to
    expect.
13. W. Alder: I'm sorry for the secrecy, and for the hour. There isn't time to do this properly.
14. Player: ...Who are you people?
15. Burgh: This is Alder. Unova's Champion, until he laid the title down.
16. Burgh: I'm Burgh. I keep the Gym in Castelia, and I paint. Tonight I seem to be the one who vouches for people.
17. Player: The Champion...? No. Why would the Champion need me?
18. Alder: Team Plasma is gathering again. Quietly, for now. It won't stay quiet.
19. Burgh: I've seen them myself, in the sewers under Castelia. More every week.
20. Alder: They were stopped once. I was there. I know how it was done.
21. Alder: ...I knew.
22. Player: What do you mean, you knew?
23. Alder: My memory is going, {player}. Not all at once. A name. A road. Then a whole year.
24. Alder: How Plasma was stopped is already gone. I reach for it, and there is nothing there.
25. Burgh: Nobody else knows. If Unova heard its Champion's mind was failing, Plasma would march tomorrow.
26. Player: ...I'm sorry. But what does any of that have to do with me? Or my Musharna?
27. Fennel: That part is mine to explain. I'm Fennel. I study dreams.
28. Musharna, shying from her: Munnaa...!
29. Fennel: I won't hurt it. May I?
30. Fennel: Every Musharna's mist shows dreams. You watch them like pictures on a wall.
31. Fennel: Yours is different. Its mist doesn't show a dream. It opens one, and a person can walk in wide awake.
32. Fennel: I have looked for one like it for years. I had begun to think there wasn't one.
33. Player: Walk in... to what?
34. Fennel: To his memories. Each place he remembers is a memory you can walk through.
35. Fennel: Its broken pieces will stand in your way, as trainers. Beat enough of them and the memory mends.
36. Fennel: A mended memory leaves a shard. Bring it back, and that piece of him comes back with it.
37. Fennel: If all your Pokémon fall, the memory collapses and starts over. You wake at its edge, unharmed.
38. Fennel: You won't be him. You'll be walking where he walked.
39. Fennel: Your Musharna stays here with me. It can't go in. It's what holds the door open.
40. Player: You expect me to believe this? That a Champion just... forgets?
41. Alder, turning from the window: ...Burgh. Who's the youngster? Have they come about the machine?
42. Player: ...What?
43. Burgh, at his side: This is {player}, Alder. You sent for them. We've been talking a while now.
44. Alder: ...{player}. Yes. Of course.
45. Alder: ...It happened again, didn't it.
46. Burgh, to the player: That's the third time tonight. Last month it was once a week.
47. Player: ...I didn't know. I'm sorry.
48. Player: Your men knew about my parents. The notices. The house. How?
49. Alder: I had your family looked into. I'm not proud of it.
50. Burgh: ...Looked into?
51. Alder: Help me, and the debt is paid. All of it, by my own hand.
52. Alder: That's a promise. I have few enough left that I can still keep.
53. Fennel: Alder. Before anything else.
54. F. Fennel: I was told {player} had agreed to this. I won't start the machine on someone who was dragged here.
55. W. Fennel: I was told {player} knew what they'd be asked. I won't start the machine on someone who didn't.
56. Fennel, to the player: So I'm asking, since nobody else did. If you say no, I'll see you home myself.
57. Player, stepping forward: ...My parents can't lose the house. And he really doesn't remember.
58. Player: ...All right. I'll do it. Tell me what to do.
59. Alder: Thank you. I won't forget... I'll try not to forget this.
60. Fennel: Stand by the bed. Musharna, up here by the tank, please.
61. Alder: {player}. Whatever you find in there, bring it back as it was. All of it.
62. Burgh: Go carefully. And come back and tell me what it looks like. I'd like to paint it.
63. Fennel: Starting now. Breathe slowly. Don't fight the mist.
64. Musharna: Munnaa...

The designer's switch:

- **The same flag of the configure step, with its name unchanged,** now starts a new game past both scenes: in the
  bedroom with control, the Recruitment scene's work at went willingly, the Briefing scene's at played, the scenes'
  actors hidden, the real clock. No second flag, and no skip inside the game.

Where the work goes:

- The lab's Gauntlet script file and text bank, which exist and are empty; the ending of the Recruitment scene's city
  script and the bedroom's arrival; the new game's setup script, for the designer's switch; Gauntlet's own C for the
  night and for the zone's music, with no new hook in the game's code; a constants header for the scene's state, its
  music and Fennel's sprite, beside the Recruitment scene's.
- The scripts document is brought up to date where it describes the Recruitment scene's ending, and gains the
  Briefing scene. Its sentence saying that the designer's switch ends "with taken by force" is wrong today (the
  script and the same document a few lines earlier say went willingly) and is put right with it. The stages document
  follows where it says what a new game leads to.

## Testing Decisions

A good test here checks what a player or the designer can observe: that either way out of the Recruitment scene leads
into the Briefing scene, that each hears the apology meant for it, that both end in the same playable state, that the
scene does not come back. It does not check which commands a script uses, how many balloons a line was split into, or
which tiles the actors stand on.

Three seams, all of which exist, agreed with the user:

- **The built ROM, by hand,** which is the only place staging, timing, light and sound can be judged, through
  `./melon-run.sh` at a new game. The checklist:
  1. After the Recruitment scene's fade, "Hours later..." is readable over black, or is absent.
  2. The lab fades in lit as at night with the console's clock set to midday, in silence, with Alder at the window,
     Fennel at the console and Burgh by the desk already in place.
  3. The men walk the player and the Musharna in, the first man speaks, Alder dismisses them, and they leave by the
     stairs.
  4. Taken by force: lines 2, 4 and 7 to 11 play, Burgh crosses to stand between Alder and the player, Fennel turns
     round.
  5. Went willingly, on a second new game: lines 5, 12 and 13 play and nobody crosses the room.
  6. The explanation's music starts at line 18; Alder paces to the window; Fennel walks to the Musharna, which shies
     and cries, then stays.
  7. The music cuts at line 41; Burgh goes to Alder's side; Fennel returns to the console.
  8. The player steps forward before line 57.
  9. The last track starts; the player stops at the bedside, the Musharna by the tank, Fennel at the console; the
     Musharna cries, the room shakes once, and the screen and the music fade to white.
  10. Every balloon points at its speaker and is readable where it sits, with nobody hidden under one.
  11. Nobody walks through the bed, the machine, the desk, a wall or another actor.
  12. After the white: the bedroom, with control, on the real clock; the placeholder party and the Fly destinations
      as before.
  13. Flying to Striaton and entering the lab finds it empty, with the town's music, and starts nothing. Nor does
      saving, resetting and continuing.
  14. Both genders: the player's model matches the choice, and no line is wrong for either.
  15. A ROM built with the designer's flag starts a new game in the state of item 12.
- **The built data, automated,** in the test that already plays a new game on the built data along every branch. It
  needs a build and skips without one. It is extended to follow the new game through both scenes and checks: that
  both of the Recruitment scene's answers lead to the lab's zone and start the Briefing scene there; that the
  taken-by-force way through shows the F lines and none of the W lines, and the went-willingly way the reverse; that
  every way through shows every shared line, in order, with the text bank's words matching this spec's; that every way
  through ends in the bedroom with the Briefing scene played and the Recruitment scene's outcome unchanged; that
  nothing reserves or starts the Briefing scene from that end state; that no actor of the scene is in the lab's events
  afterwards; that every tile an actor steps on is walkable on the lab's terrain; and that the lab's music is silence
  while the scene is to be played and the town's own otherwise. On a build with the designer's flag it checks that the
  new game's state equals the state the two scenes leave. The checks of the Recruitment scene that assume its ending
  goes to the bedroom follow the new ending. The test of the forced night is extended to the Briefing scene's state.
- **The build's own checks, unchanged:** the stage check (every reserved arrival is an entry of the destination's
  Gauntlet file), the reachability check, the packers (a label or a message name that does not exist stops the build)
  and the compile of every file with no warnings.

Prior art: the Recruitment scene's test and its night test in `tools/gauntlet`, the new game's test beside them, and
the emulator checklist of `.scratch/recruitment-scene/`.

## Out of Scope

- The first Stage, and what the player sees on the other side of the white. The return to the bedroom is a stand-in
  for it.
- The starting party. Nobody gives the player a Pokémon, and the placeholder stays.
- The Musharna as a party Pokémon.
- A sprite drawn for Fennel, and a lying pose for the player or anyone else.
- The lab, Striaton and the three characters outside this scene: nothing to talk to, no return visit, no scene on
  coming back from a memory.
- Who the debt is owed to, what caused it, and how Alder wronged the family.
- Any consequence of the Recruitment scene's outcome beyond the lines listed here.
- A choice in this scene, a skip for players, and replaying it.
- Striaton as a Stage.
- The service NPCs. None of the three in this room is one.
- Changes to the Recruitment scene other than where its fade leads.
- White 2.

## Further Notes

- **This changes the Recruitment scene's spec** in one decision: its fade to black no longer leads to the bedroom
  stand-in but to this scene, which ends in that stand-in. That spec's words "the firm" and "the firm's men" are
  history; `GLOSSARY.md` and `BRAINSTORM.md` now say **Alder's men** and that there is no firm.
- **The men repeated the parents' words** in the Recruitment scene (the notices, the end of the month, the house),
  and this scene does not explain how. Line 49 is as far as it goes, deliberately: `BRAINSTORM.md` still holds how
  Alder wronged the family as undecided.
- **Line 37 mentions the player's Pokémon** and nothing else in the scene does. The user approved both that line and
  that the scene says nothing about the party; the line states a rule and gives or promises nothing.
- **Lines 25 and 46 were added in the draft,** to carry why it is a secret and to make the slip land. They are the
  user's to cut.
- **Checked in the tree on 2026-12-02:**
  - The lab's upper floor is one zone with one warp, the stairs in its north-east. Its Gauntlet script file, map
    script file and text bank are empty and its events hold only the warp.
  - The room, 16 by 8 tiles with 63 walkable. `#` is a wall or furniture, `M` the machine, `B` the bed, `P` the
    console beside it, `S` the stairs. A narrow corridor runs south from the stairs into the wider floor; the desk
    with two stools is in the south-east; bookcases stand along the north-west wall.

    ```
        0123456789012345
      2 #########SS....#
      3 ###########....#
      4 #####MMMM...####
      5 #...MMMM....####
      6 #....BBP.......#
      7 ###..BB........#
      8 ##..........#..#
      9 ###............#
    ```

  - The bed and the machine are part of the map's mesh, read from its geometry and material names: a bed with rails
    and a pillow at its north end, and behind it a machine more than three tiles tall with a tank. Nobody has looked
    at them rendered.
  - The walkable tiles beside the bed are two to its west, one to its east below the console, and two at its foot.
  - Alder's and Burgh's object codes are placed by vanilla on those characters; Fennel in vanilla is the female
    scientist's code, in Castelia.
  - White fades and a camera shake exist among the script commands; vanilla uses both.
  - The lab's lighting set has four distinct settings by time of day.
  - The forced night asks only whether the Recruitment scene is to be played, with no test of the zone, and the
    music override handles only Aspertia City.
- **Not checked, to watch in the emulator:**
  - That a box is readable over a black screen (line 0).
  - How the bed and the machine look on screen, and whether the bedside reads as the place to stand.
  - That balloons sit well in so small a room, with the camera held inside the room's bounds.
  - That the camera shake reads as the machine starting and not as an earthquake; its strength is tuned by eye.
  - Alder's sprite has three frames beyond a four-direction walk, whose pose nobody has identified.
  - That those who follow the player in from the stairs can appear there one at a time without popping; the corridor
    is the only way in, and the stairs' own tiles are not walkable.
- **Four choices are the user's, by eye and ear in the emulator,** and do not block the work: the two pieces of music,
  where the last one starts, and the strength of the shake.
- **Fennel never says "stage",** and no line names a game mechanic. `GLOSSARY.md` keeps "memory" as the story's word
  for a **Stage** and "shard" is the story's short form of **Memory Shard**.
