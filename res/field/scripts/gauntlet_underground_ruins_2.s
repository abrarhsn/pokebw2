#include "asm/field_script.inc"

    ScriptEntry GauntletUndergroundRuins2_Trigger_ExitToRuins
    ScriptEntry GauntletUndergroundRuins2_Event_ArriveFromRuins
    ScriptEntriesEnd

// The way back to the Underground Ruins, as vanilla's UndergroundRuins2_Trigger_ExitToRuins: the player steps down into the dark and arrives in
// front of the ruins' door, which closes behind them
GauntletUndergroundRuins2_Trigger_ExitToRuins:
    ActorsPauseAll
    ActorCommandExec 255, GauntletUndergroundRuins2_Movement_ExitToRuins_Player
    VMSleep 4
    FadeOutBlack
    ActorCommandWait
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletUndergroundRuins_Event_ArriveFromChamber)
    MapChangeCore ZONE_UNDERGROUND_RUINS, 15, 0, 0, 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The ruins' door leads here: the player walks in out of the dark
GauntletUndergroundRuins2_Event_ArriveFromRuins:
    ActorsPauseAll
    FadeInBlack
    ActorCommandExec 255, GauntletUndergroundRuins2_Movement_ArriveFromRuins_Player
    ActorCommandWait
    FadeWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletUndergroundRuins2_Movement_ExitToRuins_Player:
    Move MOVEMENT_WALK_DOWN_16F, 1
    MoveEnd

GauntletUndergroundRuins2_Movement_ArriveFromRuins_Player:
    Move MOVEMENT_WALK_UP_16F, 2
    MoveEnd
