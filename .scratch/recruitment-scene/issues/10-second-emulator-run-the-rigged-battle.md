# 10: The user's second emulator run: no yes, a rigged battle, the drag to the gate

**What to build:** The spec's section "Amended after the user's second emulator run", in full: two ways of saying no,
three Krookodile walking up into view, a rigged triple battle of the player's Musharna alone against them that is
lost without whiting out, the drag to the gate to Route 19, and the music and box fixes in the house and the city.

Facts found while grilling (from the code; the "inferred" ones need the emulator):

- `OBJ_CODE_POKEMON_KROOKODILE` exists (walking sprite). Sandile and Krokorok have none.
- `CallTrainerBattle trainer, 0, 1`: flag 1 is no blackout and no money lost; the script then runs
  `CallTrainerBattleEnd` and `TrainerBattleIsVictory`. Vanilla's first rival battle (`aspertia_city.s:804-833`) is the
  pattern. The battle style comes from the trainer's data (`BTL_STYLE_TRIPLE`; `team_plasma_shadow_6.json` is a triple
  trainer with moves). Trainers are `res/trainers/data/<name>.json`, numbered by `generated/trainers.txt`; many vanilla
  ids are unused by Gauntlet. A triple battle is against one trainer only.
- The battle copies the player's party in (`BattleSetup_LoadPlayerParty`) and, after a trainer battle, back out
  (`battle_event_battle_return.c:191-193`). `BattleSetup_SetParty` and the capture demo's `PokemonParty_CreateTempPkm`
  show how a temporary party is built. So the Musharna-only party needs Gauntlet C: a thin `// Gauntlet:` hook, its
  logic in `src/gauntlet/`.
- The intro text is "You are challenged by\n{class} {name}!" (`res/text/system/0019.txt:8`); make it read as a
  stranger without the word "Clerk" (a class name of Gauntlet's, or the nearest the text allows).
- Battle music follows the trainer's class; the default is wanted.
- No party-size check stops a scripted triple battle, but whether it starts properly with one Pokémon is unverified:
  build the triple, and make the single-battle fallback a one-line change, noted for the user.
- Whether actors made with `ActorNew` survive a battle is unverified; recreate them after the battle if not.
- The route from the talk (top of the upper stairs, x 36-38) to the gate (warp 0, x 52-54 z 710): down the stairs to
  the terrace row z 725, east through the one-tile lower stair (x 42-45), then to the gate. Check every tile on the
  terrain; the existing test checks that every actor of the city stands on walkable tiles.

**Blocked by:** None (can start immediately).

**Status:** ready-for-human

- [x] The house's theme plays through the whole house part; the quiet track starts outside and plays through line 14;
      the tense track starts when the men come on screen.
- [x] The through-the-wall lines make the advance sound; the house's Musharna cry is a balloon on the Musharna.
- [x] The two-item menu replaces yes/no; both items lead to lines 32 and 33; no yes ending remains.
- [x] Three ball sounds off screen, then three Krookodile walk up into view to the player's left, right, and behind the
      Musharna, which has backed away behind the player; every actor on a walkable tile.
- [x] The triple battle: the player has only the Musharna (level 20, the four moves), the stranger has three
      Krookodile (level 30, the four moves); losing does not white out or cost money and the script goes on.
- [x] After the battle the player's real party is exactly as before, checked by a test where the built data allows.
- [x] Line 34, then the drag to the gate as the spec says, black as they reach its door, then the bedroom.
- [x] The outcome is always "taken by force", and the designer's switch records the same.
- [x] The built-data test covers the menu's two ways, the battle's trainer data, the outcome and the new staging's
      tiles; the stage and reachability checks and every `tools/gauntlet` test pass on both builds; no warnings.

**For the user to confirm in the emulator**, from a new game:

- [ ] The house's music, the advance sounds, the balloon cry.
- [ ] The men's music starts as they appear.
- [ ] The menu, the Krookodile walking in, the battle starting as a triple with only the Musharna.
- [ ] Losing goes back to the field with no whiteout; the party afterwards is the placeholder party, unhurt.
- [ ] The drag reads as a drag, and the fade lands at the gate.

## Comments

### 2026-12-01, the implementer of ticket 10

Built on `rs-10`, merged with `gauntlet`'s tip, not pushed.

What was built:

- **The house.** It no longer touches the music, so its own theme plays through the whole house part. The quiet track
  is Aspertia's own music while the scene is to be played (`gauntlet_music.c`, unchanged), so the map change out of
  the door starts it. Every `LastKeyWait` in the house is now `MessageWaitAdvance`, vanilla's wait on a last box:
  `LastKeyWait` waits silently, while `MessageWaitAdvance` plays `SEQ_SE_MESSAGE` and draws the cursor. That covers the
  parents' balloons too, which used the same silent wait. The Musharna's cry is a balloon on actor 2 that reads
  "Munnaa...".
- **The tense track** now starts after line 14, at the player's '!' as they turn and walk back, while the men come on
  screen. The men walk up quietly.
- **The menu.** `ListMenuAnchorTopRight 31, 13, 0, 0, 0x8010` with the spec's two items, which have no Yes. Its flag 0
  means B doesn't close it. Line 29 stays open over it. Both items go on to lines 32 and 33. The yes ending, its two
  lines and their texts are gone.
- **The Krookodile.** After line 33 the Musharna backs away to (37, 715). The second man steps from (38, 717) in
  front of the first, to (37, 717), so that both sides of the stairs are free. Then three times: `SEQ_SE_BOWA2`, an
  `ActorNew` on the terrace out of view, and the Krookodile's cry. The three are left (36, 725), right (38, 725) and
  back (36, 724). Then they walk up: left to (36, 716), right to (38, 716), and back up x 36 and round to (37, 714),
  behind the Musharna. The player looks left, then right, and jumps with the '!' (the old Machamp movement).
- **The battle.** `CallTrainerBattle TRAINER_GAUNTLET_RECRUITMENT_SCENE_STRANGER, 0, 1`, then `CallTrainerBattleEnd`
  (which fades back in), and the script goes on whatever the result. The trainer was the unused `TRAINER_NO_DATA_616`,
  renamed with `rename_constant.py`. Its data is `res/trainers/data/gauntlet_recruitment_scene_stranger.json`:
  `BTL_STYLE_TRIPLE`, class `TRAINER_CLASS_CLERK_M_67` (the suited man's sprite, with default trainer music), three
  Krookodile at level 30 with Crunch, Earthquake, Taunt and Protect, money 0, and a TRMSG_LOSE line of "...", which I
  made up and you may edit.
- **The intro text.** The battle's only intro is `{class} {name}`, with the space between them hard-coded in the
  message, so "a stranger" can only be written as two words. I renamed the clerk class's display name
  (`res/trainers/classes/clerk_m_67.json`, was "Clerk ⑭") to **"Mysterious"**, with the trainer named **"Stranger"**.
  It reads "You are challenged by / Mysterious Stranger!", then "Mysterious Stranger sent out Krookodile, …" and
  "…lost against Mysterious Stranger!". This is your call. The class was used only by vanilla's clerks and the Battle
  Subway's clerks, which Gauntlet doesn't use. "a" plus "stranger" would read exactly as the spec, but every
  "{class} {name} sent out…" would then start in lower case.
- **The Musharna-only party** is in Gauntlet's C, `src/gauntlet/gauntlet_battle.c` (in ARM9 main), with two one-line
  `// Gauntlet:` hooks:
  - `EventTrainerBattleCall_Create` (`field/event/event_battle.c`), after `BattleSetup_SetTrainerLocal`: for this
    trainer only, it replaces the battle's copy of the player's party with one Musharna at level 20 with Psychic,
    Rest, Calm Mind and Shadow Ball. The Musharna has the player's ID and their name as its trainer, so that it obeys
    at level 20.
  - The battle's return (`battle/battle_event_battle_return.c`): the trainer battle's copy-back block (level-up check,
    party copy, Pokérus, pickup, forms, money) is skipped when `GauntletBattle_KeepsPlayerParty` says the battle's
    party was Gauntlet's.
- **The drag.** Line 34, then the Musharna's cry in the cry box, then seven movement lists that run together. I
  checked them tick by tick with a scratch simulation: no two actors ever share a tile, and every tile is walkable.
  The men lead down lane 37. The left and right Krookodile walk beside the player down the stairs, then the group goes
  single file along the one-tile row z 725 from x 39 to 45, in the order first man, second man, right Krookodile,
  player, left Krookodile, Musharna, back Krookodile. It ends with a Krookodile at each side again up x 52 to 54.
  Everyone moves one tile per 8 frames, and the player and the Musharna are dragged with the animation paused and
  their facing locked away from the way they're going. The first man stops at (53, 711), below the gate's door, 37
  tiles on. The screen fades after `VMSleep 270`, then the outcome is written and the map changes.
- **The outcome** is always "taken by force", and the designer's switch now writes the same.

Checked: `python3 configure.py && ninja` (stage and reachability checks pass); `compile_all.py --version b2_us`
compiles 1797 of 1797 files with no warnings; check_style and clang-format are clean on the changed C. Every
`tools/gauntlet` test passes: 140, 4 skipped. With `configure.py --skip-recruitment-scene` they pass too, 3 skipped,
including `PastTheScene`, then I configured again without it and ran `ninja`. The built-data test now follows list
menus and trainer battles. It checks:

- the menu's two items against the spec's words, and that both are ways through;
- every way through ends taken by force;
- the men's two lines, then three balls each followed by a Krookodile's cry, then the battle;
- one battle with the no-blackout flag;
- the trainer's data;
- the battle coming between line 33 and line 34;
- where the Krookodile stand at the battle;
- the first man at the gate's door when the map changes, with everyone else close behind;
- no two actors on one tile at any line, at the battle or at the map change;
- every tile walkable;
- no music event in the house, and the tense track between line 14 and the next line;
- every box waits with the advance sound;
- both of the Musharna's cries.

Not verified, because they need C or the emulator:

- **The real party being untouched.** The built data can't show it, so this comes from reading the code.
- **A triple battle with one Pokémon.** The fallback is one line: in
  `res/trainers/data/gauntlet_recruitment_scene_stranger.json`, change `"battle_style": "BTL_STYLE_TRIPLE"` to
  `"BTL_STYLE_SINGLE"`. The script reads the style from the trainer's data, so nothing else changes. The test's
  `test_the_battle_is_a_triple…` would then need its expected style changed too.
- **The scene's actors surviving the battle.** I assumed `ActorNew` actors do, since the actor system lives in the
  game data and vanilla scripts move their actors after battles. None are recreated.
- **The length of `FadeOutBlackQ`**, which sets when the screen goes black.

For the user to look at in the emulator, from a new game:

1. The house's theme plays until the door, and the quiet track starts outside, not before.
2. The two lines through the wall, the parents' balloons and Mom's lines each make the advance sound, with a cursor.
3. The Musharna's cry in the house is a balloon on it.
4. The tense track starts as the player turns from the rail and the men come into view.
5. The menu: where it sits (x 31, row 13, right-anchored, below the balloon at the top), whether the long item fits,
   and that B doesn't close it.
6. The Krookodile: whether the spawn tiles z 724 and 725 are really off screen (they're 8 and 9 rows below the
   player), whether they walk up cleanly beside the men, and the second man's step in front of the first.
7. The battle starts as a triple with only the Musharna: where it stands, and that it obeys. The intro reads
   "Mysterious Stranger", with the suited man's sprite and the usual trainer music.
8. Losing: back to the field with no whiteout and no money lost, the actors still in place, and the tense track back.
9. Afterwards, the placeholder party (the three starters) is exactly as before.
10. Line 34, then the cry box, then the drag: whether it reads as a drag, whether the dragged walk with a paused
    animation and locked facing looks right at the turns, and whether the screen is black as the first man reaches
    the gate. To make it black earlier or later, change the `VMSleep 270` before `FadeOutBlackQ`.
11. A ROM of the designer's switch starts in the bedroom as before.

### 2026-12-01, the fixer of the user's emulator findings on ticket 10

Built on `rs-10b`, merged with `gauntlet`'s tip, not pushed.

- **The crash: a triple battle with one Pokémon on the player's side.** The Musharna-only party is sound (a full
  `PokemonParty_CreatePkm` with stats and HP, four moves with their PP, the player's ID and name, count 1, copied
  into the battle's own party on its heap and freed after). The battle's server guards empty positions, but its view
  doesn't in triple-only code that vanilla never reaches with fewer than three Pokémon:
  `BattleViewUpperScreen_StepPlayerSendOutTriple` (`src/battle/view/view_upper_screen.c`) runs right when the player
  sends out. It calls `GetMonID` and `IsFainted` on `PokemonCon_GetPositionMonInner` for all three positions, NULL for
  the two empty ones, unlike the double version beside it, which checks for NULL. On the DS, address 0 reads as
  ITCM, so this reads garbage and goes on to hand garbage to the sprite code. The command screen
  (`view_lower_screen.c`, the triple's sixth view position) and the target list (`view_lower_screen.c`,
  `BattleMon_GetViewSrcData` of each position) do the same, so a fix there is not one small change. **The fix is the
  agreed fallback:** `battle_style` `BTL_STYLE_SINGLE`, the Musharna against the three Krookodile in turn. A single
  battle with one Pokémon is vanilla's everyday path.
- **The sprite.** `TRAINER_CLASS_CLERK_M_67`'s battle sprite is the grey-haired man; `TRAINER_CLASS_CLERK_M_66`'s
  (`res/trainers/sprites/front/clerk_m_66`) is the suited man with the briefcase. The stranger is now class 66, which
  is named "Mysterious" in its place. Class 67 is back to vanilla's "Clerk ⑭". Both have the same music. The
  overworld men are unchanged (`OBJ_CODE_CLERK_M_67`).
- **One ball.** One `SEQ_SE_BOWA2`, the three Krookodile created together, one cry, and then they walk up together.
- **The men stand aside.** Walls close the stairs' sides from z 715 to 723, so the only room is the stairs' own three
  lanes. The men step to the east lane, the first to (38, 719) and the second to (38, 718), next to each other and
  both facing west. The left and back Krookodile come up x 36 as before. The right one comes up the middle lane,
  x 37, past the men, and round through (38, 717) to (38, 716). The men's drag now starts from x 38, one tile shorter
  each way, so the first man reaches the gate's door 16 frames sooner than before. I checked the timing step by step
  by hand: no two actors share a tile.
- **The test** checks one ball sound and one cry before the battle, the single battle, class 66 and its display name,
  and the men on one column, next to each other and facing west, at the battle. The existing checks cover their
  tiles being walkable.

Checked: `python3 configure.py && ninja`; compile_all 1797 of 1797 with no warnings; no C changed. Every
`tools/gauntlet` test passes: 141, 4 skipped. With `--skip-recruitment-scene` they pass too, 3 skipped, then I
configured again without it and ran `ninja`.

Not verified (needs the emulator): the battle itself now that it is single (it follows vanilla's path, but nobody
has played it); the intro "You are challenged by Mysterious Stranger!" with the suited man; whether the men's step
and the right Krookodile's turn at (38, 717) look natural; that the scene's actors survive the battle; and the fade's
timing, now that the men arrive 16 frames sooner.

### 2026-12-02, the implementer of the user's third round of emulator changes

Built on `rs-10c` (0642a1f1da), `gauntlet`'s tip already in, not pushed. The spec has a new section, "Amended after
the user's third emulator run (2026-12-02)".

- **Single file.** After the Krookodile walk up, the file forms on the stairs' middle lane, x 37: the right Krookodile
  in front of the player, the left one behind, the Musharna, the back Krookodile; the men lead from the east lane.
  Everyone walks the same 35 tiles (down the stairs, east along z 725 through the lower stair, up x 53), so each
  steps where the one ahead just was, all the way to the gate.
- **Three thoughts.** The walk is four legs of 14, 15, 14 and 14 tiles, with a short stop and a thought at (45, 753),
  (53, 746) and (53, 732). Line 13 is two text lines now (`CantThinkStraight`, `MaybeTheOutlookWillHelp`); the spec
  numbers the second 13b, so the other lines keep their numbers.
- **Yes or no.** Yes: lines 30 and 31, the ball, the Krookodile walk up, the escort on foot, "went willingly". No: as
  before up to the Musharna's cry, then the same file with the player and the Musharna dragged, "taken by force". The
  Musharna's step back and the men's step aside happen on both answers (they make room for the Krookodile); the
  player's look left and right and jump are on no only. The switch records "went willingly".
- **The test** checks both answers and their outcomes, no menu, no battle and one Musharna cry on yes, the file's
  order step by step, the three thoughts at separate stops a quarter of the walk apart, and walkable tiles for
  everyone.

Checked: `python3 configure.py && ninja`; compile_all 1797 of 1797 with no warnings; every `tools/gauntlet` test
passes, 143 with 4 skipped, and with `--skip-recruitment-scene` 3 skipped; then configured again without it and ran
`ninja`.

Not verified (needs the emulator): whether the dragged player and Musharna fall a few frames behind at the corners
(their face and flag commands may each take a frame), which would bring the Krookodile behind them a little closer;
the Musharna's flinch on yes; the stops' feel; the fade's timing.
