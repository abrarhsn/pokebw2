# 05: The gates' news boards and Join Avenue's NPCs are gone

**What to build:** No gimmick shows vanilla content by itself. A gimmick is not an event, so emptying a zone's events
leaves it running. Two kinds show vanilla content with no script asking:

- the gate's news board, which scrolls vanilla news on entering, still on seventeen gates (Aspertia's went with
  Stage 1);
- Join Avenue's two, which spawn shop NPCs and visitors with global scripts.

Both are removed by taking the zones' entries out of the zone gimmicks' data, which is one line each to put back.
Every other gimmick stays, including Aspertia City's seasonal models, whose open decision this settles.

Before Join Avenue's two go, the one remaining reader of their state outside Join Avenue's own script commands is
read. If anything that can still run depends on that state, it is raised with the user before the entries are
removed.

This waits for ticket 04 because a gate's vanilla scripts may use the board's commands, and they must be gone first.

**Blocked by:** 04.

**Status:** ready-for-agent

- [ ] None of the seventeen gates has a gimmick, and entering one draws no board.
- [ ] Join Avenue's two zones have no gimmick, and no NPC or visitor appears in them.
- [ ] What else read Join Avenue's gimmick state, and why removing it is safe, is written in this ticket's comments.
- [ ] Every other zone keeps its gimmick.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] A gate that had a news board shows a blank wall, and can be walked through.
- [ ] Join Avenue can be walked from end to end with nobody in it.
