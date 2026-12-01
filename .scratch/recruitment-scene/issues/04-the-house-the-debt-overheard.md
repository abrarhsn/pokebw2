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
- [ ] The player has no line and no narration box appears.
- [ ] The entered name shows wherever the lines have it, and no line is wrong for either gender.
- [ ] After the scene the house has no parents and no Musharna, on a played save and on a ROM built with the
      designer's switch.
- [ ] The Musharna's and the Munna's sprites have names, by the constants' renaming tool.
- [ ] A sheet of the unnamed sprites exists for the user, and Dad's sprite is one value to change.
- [ ] The built-data test also checks that the house's events show none of the scene's actors once it is over.
- [ ] The stage check passes, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator**, from a new game:

- [ ] The house's part reads as overhearing: voices first, then the parents seen.
- [ ] The staging of the player's worry is enough without words.
- [ ] Both genders: the player's own model, and lines right for either.
- [ ] Dad's sprite, chosen from the sheet.
- [ ] Walking back into the house afterwards: it is empty.
