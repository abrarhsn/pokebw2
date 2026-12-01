# 01: Movement action names match the engine's table

**What to build:** A movement action's name says what the action does. Today every name from the value 44 up stands
for the action two entries earlier, because the engine's table of actions has two jumps in place, at 44 and 48, that
the constants' list leaves out. The exclamation emote is the value 75, which the list calls a six-frame walk down,
and vanilla's scripts use that value before every surprised line. The jumps in place, the waits, the emotes and the
hidden and facing-lock flags are all past 44, and the Recruitment scene needs most of them.

This is a fix to the decompilation, so it is `main`'s work, done in the main checkout under `main`'s rules and
published there, and it reaches the `gauntlet` branch by a merge. It is a ticket here because tickets 04, 05 and 06
write emotes, jumps and waits: written under today's names, the later fix would change what those scripts do with no
conflict to warn anyone.

The list gains the two missing actions and every name from 44 up moves to its true value. Every script's movement
data is rewritten in the same change so that each action keeps its value, which is what keeps both ROMs byte for
byte. The names already right, below 44, do not change. Where the engine's table names an action the list never had
(the six-frame dashes), it gets a name too.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

- [ ] Every name in the list of movement actions has the value of the engine's table entry it describes, checked
      entry by entry over the whole table, not only past 44.
- [ ] The two jumps in place that were missing have names, and so does every other entry of the table that had none.
- [ ] The exclamation, question, music note and ellipsis emotes, the jumps in place, the waits and the hidden flag's
      actions each read correctly in a vanilla script that is known to use them (Bianca's surprise at the outlook
      reads as an exclamation emote).
- [ ] Both ROMs build byte for byte, with no compiler warnings, as every change on `main` must.
- [ ] The scripts' documentation says nothing that the change made wrong.
- [ ] The change is published on `main` and merged into `gauntlet`, and the `gauntlet` branch builds after the
      merge; any Gauntlet script that used a moved name is corrected in the merge.
