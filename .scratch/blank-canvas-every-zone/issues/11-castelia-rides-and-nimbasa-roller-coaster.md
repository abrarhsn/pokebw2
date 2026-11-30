# 11: Castelia's gym rides and Nimbasa's roller coaster carry the player

**What to build:** The two gyms whose rides the engine drives can be crossed from the door to the far end and back,
with no trainer and no battle.

Both gimmicks find a ride in C, from where the player stands and walks, and then start scripts of the current zone
by number. With empty Gauntlet script files those numbers mean nothing, so the rides do not happen. Each zone's
Gauntlet script file gets Gauntlet scripts at exactly the numbers the engine starts:

- **Castelia's gym.** In the gym, entries 1 to 5: the start of every ride, the end of a ride within the zone, the
  end of a ride that leaves for the second zone, and the ends of the two rides that arrive. In the second zone,
  entries 1 and 2: the start of a ride back out. The second zone has no warp, so the rides are its only way in and
  out.
- **Nimbasa's roller coaster.** Entries 10 and 11 start and end a ride. Entries 12, 6 and 7 are the first ride of
  two of the cars, which vanilla plays whenever the zone is entered fresh, with two trainers added and two battles.
  Gauntlet's play the ride alone. The four track switches are triggers, entries 2 to 5 in vanilla, and are kept as
  Gauntlet triggers. Vanilla's map scripts set the coaster up from two "beaten" flags; a Gauntlet map script sets the
  state a fresh visit needs and nothing else.

Ticket 01's check means a number this ticket misses runs nothing instead of garbage. `travel-inventory.md` says what
each numbered entry does.

**Blocked by:** 01, 07.

**Status:** ready-for-agent

- [ ] Each Gauntlet script file has a Gauntlet script at every number its gimmick starts, and a comment at the top
      of the file says which numbers are fixed and why.
- [ ] In Castelia's gym every ride carries the player, including the rides into the second zone and back.
- [ ] In Nimbasa's roller coaster zone every car can be boarded and ridden to its stop, and the four switches change
      the track.
- [ ] No NPC appears and no battle starts in either gym.
- [ ] Leaving and entering either gym again leaves the rides working.
- [ ] Every script and message is Gauntlet's, and the stage check passes.
- [ ] The reachability tool no longer lists Castelia's second gym zone.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] Cross Castelia's gym to its last room and come back to the door.
- [ ] Ride Nimbasa's roller coaster to the far platform and come back.
