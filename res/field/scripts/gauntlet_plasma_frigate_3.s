#include "asm/field_script.inc"

// The warp pad to the room where the frigate's pads meet. Vanilla picks PLASMA_FRIGATE_10 on Black 2 and
// PLASMA_FRIGATE_13 on White 2; Gauntlet builds Black 2 only, so it names Black 2's.
    ScriptEntry GauntletPlasmaFrigate3_Trigger_WarpPad
    ScriptEntriesEnd

GauntletPlasmaFrigate3_Trigger_WarpPad:
    ActorsPauseAll
    PlayerGetDirection 0x8021
    MapChangeWarpPad ZONE_PLASMA_FRIGATE_10, 15, 21, 0x8021
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
