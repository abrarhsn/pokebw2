#include "asm/field_script.inc"

// Script plugin 5, from the zones that use this file

    ScriptEntry GauntletAbyssalRuins2_Trigger_DiveOut
    ScriptEntry GauntletAbyssalRuins2_Init_UnderwaterEffect
    ScriptEntriesEnd

// The way out at this entrance, the trigger at the end of the rail, as vanilla's AbyssalRuins2_Trigger_Dive does:
// the player swims four tiles down the rail and surfaces in Undella Bay above the entrance. CallDiving 1 surfaces
// at the spot that FieldSetNextZone sets, and needs no arrival script
GauntletAbyssalRuins2_Trigger_DiveOut:
    ActorsPauseAll
    ActorCommandExec 255, GauntletAbyssalRuins2_Movement_DiveOut_Player
    ActorCommandWait
    FieldSetNextZone ZONE_UNDELLA_BAY, 1, 786, 5, 290
    CallDiving 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The underwater shimmer over the entrance, on loading the zone and on coming back to it, as vanilla's
// AbyssalRuins2_Init_UnderwaterEffect and _Init_UnderwaterTownMap do, without the town map's flag
GauntletAbyssalRuins2_Init_UnderwaterEffect:
    StartUnderwaterEffect
    VMHalt
    .balign 4, 0

GauntletAbyssalRuins2_Movement_DiveOut_Player:
    Move MOVEMENT_WALK_DOWN_8F, 4
    MoveEnd
