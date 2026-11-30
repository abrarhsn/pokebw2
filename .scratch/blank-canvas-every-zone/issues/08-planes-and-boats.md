# 08: The planes and boats run

**What to build:** Every other trip between places that an NPC with a vehicle runs works both ways, free, in the
pattern ticket 07 set:

- the cargo plane between Mistralton City and Lentimas Town;
- the same plane between Mistralton City and the Nature Preserve, with no Permit needed;
- the boat between Castelia City and Liberty Garden;
- the boat between Castelia City and Unity Tower, and the tower's own elevator between its floors.

Where one NPC offers two destinations, as Mistralton's cargo service does, it asks which. Each trip keeps the vanilla
flight or sailing animation where vanilla has one.

Unity Tower's elevator lists its floors from the countries in the Wi-Fi history, which a new save does not have.
What the elevator offers on a new save is found here. If no floor can be reached, how the floor is picked is raised
with the user.

`travel-inventory.md` has the vanilla scripts, the NPCs' places, the targets and the conditions to drop.

**Blocked by:** 07.

**Status:** ready-for-agent

- [ ] The cargo plane flies from Mistralton to Lentimas and back on a new save, with no story condition.
- [ ] The cargo plane flies from Mistralton to the Nature Preserve and back, with no item needed.
- [ ] The boat sails from Castelia to Liberty Garden and back.
- [ ] The boat sails from Castelia to Unity Tower and back.
- [ ] Unity Tower's elevator takes the player up and back down, and what it offers on a new save is written in this
      ticket's comments.
- [ ] Every trip asks in Gauntlet's words, refusing does nothing, and each arrival fades in with the player in
      control.
- [ ] Every script and message is Gauntlet's, and the stage check passes.
- [ ] The reachability tool no longer lists the Nature Preserve, Liberty Garden or Unity Tower.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] One plane trip and one boat trip, there and back.
