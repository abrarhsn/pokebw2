# 09: The Anville train runs, and Gear Station can be left

**What to build:** Gear Station is a place the player can walk into, take a train from, and walk out of again.

- **The way out.** Nimbasa City's door leads into the station, and vanilla's way back is a trigger script, because
  the station's own warp has no destination. Without it the station is a trap: Fly and the Escape Rope are both off
  inside. Gauntlet's trigger does what vanilla's did, with nothing story attached: it walks the player out and
  arrives in Nimbasa City, where a Gauntlet script finishes the arrival.
- **The Anville train.** The depot agent on the station's Anville platform takes the player to Anville Town, and
  Anville's agent brings them back. Vanilla's script for this is a global one that speaks vanilla lines, so both
  ends are written again in their zones' Gauntlet files, in the pattern ticket 07 set. The train's own animation is
  kept; it uses the Battle Subway's script plugin.

The Battle Subway's trains, challenges and agents are not part of this: its cars are activity rooms and stay out of
reach.

`travel-inventory.md` has the vanilla scripts, the events and the targets.

**Blocked by:** 07.

**Status:** ready-for-agent

- [ ] Walking to Gear Station's exit takes the player back to Nimbasa City, in control, on a new save.
- [ ] The Anville platform's agent asks one question in Gauntlet's words and takes the player to Anville Town.
- [ ] Anville Town's agent brings the player back to the platform.
- [ ] Each arrival fades in with the player in control, and the train's animation plays where vanilla plays it.
- [ ] No Battle Subway agent, challenge or car is reachable.
- [ ] Every script and message is Gauntlet's, and the stage check passes.
- [ ] The reachability tool no longer lists Anville Town, and Gear Station's zones lead back to Nimbasa City.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] Gear Station can be entered from Nimbasa City and left again.
- [ ] The train runs to Anville Town and back.
