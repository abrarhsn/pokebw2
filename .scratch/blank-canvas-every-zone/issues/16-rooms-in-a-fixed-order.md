# 16: The Underground Ruins' chambers and Nimbasa's stadium rooms are reachable

**What to build:** Three doorways where vanilla picked the room for the player lead to every one of their rooms. The
user chose a fixed order: each use of the doorway leads to the next room, and after the last to the first again.

- **The Underground Ruins.** One trigger leads to one of five rooms, which vanilla picks by a chamber key and the
  clock. Each room has a trigger that leads back. Vanilla plays the ruins' own animation on the way in and out,
  through a script plugin, and each room has an arrival script.
- **Nimbasa's two stadiums.** A warp pad in each lobby leads to one of three rooms in one stadium and one of two in
  the other, which vanilla picks by a daily state. The rooms are joined to their lobby by ordinary warps on the way
  back.

Where the doorway's next room is remembered is decided here. It must survive leaving the zone, so a zone's local
variables, which reset, are not enough, and it must not be a variable that anything still in play reads.

`travel-inventory.md` has the vanilla scripts, the events and the targets.

**Blocked by:** 07.

**Status:** ready-for-agent

- [ ] Using the Underground Ruins' doorway five times in a row, coming back each time, visits each of the five
      rooms once, in the same order every time, and the sixth use leads to the first room again.
- [ ] Each of the five rooms leads back to the ruins, in control on arrival.
- [ ] Each of Nimbasa's two stadium pads leads to each of its rooms in turn, in a fixed order, and every room leads
      back to its lobby.
- [ ] The order survives leaving the place and saving and continuing.
- [ ] Which variable remembers each doorway's next room, and why it is safe to use, is written in this ticket's
      comments.
- [ ] Every script and message is Gauntlet's, and the stage check passes.
- [ ] The reachability tool no longer lists any of the five rooms or the five stadium rooms.
- [ ] The branch builds.

**For the user to confirm in the emulator:**

- [ ] Use one stadium's pad until it comes back to the first room, returning to the lobby each time.
