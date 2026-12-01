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

**Status:** resolved

- [x] Every name in the list of movement actions has the value of the engine's table entry it describes, checked
      entry by entry over the whole table, not only past 44.
- [x] The two jumps in place that were missing have names, and so does every other entry of the table that had none.
- [x] The exclamation, question, music note and ellipsis emotes, the jumps in place, the waits and the hidden flag's
      actions each read correctly in a vanilla script that is known to use them (Bianca's surprise at the outlook
      reads as an exclamation emote).
- [x] Both ROMs build byte for byte, with no compiler warnings, as every change on `main` must.
- [x] The scripts' documentation says nothing that the change made wrong.
- [x] The change is published on `main` and merged into `gauntlet`, and the `gauntlet` branch builds after the
      merge; any Gauntlet script that used a moved name is corrected in the merge.

## Comments

### 2026-12-01, the implementer of ticket 01

Published on `main` as `884bca6624` ("Give the movement actions the values of their tables").

What changed: `include/constants/movements.h` gains `MOVEMENT_STAY_JUMP_UP_16F` (44) and `MOVEMENT_STAY_JUMP_UP_8F`
(48), every name from 44 up moves two values up, and the last two entries of the table, which scripts wrote as the bare
numbers 191 and 192, are `MOVEMENT_SET_ANIM10_3` and `MOVEMENT_DRAW_READY_WAIT_INIT13`. The table has 193 entries
(0-192) and every one has exactly one name now; no entry was left unnamed (the six-frame dashes were named already, at
the wrong values, and are 163-166). The real values: `!` 75, `?` 159, music note 160, `…` 161, jumps in place 16F
44-47 and 8F 48-51, waits 1/2/4/8/15/16/32F 60-66, rise/fall 67/68, set/clear hidden 69/70, set/clear facing lock
71/72. 184 vanilla scripts were rewritten in one pass by a one-off script (each old name became the name that now has
its old value; 1315 lines), so every script keeps its bytes. No C code uses these names (the `MOVEMENT_FLAG_*`
constants in C are another family and were not touched). `docs/scripts.md` now says each name has its table's index.

How it was verified: a new test, `tools/script/test_movements.py` (`.venv/bin/python -m unittest
tools.script.test_movements`), checks every name against the entry of `ACTOR_ACTION_COMMAND_TABLES` at its value and
that every entry has one name; it failed before the fix and passes after. `ninja` builds both ROMs and both SHA1s match
(`sha1sum -c b2_us.sha1 w2_us.sha1`: OK, after merging `origin/main`); `compile_all.py` compiles 3584 of 3584 with no
warnings. Spot checks read right: `AspertiaCity_Movement_BiancaOutlook_Npc254_1` is `MOVEMENT_EXCLAMATION_MARK`, and
Bianca's Pokédex and reunion scenes show `QUESTION_MARK`, `ELLIPSIS` and `MUSIC_NOTE`. The test is not in CI (the
repository's other tool tests aren't either).

For the gauntlet merge: four Gauntlet scripts use moved names and must be rewritten in the merge, or they change what
they do with no conflict:

- `res/field/scripts/gauntlet_castelia_city_gym.s` (30 actions: emote, waits, jumps, the flags)
- `res/field/scripts/gauntlet_castelia_city_gym_2.s` (8: jumps, set facing lock)
- `res/field/scripts/gauntlet_gear_station_9.s` (43: waits, set/clear facing lock)
- `res/field/scripts/gauntlet_nimbasa_city_17.s` (3: jumps)

`/private/tmp/claude-502/-Users-abrhsn-pokebw2--claude-worktrees-gauntlet/d4bf6b59-1177-4355-b4a3-62f5359f8d15/scratchpad/rename_moved_movements.py`
rewrites them in one pass (run it once, from the worktree's root, with the four paths; its map is `moved.json` beside
it); checked against `origin/gauntlet`, it keeps every action's value in all four. No other file the gauntlet branch
added or changed uses a moved name or a bare 191/192. Ticket 04-06's scripts should be written under the new names.

Merged into `gauntlet` on 2026-12-01 with the four scripts rewritten by that script; after the merge every one of
the 2519 built scripts (`build/b2_us/res/field/scripts/*.bin`, Gauntlet's and vanilla's) is byte for byte the one built
before it, and `ninja`, `compile_all.py` and the `tools/gauntlet` tests pass.
