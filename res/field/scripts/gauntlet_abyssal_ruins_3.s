#include "asm/field_script.inc"

    ScriptEntry GauntletAbyssalRuins3_Trigger_DiveOut
    ScriptEntriesEnd

// The way out at this entrance, the trigger at the end of the rail, as vanilla's AbyssalRuins3_Trigger_Dive does: the player
// swims four tiles down the rail and surfaces in Undella Bay above the entrance. CallDiving 1 surfaces at the spot that
// FieldSetNextZone sets, and needs no arrival script
GauntletAbyssalRuins3_Trigger_DiveOut:
    ActorsPauseAll
    ActorCommandExec 255, GauntletAbyssalRuins3_Movement_DiveOut_Player
    ActorCommandWait
    FieldSetNextZone ZONE_UNDELLA_BAY, 1, 816, 5, 290
    CallDiving 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletAbyssalRuins3_Movement_DiveOut_Player:
    Move MOVEMENT_WALK_DOWN_8F, 4
    MoveEnd
