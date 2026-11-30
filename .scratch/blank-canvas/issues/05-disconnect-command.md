# 05: One command disconnects a zone

**What to build:** A command that makes one zone a blank canvas the way ticket 03 did the gate by hand. Given a zone,
it creates the zone's Gauntlet script file, map script file and text bank where they are missing and lists them where
the packers need them, points the zone's header at them, and rewrites the zone's events to keep only its warps. It
never edits the vanilla script file or text bank. The eleven remaining zones of Stage 1 use it in tickets 06 to 08,
and every later stage will.

This ticket was added to the spec's work when the tickets were agreed: it is the "make the change easy" step before
the eleven zones.

**Blocked by:** 03 (the command automates the pattern that ticket proves).

**Status:** ready-for-agent

- [ ] Given a zone, the command creates its Gauntlet script file, map script file and text bank where they are missing,
      and lists them, keeping a zone's map script file right after its script file.
- [ ] It uses files that already exist and are listed, such as the ones ticket 03 reserved, without adding them twice.
- [ ] It points the zone's header at the Gauntlet script file and text bank.
- [ ] It rewrites the zone's events to hold only the zone's warps.
- [ ] It leaves the vanilla script file and text bank unchanged.
- [ ] It leaves a zone that is already disconnected alone, so that running it on the gate keeps the gate's NPC.
- [ ] It stops with a clear message for a zone that does not exist.
- [ ] It follows the naming chosen in ticket 03.
- [ ] It has tests on a small made-up tree, beside the tool, as the repository's other tool tests are.
- [ ] The data documentation says what the command does and when to use it.
