#include "asm/field_script.inc"

// The warp pads back to the three rooms whose pads lead here; the room has no warp. The electrified barriers were
// triggers that pushed the player back, so with no trigger nothing blocks the way between the pads, and their switches
// and the password device are not kept.
    ScriptEntry GauntletPlasmaFrigate10_Trigger_WarpPad3
    ScriptEntry GauntletPlasmaFrigate10_Trigger_WarpPad4
    ScriptEntry GauntletPlasmaFrigate10_Trigger_WarpPad6
    ScriptEntriesEnd

GauntletPlasmaFrigate10_Trigger_WarpPad3:
    ActorsPauseAll
    PlayerGetDirection 0x8021
    MapChangeWarpPad ZONE_PLASMA_FRIGATE_3, 11, 5, 0x8021
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletPlasmaFrigate10_Trigger_WarpPad4:
    ActorsPauseAll
    PlayerGetDirection 0x8021
    MapChangeWarpPad ZONE_PLASMA_FRIGATE_4, 7, 14, 0x8021
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletPlasmaFrigate10_Trigger_WarpPad6:
    ActorsPauseAll
    PlayerGetDirection 0x8021
    MapChangeWarpPad ZONE_PLASMA_FRIGATE_6, 8, 9, 0x8021
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
