#include "asm/field_script.inc"

// The warp pad to the room where the frigate's pads meet, this room's only way out. Vanilla picks PLASMA_FRIGATE_10
// on Black 2 and PLASMA_FRIGATE_13 on White 2; Gauntlet builds Black 2 only, so it names Black 2's.
    ScriptEntry GauntletPlasmaFrigate4_Trigger_WarpPad
    ScriptEntriesEnd

GauntletPlasmaFrigate4_Trigger_WarpPad:
    ActorsPauseAll
    PlayerGetDirection 0x8021
    MapChangeWarpPad ZONE_PLASMA_FRIGATE_10, 26, 10, 0x8021
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
