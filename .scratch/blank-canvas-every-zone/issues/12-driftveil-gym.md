# 12: Driftveil's gym can be entered, crossed and left

**What to build:** The player can go down into Driftveil's gym, cross it and come back up, with nobody in it and no
battle.

The gym's main zone has no warp. Its only way in and out is the lift from the entrance zone, which two background
events run: a switch at the top that sends the lift down, and one at the bottom that brings it up. Each is a trip
with an arrival script that places the lift and plays its movement. Inside, four more switches run the elevators
between the gym's levels. All six are kept as Gauntlet scripts that do the movement alone.

Vanilla's seven worker triggers are forced trainer battles and are not kept. Its two map scripts set the gym up;
Gauntlet's set only what the lift and the elevators need. The sliding pads are the gimmick's own and need no script,
but the gimmick turns them off for one value of a story variable: that value on a new save is checked here.

`travel-inventory.md` has the vanilla scripts, the events and the commands.

**Blocked by:** 07.

**Status:** ready-for-agent

- [ ] The switch in the entrance zone takes the player down into the gym, with the lift's movement, and the player
      arrives in control.
- [ ] The switch at the bottom brings the player back up.
- [ ] Each of the four elevator switches moves its elevator, and the player can reach the gym's far end.
- [ ] The sliding pads work on a new save, and the story variable's value that would turn them off is written in
      this ticket's comments.
- [ ] No NPC appears and no battle starts.
- [ ] Every script and message is Gauntlet's, and the stage check passes.
- [ ] The reachability tool no longer lists the gym's main zone.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] Go down into the gym, ride one elevator and one pad, and come back up to the door.
