# Gauntlet

The language of Gauntlet, the stage-based ROM hack of Pokémon Black 2 built on this decompilation. It names the hack's
own concepts and keeps them apart from the engine's words for similar things.

## Language

### Stages

**Stage**:
One fixed, hand-built unit of play: a city, a route or a cave, made of one or more **Zones**. It has one entrance, one
**Memory Shard** and a gated exit.
_Avoid_: Level, area (the engine's word for a set of map textures and models), memory (the story's word for it)

**Zone**:
The engine's unit of map: one place with its own header, events, scripts and text. A **Stage** groups the zones that
belong together, such as a city with its interiors.
_Avoid_: Map, area, room

**Memory Shard**:
The proof that a **Stage** is **Cleared**. Each stage has exactly one; it is kept for good and never spent, and the
shards held are the player's progress count.
_Avoid_: Key, badge, clear flag

**Cleared**:
The state of a **Stage** whose **Memory Shard** has been earned. Its exit stays open from then on.
_Avoid_: Completed, finished, beaten

**Whiteout**:
Losing a battle with no Pokémon left. It returns the player to the entrance of the **Stage** with everything as it was
on entering.
_Avoid_: Blackout, game over, death

**Vanilla**:
Anything that is the original game's and not Gauntlet's: a script, an NPC, a rule.
_Avoid_: Stock, original, base game

**Blank canvas**:
A **Stage** whose **Vanilla** content has been taken out of play, leaving its maps and doors ready for Gauntlet's own
NPCs, scripts and dialogue.
_Avoid_: Empty stage, wiped zone

### Starting a game

**New game opening**:
Everything a player sees between choosing New Game and the start of the **Recruitment scene**: choosing a gender,
entering a name, and the fade into the scene.
_Avoid_: Intro, prologue, opening demo

**Recruitment scene**:
The scripted scene that opens the story, in the **Real world**: the player overhears their parents' debt, walks out
into the night, and leaves with **Alder's men**, willingly or by force. It follows the **New game opening** and ends
in a fade to black.
_Avoid_: Opening scene, opening cutscene, intro, prologue

**Briefing scene**:
The scripted scene that follows the **Recruitment scene**, in the **Real world**: in Fennel's old lab in Striaton
City, Alder, Burgh and Fennel tell the player what is wrong with Alder and what is asked of them, and the player
agrees. It ends in a fade to white as the **Dream machine** starts.
_Avoid_: Lab scene, second cutscene, explanation scene

### Debugging

**Debug mode**:
A game started by answering Yes to the question asked before the **New game opening**. It skips the opening and both
scenes and starts on the **Debug island**. It is the designer's tool, not part of the story, and a build for players
does not ask the question.
_Avoid_: Dev mode, test mode, cheat mode

**Debug island**:
The **Zone** a **Debug mode** game starts in, flat and empty, where mechanics are tried. It is not a **Stage**: it has
no **Memory Shard**, no exit and no **Whiteout**.
_Avoid_: Test map, debug room, sandbox

**Sparring Pokémon**:
One of the Pokémon that stand on the **Debug island** to be talked to and fought any number of times. Each is one
fixed Pokémon with one fixed set, and is neither a trainer of any tier nor a wild Pokémon.
_Avoid_: Training dummy, test Pokémon, wild Pokémon

### The story's world

**Real world**:
Unova as the player lives in it, outside Alder's memories. No **Stage** is played there, even where it uses the same
**Zones** as one.
_Avoid_: Present day, overworld, outside world

**Dream machine**:
Fennel's device, which with the player's Musharna lets a waking person walk through Alder's memories.
_Avoid_: Memory machine, the device, the firm's machine

**Alder's men**:
The two men in suits who bring the player to Alder. They answer to him alone; no firm stands behind them.
_Avoid_: The firm's men, the businessmen, the suits

### Trainers

**Fodder trainer**:
A regular trainer with a simple team of one to three Pokémon. The lowest tier.
_Avoid_: Route trainer, grunt, mook

**Elite trainer**:
A tougher trainer with a full, planned team. The tier above the **Fodder trainer**.
_Avoid_: Ace, veteran (trainer classes, not tiers)

**Required trainer**:
A **Fodder trainer** or an **Elite trainer** of a **Stage**. Beating 80% of them, rounded up, is what the stage's
**Memory Shard** depends on.
_Avoid_: Mandatory trainer, main trainer

**Boss**:
The trainer at the end of a **Stage** that has one, such as a gym leader. Beating it earns the **Memory Shard**; it
is not a **Required trainer** and cannot be fought until enough of them are beaten.
_Avoid_: Gym leader (one kind of boss), final trainer

**Hidden challenge trainer**:
A secret trainer, harder than the rest of the **Stage**, who guards a reward. Never a **Required trainer**.
_Avoid_: Secret boss, optional trainer

**Trainer variant**:
The way a trainer fights: one recognisable behaviour with one way to beat it, such as a Rusher or a Wall. It sits
alongside the trainer's tier and has nothing to do with a **Move variant**.
_Avoid_: Variant (alone), fight style, enemy type

### Moves

**Move Maestro**:
The service NPC who teaches a move directly to one Pokémon for Heart Scales, as a **Base move** or as one of its
**Move variants**.
_Avoid_: Move tutor, move relearner, move reminder (vanilla's NPCs), move shop

**Base move**:
A move as it is with no **Move variant** applied. It is the "before" of every comparison with a **Move variant**.
_Avoid_: Original move, normal move, vanilla move (a base move may itself differ from **Vanilla**)

**Move variant**:
One altered version of a **Base move**, such as more power for less accuracy, chosen when the move is learned. Each
move has its own list of them, which may be shorter than another's.
_Avoid_: Variant (alone), move upgrade, alternate move
