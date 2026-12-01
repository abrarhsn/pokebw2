#include "asm/field_script.inc"

// The quicksand: each trigger sinks the player to the floor below. MapChangeQuicksand finds the trigger under the
// player for the effect's position, so the triggers stay where vanilla's were.
    ScriptEntry GauntletRelicCastle_Trigger_QuicksandA
    ScriptEntry GauntletRelicCastle_Trigger_QuicksandB
    ScriptEntriesEnd

GauntletRelicCastle_Trigger_QuicksandA:
    ActorsPauseAll
    MapChangeQuicksand ZONE_RELIC_CASTLE_2, 15, 11
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletRelicCastle_Trigger_QuicksandB:
    ActorsPauseAll
    MapChangeQuicksand ZONE_RELIC_CASTLE_2, 10, 10
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
