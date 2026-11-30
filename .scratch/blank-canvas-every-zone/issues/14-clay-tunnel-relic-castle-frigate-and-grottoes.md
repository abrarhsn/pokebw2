# 14: Clay Tunnel, Relic Castle, the Plasma Frigate and the Hidden Grottoes can be crossed

**What to build:** Four places whose own travel is simple and has no condition work again.

- **Clay Tunnel's mine carts.** Six workers, two at each end of three rides, carry the player between the tunnel's
  three zones. In vanilla a ride hides the worker at the near end and shows the one at the far end. Gauntlet's
  workers do the same, since a worker must be waiting where the player arrives. Each asks one question in Gauntlet's
  words.
- **Relic Castle's quicksand.** Two triggers sink the player to the floor below. The command finds the trigger
  under the player for its effect, so the triggers are kept where they are.
- **The Plasma Frigate's warp pads.** Triggers in five of its rooms move the player between them. Vanilla picks one
  of two destination rooms by the game's version; Gauntlet builds Black 2 only, so it names Black 2's. The barriers,
  their switches and the password device are not kept: the barriers were triggers that pushed the player back.
- **The Hidden Grottoes' way out.** The way in is a global script that ticket 03 already keeps. The way out is a
  trigger inside the grotto, written again as a Gauntlet trigger. The grotto is empty.

`travel-inventory.md` has the vanilla scripts, the events and the targets.

**Blocked by:** 07.

**Status:** ready-for-agent

- [ ] Each of Clay Tunnel's six workers carries the player to the other end of its ride, and a worker is waiting at
      the end the player arrives at, so that every ride can be taken back.
- [ ] Each of Relic Castle's two quicksand pits drops the player to the floor below, in control.
- [ ] Each of the Plasma Frigate's warp pads moves the player to its room, and every room the pads lead to can be
      left again.
- [ ] No barrier stops the player anywhere on the frigate.
- [ ] A Hidden Grotto can be entered from its route and left again, and nothing is inside.
- [ ] Every script and message is Gauntlet's, and the stage check passes.
- [ ] The reachability tool no longer lists the Hidden Grotto or any frigate room.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] One mine cart ride there and back.
- [ ] One Hidden Grotto entered and left.
