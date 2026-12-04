# 05: Touch, and the prototype as a whole

**What to build:** Touch, then the prototype's last pass. Touching a row is the same as moving the cursor to it and
pressing A: touching a move opens its Move variants, and touching a Move variant shows its comparison and plays the
confirm sound. The on-screen Back button does what B does in both steps: it goes from the Move variants back to the
list of moves, and from the list of moves it closes the menu. The cursor and the touch rectangles are driven
together by the game's own helper, so the buttons keep working exactly as tickets 03 and 04 left them, and a touch
during a fade does nothing.

Then the prototype as a whole. The code is reviewed against the branch's code rules and the review's findings are
fixed. The scripts', the stages' and the data's documents are brought up to date with the finished menu. A ROM built
for players is checked: the Move Maestro stays in it with the island, out of reach, and nothing leads to him.

This ticket ends with the user's run of the spec's emulator checklist of 19 points
(`.scratch/move-maestro-prototype/spec.md`), which is the judgement the prototype was built for. What the user asks
to change after it is either fixed here, when it is the screen not matching what was approved, or noted on the spec
for what comes after the prototype. The spec's status is the user's to change.

**Blocked by:** 04 (comparing Move variants).

**Status:** ready-for-agent

- [ ] Touching a move opens its Move variants, and touching a Move variant shows its comparison with the confirm
      sound.
- [ ] The Back button goes from the Move variants to the list of moves with the cursor on the move it left, and from
      the list of moves closes the menu.
- [ ] The D-pad, A and B work as before, and buttons and touch can be mixed freely.
- [ ] A touch or a press while the screen fades in or out does nothing.
- [ ] The code review's findings are fixed, and the changed C passes the style check and clang-format.
- [ ] The documents describe the menu as built: the Move Maestro, his script, the bottom screen, the table of Move
      variants and the new graphics.
- [ ] A ROM built with the option for players has no way to the Move Maestro.
- [ ] Every automated test of the prototype and of Debug mode passes, and the three tests that play a new game pass
      unedited.
- [ ] The build has no compiler warnings in any file and passes its stage check and its reachability check.
- [ ] The user has run the spec's emulator checklist, and each of its 19 points is ticked or has a note.
