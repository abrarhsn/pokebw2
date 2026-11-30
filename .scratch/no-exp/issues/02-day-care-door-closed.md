# 02: The Day Care's door is closed

**What to build:** Close the Day Care by the field's warp lookups, not by Route 3's events. The three lookups of the
zone's event data (a warp at a position, a warp the player walks into in a direction, a warp on a rail:
`GetWarpAtPosition`, `GetWarpIDByPlayerPosition` and `GetWarpIDByPlayerPositionRail` today) skip any warp whose
destination zone is the Day Care's, `ZONE_ROUTE_3_3`, through one static helper beside them. With no warp found,
walking into the door is walking into a wall: the bump sound plays and no door animation runs. Route 3's events are not
edited, since other zones point at its warps by number. An in-place edit with a `// Gauntlet:` comment saying why. The
spec is `.scratch/no-exp/spec.md` (user stories 13 to 16 and 21).

**Blocked by:** none.

**Status:** resolved

- [x] One static helper says whether a warp leads into the Day Care, and all three lookups skip such a warp.
- [x] Every other warp is found exactly as before, by the same index.
- [x] `res/field/events/route_3.json` is unchanged.
- [x] The edited file passes `tools/decomp/check_style.py` and `clang-format`, and its object builds with no warning.

**For the user to confirm in the emulator** (on a save that reaches Route 3):

- [x] Walking into the Day Care's door bumps, with no door animation, and the player stays on Route 3.
- [x] Route 3's other doors (the Pokémon Preschool, the gate to Nacrene City, Wellspring Cave) still work.

## Comments

**2026-11-30, agent.** Built on `gauntlet` (`5846cca646`, comment reworded in `348d35d8f8`). `IsWarpIntoDayCare` beside the three lookups; Route 3's warp 2 is the only warp into `ZONE_ROUTE_3_3` in the game's events and scripts. The full build and `compile_all.py` give no warning. The emulator checks above are left for the user.

**2026-11-30, user.** Confirmed in the emulator: every check above holds.
