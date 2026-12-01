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

**Status:** resolved

- [x] Each of Clay Tunnel's six workers carries the player to the other end of its ride, and a worker is waiting at
      the end the player arrives at, so that every ride can be taken back.
- [x] Each of Relic Castle's two quicksand pits drops the player to the floor below, in control.
- [x] Each of the Plasma Frigate's warp pads moves the player to its room, and every room the pads lead to can be
      left again.
- [x] No barrier stops the player anywhere on the frigate.
- [x] A Hidden Grotto can be entered from its route and left again, and nothing is inside.
- [x] Every script and message is Gauntlet's, and the stage check passes.
- [x] The reachability tool no longer lists the Hidden Grotto or any frigate room.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] One mine cart ride there and back.
- [x] One Hidden Grotto entered and left.

## Comments

### 2026-12-01, the implementer of ticket 14

**Clay Tunnel: ten workers, not six.** The inventory listed the six workers of the three rides between the tunnel's
zones. Clay Tunnel 3 has four more, `ClayTunnel3_Npc_WorkerRideC` to `F` (npcs 9 to 12), the two ends of two rides
inside the zone, which the inventory missed because they change no map: the screen fades, the worker is swapped
(`ActorDelete`, `ActorAdd`) and the player moved (`ActorSetGPosition`). A flood fill over the zone's terrain shows why
they matter: Clay Tunnel 3 has four walkable areas, and three of them (where 3B's ride arrives, and two joined by
warps 1 and 2) are reached only by these carts. The spec keeps every mine cart, so all ten are kept, and the
inventory is corrected. Each zone's file (`gauntlet_clay_tunnel.s`, `_2.s`, `_3.s`) has one worker script per vanilla
worker, with one question, "Would you like to ride the mine cart?" (`Gauntlet<Zone>_Text_RideMineCart`), and
vanilla's ride: the fade, the worker's turn, the cart's sound, the hide flags, then either the reserve and the map
change, whose arrival in the other zone fades back in as vanilla's did (no place name, the same place), or the swap
inside the zone. Read back from the built files: Clay Tunnel's three departures reserve 2 (Clay Tunnel 2's arrival)
and 7, 7 (Clay Tunnel 3's), the other two zones' reserve 4 (Clay Tunnel's), each before vanilla's `MapChangeCore`.

**The hide and show.** Each NPC keeps vanilla's hide flag, so only one worker of each ride stands at a time. The new
game's setup (`L_0024` of `global_new_game.s`, which a new game still runs) sets their first state. Vanilla also set
that state again on entering Driftveil City, Mistralton Cave and Twist Mountain 6 (their zone init map scripts), which
the inventory didn't say. Gauntlet does not keep those resets, and needs none for now: on foot, the main areas of the
three zones are one walkable whole, and the three cart-only caves of Clay Tunnel 3 are left and entered only by the
rides at 3B's end and at E's and F's. Each ride moves its standing worker to the end the player reaches, so while the
player is in the main areas exactly one of those two rides has its worker on their side, and while they are in the
caves both do: no one is stranded or locked out. That holds only while a cart is the one way off those caves. A new
Gauntlet game has no Escape Rope, no Dig or Teleport, and no battle to white out in. A stage that brings any of those
into Clay Tunnel must put the reset back (a Gauntlet zone init map script in the zones around the tunnel), or the
caves can be locked with both workers inside.

**Relic Castle.** Both quicksand triggers are vanilla's, at (14,13) and (5,12), 5 by 5, with `EVENT_WORK_LOCAL_00` 0
(cleared on every map change), and run `GauntletRelicCastle_Trigger_QuicksandA`/`B`: `MapChangeQuicksand
ZONE_RELIC_CASTLE_2` to 15, 11 and 10, 10. The command plays the sinking and the arrival itself, so there's no
arrival script.

**The Plasma Frigate.** Rooms 3, 4 and 6 keep their pad triggers, which name PLASMA_FRIGATE_10: vanilla compares the
version with 23, Black 2's (`include/constants/version.h`), and takes `_10` on Black 2. Room 10 keeps its three pads
back. Its barrier was the trigger `PlasmaFrigate10_Trigger_ElectrifiedBarriers` on the row z 18 between the arrival
pad and the other two, which pushed the player back; the terrain there is floor, and a flood fill puts the three pads
and that row in one walkable area. The four switch triggers drive the gimmick's pipe maze, which changes heights only
in the area south of it (`sAreasOn`/`sAreasOff`, z 41 to 56, `gimmick_plasma_frigate.c`), where no pad is. So nothing
of the switches, the password device or the lights is kept. White 2's room, PLASMA_FRIGATE_13, which no pad of Black
2 leads to, goes on `res/gauntlet/out_of_reach.json` with that reason. Room 3's map scripts used to move one of its
two door warps away (they share a tile) by `EVENT_FLAG_0x016c`; without them its door is warp 0, to
PLASMA_FRIGATE_11's deck, which leads out to the Giant Chasm. Either way the room can be left.

**The Hidden Grotto.** `GauntletHiddenGrotto_Trigger_WarpOut` is vanilla's trigger at (15,27), the tile where
`HiddenHollowCallWarpIn` puts the player. It is of type 2, which fires when the player walks down from that tile (the
inventory didn't say), and runs vanilla's step, sound and `HiddenHollowCallWarpOut`, which returns the player to the
grotto's entrance and fades in itself. The grotto's two map scripts (`HiddenHollowCreateEvents`, and one that moves the
hidden item's background event) are what created its contents, and are not kept, nor the second trigger, which ran
`System_Global_Passerby`.

**Checks.** The stage check passes (615 zones). The events census of the built archive shows every kept event under
its Gauntlet label. The built binaries hold each `MapChangeWarpPad` (zone, tile and the direction work 0x8021), both
`MapChangeQuicksand` and the grotto's `HiddenHollowCallWarpOut`. The reachability tool lists 20 zones, none of the
frigate or the grotto (it listed PLASMA_FRIGATE_4, _10 and _13 before). With `--no-fly`: PLASMA_FRIGATE_10 and _4
are reached through `gauntlet_plasma_frigate_6.s` and `_10.s`, every one of rooms 3, 4, 6 and 10 leads back to the
Giant Chasm, the grotto leads back to its entrances (it led nowhere before), and Clay Tunnel 3 is reached by the cart
in `gauntlet_clay_tunnel.s`. The tool can't see the rides inside Clay Tunnel 3, nor which worker stands: that, the
quicksand's landing and the grotto's way out are the emulator's to confirm. 95 Gauntlet tool tests pass, and the ROM
builds.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
