# 15: The Abyssal Ruins can be entered, climbed and left

**What to build:** The player can dive into the Abyssal Ruins from Undella Bay, climb to every floor and come back
to the surface.

- **The way in** needs no event: the engine starts the global Dive prompt from the water above the ruins, and the
  placeholder party knows Dive (ticket 02). It is checked here that nothing else is needed.
- **The way out.** Each of the four entrances has a trigger that dives the player back out to Undella Bay.
- **The stairs.** Eight triggers climb between the four floors, each asking first, each with an arrival script on
  the other side. Gauntlet's ask in Gauntlet's words.
- **The wall puzzles.** Two floors each have two wall-puzzle triggers, which the inventory infers open the way to
  the next stairs and did not trace. They are traced here. If the stairs cannot be reached without them, Gauntlet
  keeps what moves the wall.
- **The step limit.** The engine counts the player's steps in the ruins and, at the limit, starts a global script
  that washes the player out. It starts by itself and is vanilla's rule, not a way of travelling. What it does with
  every zone script gone is found here, and whether it stays is raised with the user.

`travel-inventory.md` has the vanilla scripts, the events and the targets.

**Blocked by:** 02, 07.

**Status:** ready-for-agent

- [ ] Diving above the ruins in Undella Bay takes the player inside, on a new save.
- [ ] Each of the four entrances' triggers dives the player back out to Undella Bay.
- [ ] Each of the eight stairs takes the player to its floor and back, in control on arrival.
- [ ] Every floor can be reached, and how the wall puzzles work and what was kept of them is written in this
      ticket's comments.
- [ ] What the step limit does now is written in this ticket's comments, and the user has decided whether it stays.
- [ ] Every script and message of the ruins' zones is Gauntlet's, and the stage check passes.
- [ ] The reachability tool no longer lists any of the ruins' zones.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] Dive into the ruins, climb one flight of stairs and come back to the surface.
