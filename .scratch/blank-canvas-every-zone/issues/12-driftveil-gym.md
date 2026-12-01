# 12: Driftveil's gym can be entered, crossed and left

**What to build:** The player can go down into Driftveil's gym, cross it and come back up, with nobody in it and no
battle.

The gym's main zone has no warp. Its only way in and out is the lift from the entrance zone, which two background
events run: a switch at the top that sends the lift down, and one at the bottom that brings it up. Each is a trip
with an arrival script that places the lift and plays its movement. Inside, four more switches run the elevators
between the gym's levels. All six are kept as Gauntlet scripts that do the movement alone.

Vanilla's seven worker triggers are forced trainer battles and are not kept. Its two map scripts set the gym up;
Gauntlet's set only what the lift and the elevators need. The sliding pads are the gimmick's own and need no script,
but the gimmick turns them off for one value of a story variable: that value on a new save is checked here.

`travel-inventory.md` has the vanilla scripts, the events and the commands.

**Blocked by:** 07.

**Status:** resolved

- [x] The switch in the entrance zone takes the player down into the gym, with the lift's movement, and the player
      arrives in control.
- [x] The switch at the bottom brings the player back up.
- [x] Each of the four elevator switches moves its elevator, and the player can reach the gym's far end.
- [x] The sliding pads work on a new save, and the story variable's value that would turn them off is written in
      this ticket's comments.
- [x] No NPC appears and no battle starts.
- [x] Every script and message is Gauntlet's, and the stage check passes.
- [x] The reachability tool no longer lists the gym's main zone.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] Go down into the gym, ride one elevator and one pad, and come back up to the door.

## Comments

### 2026-12-01, the implementer of ticket 12

**What was built.** The gym's two zones' Gauntlet files, after ticket 07's pattern for a trip:

- `gauntlet_driftveil_city_gym_2.s`, the entrance: `GauntletDriftveilCityGym2_Bg_LiftSwitch` (entry 1), vanilla's
  background event at 8, 3 on the lift's back wall, and `_Event_ArriveByLift` (2). The switch works only when the
  player faces up, as vanilla's did. It shows "{player} pressed the switch on the elevator!"
  (`GauntletDriftveilCityGym2_Text_PressedLiftSwitch`), sinks the lift in the fade (`DriftveilLiftCallMove 1`),
  reserves the gym's arrival and changes the map to vanilla's 12, 0, 87 facing up. The arrival from the gym puts the
  lift at the bottom and raises it as the screen fades in (`DriftveilLiftPlaceAtBottom 0`, `DriftveilLiftCallMove 0`),
  as vanilla's `DriftveilCityGym2_Event_LiftArrive` did.
- `gauntlet_driftveil_city_gym.s`, the gym: `GauntletDriftveilCityGym_Bg_LiftSwitch` (entry 1), vanilla's background
  event at 12, 86 by the freight elevator, raises it in the fade (`DriftveilGymCallFreight 1`), reserves the entrance's
  arrival and changes the map to vanilla's 8, 0, 4 facing up. `_Event_ArriveByLift` (2) starts the freight elevator
  raised and lowers it to the floor as the screen fades in (`DriftveilGymPrepareFreight`, `DriftveilGymCallFreight 0`),
  as vanilla's `DriftveilCityGym_Event_FreightSetup` did. `_Bg_ElevatorSwitchA` to `D` (3 to 6) are vanilla's four
  background events at 17, 28; 47, 28; 17, 61; 47, 61, and do what vanilla's did: the message, the switch's sound,
  the camera on the elevator as it rises, a key press, the camera closer as it comes down, then the camera back on
  the player. Vanilla chose the camera's positions through a temporary work and three subroutines; each switch now
  writes its own two, with the message and the camera's start and end shared.

Neither arrival shows the place name, as vanilla's didn't: both zones have `place_display` 0.

**Dropped.** The leader, the guides of both zones, the gym statues, the seven workers' NPCs and their seven triggers
(the forced battles), and Clay's lift ride after his battle (in S). The entrance's lift switch also tested
`EVENT_WORK_LOCAL_00`, which only Clay's arrival sets to 1 (it shows the second lift, his). Local works are cleared on
every map change (`FieldScript_ResetMapLocalEvents`, 0x4000 to 0x401F), and no Gauntlet script sets it, so the test
is gone.

**The map scripts: none.** Vanilla's `DriftveilCityGym_Init_Setup` (on zone init) is a bare `VMHalt`, and
`_Init_SetPosition` (on reload) only moves the leader and the guide once the badge is won. The lift, the freight
elevator, the elevators and the pads are set up by the zones' gimmicks, and none reads anything a map script sets: the
lift reads `EVENT_WORK_LOCAL_00` (0 on entry, the first lift), and the gym's gimmick its switches' flags in the gimmick
state, which it saves itself. So Gauntlet's map script files stay empty.

**The sliding pads.** `DriftveilGym_CheckPadEvent` (`src/field/gimmick/gimmick_gym_driftveil.c`) turns every pad off
while `EVENT_WORK_0x40b7` is **1**. No script of the game writes that work (no `0x40b7` anywhere in `res/`, by name
or by number), and a new save's event work is all zeros (`EventWork_Init`), so it is 0 on a new save and the pads
work. The pads need no script.

**The far end.** The gym's floor is vanilla's, and only NPCs and triggers were taken out, so every way across that
vanilla had is still there, with no worker standing in it. Whether the elevators and pads reach Clay's platform as
they did is the emulator's to confirm.

**The stage check's rule needed no widening.** Both departures are `MapChangeCore` with a `ZONE_` constant.

**Checked by tools.** The stage check passes. The reachability tool went from listing `ZONE_DRIFTVEIL_CITY_GYM` to
`ZONE_DRIFTVEIL_CITY_GYM: ... ZONE_DRIFTVEIL_CITY_GYM_2 --MapChangeCore in gauntlet_driftveil_city_gym_2.s:30->
ZONE_DRIFTVEIL_CITY_GYM`, and `--from ZONE_DRIFTVEIL_CITY_GYM --no-fly --why ZONE_DRIFTVEIL_CITY_GYM_2` goes back
through `gauntlet_driftveil_city_gym.s:28` (24 zones left out of reach). The built archive's census lists the six
background events under their Gauntlet labels, with no NPC, trigger or map script in either zone. The built scripts
read back with the reserved arrivals' numbers and the map changes' zones and positions above, and both messages are
defined in the built text headers.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
