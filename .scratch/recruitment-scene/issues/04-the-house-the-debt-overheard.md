# 04: The house: the debt overheard

**What to build:** The house's part of the Recruitment scene, in place of the skeleton's placeholder line. The screen
fades in on the bedroom with the player's Musharna beside them and the parents already in the kitchen. Two lines come
through the wall as plain boxes marked "Dad:" and "Mom:", and the house's music stops. The player and the Musharna go
to the bedroom doorway, the view slides to the kitchen, and the parents talk across the dining table in speech
balloons, believing the player asleep. The view comes back, the Musharna cries once, and the player crosses the main
room for the front door. Mom sees them and asks how much they heard. The player leaves without answering, the door is
heard, and the scene goes on outside as the skeleton already has it.

The player says nothing and nothing narrates: their worry is pauses, turning, an emote, the Musharna's cry. The
parents call the player by the entered name and never son or daughter. The lines are those of the spec, 1 to 11, in
the house's text bank for the user to edit.

The parents and the Musharna stand in place before the first fade-in and are gone from the house once the scene is
over, hidden by flags of Gauntlet's own, the first it declares; the designer's switch of ticket 03 sets them too. Mom
has her own sprite. Dad has none: this ticket produces one sheet of the unnamed sprites for the user to choose from
and builds with a provisional pick, held as a single value. The Musharna's sprite and the Munna's, the unnamed 127
and 126, are given names.

The spec has the decisions (`.scratch/recruitment-scene/spec.md`): how it is staged, who is in it, sound, and the
dialogue. Its notes have the house's layout and what to watch: whether the parents can sit on the table's chairs or
stand beside it.

**Blocked by:** 01, 02.

**Status:** ready-for-agent

- [ ] At the first fade-in the Musharna is beside the player and the parents are in the kitchen; nobody appears
      after the screen is visible.
- [ ] The two through-the-wall lines, the walk to the doorway, the view of the kitchen, lines 3 to 9, the view's
      return, the Musharna's cry, the crossing, Mom's two lines and the door play in that order.
- [ ] Each parent's balloon points at that parent, and the through-the-wall lines name their speaker in the text.
- [ ] The house's music stops at the first line.
- [x] The player has no line and no narration box appears.
- [x] The entered name shows wherever the lines have it, and no line is wrong for either gender.
- [x] After the scene the house has no parents and no Musharna, on a played save and on a ROM built with the
      designer's switch.
- [x] The Musharna's and the Munna's sprites have names, by the constants' renaming tool.
- [x] A sheet of the unnamed sprites exists for the user, and Dad's sprite is one value to change.
- [x] The built-data test also checks that the house's events show none of the scene's actors once it is over.
- [x] The stage check passes, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game:

- [ ] The house's part reads as overhearing: voices first, then the parents seen.
- [ ] The staging of the player's worry is enough without words.
- [ ] Both genders: the player's own model, and lines right for either.
- [ ] Dad's sprite, chosen from the sheet.
- [ ] Walking back into the house afterwards: it is empty.

## Comments

### 2026-12-01, the implementer of ticket 04

Built on branch `rs-04`, with `gauntlet` (ticket 03 included) merged in:

- **The house's actors** are events of `res/field/events/aspertia_city_2.json`, running no script: Mom (id 0,
  `OBJ_CODE_MOM`) at (3, 4) facing left and Dad (id 1) at (1, 4) facing right, either side of the dining table, and
  the player's Musharna (id 2, `OBJ_CODE_MUSHARNA`) at (15, 3) facing left, beside the player at (14, 3).
- **Gauntlet's first flags**, found unused by name, hex and decimal in every script, events file, C file and header
  (on this branch and on `main`): `EVENT_FLAG_GAUNTLET_HIDE_RECRUITMENT_SCENE_MOM` (0x67), `_DAD` (0x68) and
  `_HOUSE_MUSHARNA` (0x6B). A new game leaves them clear; ticket 03's `RecruitmentSceneEndState` sets them after the
  outcome, so both the scene's end and the designer's switch hide the house's actors. 0x6C and 0x71 are left for later.
- **Dad, provisional:** `OBJ_CODE_25`, the bald, bearded man in a green shirt whom vanilla uses as an ordinary
  townsperson in many zones. His sprite is the one value of his event's `"model"`.
  `.scratch/recruitment-scene/dad-candidates.png` shows every unnamed numbered sprite facing down with its number;
  the adult men are framed in red (18, 19, 25, 27, 77, 83, 89, 132, 150, 180, 334, 370, 372). Some numbered ones are
  named characters' sprites that nothing names yet (7 is Cheren's, 106 looks like Looker's).
- **Names:** `OBJ_CODE_127` is `OBJ_CODE_MUSHARNA` and `OBJ_CODE_126` `OBJ_CODE_MUNNA`, by
  `tools/data/rename_constant.py`, which moved their directories to `res/field/actors/musharna` and `munna`.
- **The script**, `GauntletAspertiaCity2_Init_RecruitmentScene`: a beat, the music stopped (`BGMPlay
  SEQ_BGM_SILENCE_FIELD`, as vanilla's Castelia house does), Dad's line through the wall, the player turns left to the
  wall, Mom's, an ellipsis over the player; the player walks to the doorway (10, 8) with the Musharna a tile behind,
  through the tiles the player has just left; the camera slides to the table (vanilla's indoor pitch and distance, 40
  frames); lines 3 to 9 in balloons on the speaker, with pauses before 6 and 9 and after 9; the camera returns; the
  Musharna's cry (`PVPlay SPECIES_MUSHARNA`); the player looks back at it, then walks left to (6, 8); Mom turns down
  with an exclamation mark, Dad turns down, line 10; the player walks to the doormat (5, 9), line 11, a silence, the
  player steps onto the door (5, 10), the mat's sound (`SEQ_SE_KAIDAN`) and the fade, then the skeleton's map change.
  The lines are the spec's 1 to 11 in `res/text/script/gauntlet_aspertia_city_2.txt`; the house's placeholder line is
  gone, the bedroom arrival's kept.
- **The test:** `test_the_house_s_actors_stand_in_place_when_the_scene_starts` (Mom and the Musharna are events of
  the house, and none of the house's actors is hidden after a new game's setup); ticket 02's
  `test_the_scene_leaves_none_of_its_actors` now bites on three actors, and ticket 03's `PastTheScene` checks them on
  the switch's build.
- **Checked:** `ninja` with the stage and reachability checks passing; `compile_all.py --version b2_us`, 1794 of
  1794 with no warnings; every `tools/gauntlet` test passes (118, 4 skipped that need the switch's build), and on a
  build configured with `--skip-recruitment-scene` too (3 skipped), after which the default build was restored.
  `docs/scripts.md` names the flags and where Dad's sprite is.
- **Merged with ticket 05:** the city's Musharna (`ActorNew` in `gauntlet_aspertia_city.s`) follows the rename to
  `OBJ_CODE_MUSHARNA`; the build and every `tools/gauntlet` test pass again after it (120, 4 skipped).

Left unticked above, since only the emulator shows them: the first fade-in, the order as it plays, the
balloons and the music. For the user to look at in the emulator:

- Whether the parents are on screen at the first fade-in or only appear when the camera slides (they are placed
  before it, so they cannot pop in); whether they read well standing beside the table at (1, 4) and (3, 4), or would
  be better on the chairs (2, 3) and (2, 5), which are collision tiles.
- The camera's target, (2.5, 4.5) tiles, which may need moving if the table is off centre; and whether 40 frames
  each way feels like a slide.
- That each balloon points at its parent, with Mom's on the right of the table.
- The Musharna's walk: it uses the ordinary walking actions, so a floating Pokémon may bob oddly; and whether it
  should cry more softly: `PVPlay` has no volume, so "softly" would need another command.
- The music: whether `SEQ_BGM_SILENCE_FIELD` cuts it cleanly at the first line, and that the city part's music is
  not left silent by it (ticket 05's to set).
- The door: indoors the exit is a mat with no animation, so the sound is the mat's (`SEQ_SE_KAIDAN`), as vanilla's
  Mom coming home plays; the door's own animation and sound are outside, on the city's arrival (ticket 05).
- That each line fits its box, especially "I've been through the numbers again." and "Our kid shouldn't have to
  carry this.".
