# 04: A release build, and Debug mode as a whole

**What to build:** Two things that close Debug mode out.

A build for players does not ask the question. One option of the build, named for what it does and off by default,
removes it: the intro goes from the fade in straight to the gender selector, as it did before Debug mode, and nothing
sets the Debug mode flag or leads to the Debug island. The option is kept across a reconfigure and passed on by the
emulator script, in the way the designer's switch that skips the scenes is, and the two are independent. The island's
zone and its files stay in the ROM, out of reach.

Then Debug mode is checked as a whole. The scripts' and the stages' documents say everything that was built: the
question, the flag, the island, the table of sets, the Sparring slot and the build option. The spec's hand checklist
of 18 items is run in the emulator by the user (`.scratch/debug-mode/spec.md`, testing decisions), and what it finds
is fixed here or written up as a ticket of its own.

**Blocked by:** 03.

**Status:** ready-for-agent

- [ ] A ROM built with the option goes from New Game to the gender selector with no question, and plays the story as
      a ROM without Debug mode would.
- [ ] A ROM built without the option asks the question, as tickets 01 to 03 left it.
- [ ] The option survives a reconfigure and is passed on by the emulator script; the designer's switch still works
      with and without it.
- [ ] Every automated test of the branch passes on a build with the option and on one without, each skipping only
      what its build cannot have.
- [ ] The scripts' and the stages' documents describe Debug mode as built, and the spec's status says so.
- [ ] The user has run the spec's checklist in the emulator, and every item passes or has a ticket.
