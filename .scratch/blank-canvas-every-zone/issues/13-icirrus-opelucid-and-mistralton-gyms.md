# 13: Icirrus's, Opelucid's and Mistralton's gym mechanisms work

**What to build:** Three more gyms whose mechanisms scripts drive can be crossed to their far end and back, with
nobody in them and no battle.

- **Icirrus.** Three switch triggers flip the gym's paths. Vanilla's also move two NPCs out of the way; Gauntlet's
  flip the switch alone.
- **Opelucid.** Triggers on the dragon statues' steps move a statue with the player on it: three sets that only
  move it, and a fourth that vanilla ties to a trainer battle, which Gauntlet's does without. A button trigger and a
  map script that resets the gimmick are kept. Without the reset the statue starts in the wrong pose.
- **Mistralton.** The first cannon is fired by a trigger, which vanilla also uses for a guide's speech and a gift.
  Gauntlet's fires the cannon alone. Whether the later cannons fire without a script, as the inventory infers, is
  checked here.

Nimbasa's catwalk gym is checked here too: whether its walkway can be crossed with its triggers gone. If not, what
it needs is added to this ticket.

Humilau's, Virbank's and Aspertia's gyms need nothing, by the inventory. `travel-inventory.md` has the vanilla
scripts, the events and the commands.

**Blocked by:** 07.

**Status:** ready-for-agent

- [ ] In Icirrus's gym each of the three switches flips, and the player can reach the far end.
- [ ] In Opelucid's gym every statue step moves the statue, the button works, the statue starts in the right pose,
      and the player can reach the far end and come back.
- [ ] In Mistralton's gym every cannon fires, and the player can reach the far end.
- [ ] Whether Mistralton's later cannons need a script, and whether Nimbasa's walkway needs its triggers, is written
      in this ticket's comments with what was done about each.
- [ ] No NPC appears and no battle starts in any of the four gyms.
- [ ] Every script and message is Gauntlet's, and the stage check passes.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] Cross one of the three gyms to its far end and come back to the door.
