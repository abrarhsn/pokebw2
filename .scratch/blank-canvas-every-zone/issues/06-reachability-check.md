# 06: The reachability check lists what can't be reached

**What to build:** A tool answers "which zones can the player not reach?" from the source data, so that "no area out
of reach" is checked by a program and not by walking 615 zones. It builds the graph of zones from:

- each zone's warps;
- the borders between zones that share a map matrix, which the engine crosses without a warp;
- the map changes in Gauntlet's scripts, and in the kept global scripts (the elevators' floor tables, the grottoes'
  way in and out);
- the Fly destinations.

It starts where a new game starts and lists every zone it cannot reach that is not on the out-of-reach list. That
list is new data beside the stages: the zones meant to stay unreachable, each with its reason, as the spec gives them
(activity rooms, flashback and cutscene rooms, the 61 unused zones). A zone on the list that turns out to be
reachable is reported too, so the list stays true.

The check works on zones, not tiles, so it can overstate what is reachable. The tile-level flood fill stays a tool
for a stage's own border check.

In this ticket the tool is run by hand. Its report is the list of what the travel tickets must reconnect. Ticket 17
puts it in the build once it passes.

**Blocked by:** 04.

**Status:** ready-for-agent

- [ ] The out-of-reach list exists with a schema, and every zone on it has a reason.
- [ ] On made-up trees, the tool reaches a zone by a warp, by a matrix border, by a Gauntlet script's map change and
      by Fly, each tested alone.
- [ ] A zone reached by nothing is reported, and the same zone on the out-of-reach list is not.
- [ ] A zone on the out-of-reach list that can be reached is reported.
- [ ] The tool prints the unreachable zones grouped by place, and exits with 1 when there are any.
- [ ] Its report on the real tree is pasted in this ticket's comments, with each group matched to the travel ticket
      that will reconnect it, or raised with the user if no ticket covers it.
- [ ] The tools' tests pass.
