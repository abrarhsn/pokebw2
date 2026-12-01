#include "asm/field_script.inc"

// Script plugin 16, from the zones that use this file

    ScriptEntry GauntletUndergroundRuins_Trigger_Doorway
    ScriptEntry GauntletUndergroundRuins_Event_ArriveFromChamber
    ScriptEntry GauntletUndergroundRuins_Init_ShowNextChamber
    ScriptEntriesEnd

// The door leads to the five chambers in a fixed order, the user's choice over vanilla's pick by the chamber key, the
// switch and the clock: the Underground Ruins 2 (vanilla's by day), the Underground Ruins 3 (by night), the Rock Peak,
// Iceberg and Iron Chambers, then the first again. EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER holds the next
// one, 0 to 4 in that order (a new game's 0 is the first), and docs/scripts.md says why nothing else reads it. The
// door opens and the player walks through it as in vanilla's UndergroundRuins_Trigger_ChamberCutscene
GauntletUndergroundRuins_Trigger_Doorway:
    ActorsPauseAll
    WorkSetConst 0x8020, 0
    WorkSetConst 0x8021, 0
    PlayerGetGPosition 0x8020, 0x8021
    WorkCmpConst 0x8020, 13
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_Doorway_From13
    WorkCmpConst 0x8020, 14
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_Doorway_From14
    WorkCmpConst 0x8020, 16
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_Doorway_From16
    WorkCmpConst 0x8020, 17
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_Doorway_From17
    VMJump GauntletUndergroundRuins_Doorway_Open

GauntletUndergroundRuins_Doorway_From13:
    ActorCommandExec 255, GauntletUndergroundRuins_Movement_Doorway_From13_Player
    VMJump GauntletUndergroundRuins_Doorway_Open

GauntletUndergroundRuins_Doorway_From14:
    ActorCommandExec 255, GauntletUndergroundRuins_Movement_Doorway_From14_Player
    VMJump GauntletUndergroundRuins_Doorway_Open

GauntletUndergroundRuins_Doorway_From16:
    ActorCommandExec 255, GauntletUndergroundRuins_Movement_Doorway_From16_Player
    VMJump GauntletUndergroundRuins_Doorway_Open

GauntletUndergroundRuins_Doorway_From17:
    ActorCommandExec 255, GauntletUndergroundRuins_Movement_Doorway_From17_Player

GauntletUndergroundRuins_Doorway_Open:
    ActorCommandWait
    EvCameraInit
    EvCameraUnbind
    EvCameraMoveTo 5720, 0, 0xed000, 0xf8000, 0, 0x15000, 40
    EvCameraWait
    SetRuinsAnimFrame 0
    PlayRuinsAnim 1
    SEPlay SEQ_SE_SW_RELIC_02
    VMSleep 30
    ActorCommandExec 255, GauntletUndergroundRuins_Movement_Doorway_Enter_Player
    VMSleep 10
    FadeOutBlack
    ActorCommandWait
    FadeWait
    EvCameraRebind
    EvCameraEnd
    WorkCmpConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 1
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_Doorway_ToRuins3
    WorkCmpConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 2
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_Doorway_ToRockPeak
    WorkCmpConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 3
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_Doorway_ToIceberg
    WorkCmpConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 4
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_Doorway_ToIron
    // 0, and any value out of the order, leads to the first chamber
    WorkSetConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 1
    RTReserveScript SCRIPT_ID(GauntletUndergroundRuins2_Event_ArriveFromRuins)
    MapChangeCore ZONE_UNDERGROUND_RUINS_2, 15, 0, 61, 0
    VMJump GauntletUndergroundRuins_Doorway_End

GauntletUndergroundRuins_Doorway_ToRuins3:
    WorkSetConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 2
    RTReserveScript SCRIPT_ID(GauntletUndergroundRuins3_Event_ArriveFromRuins)
    MapChangeCore ZONE_UNDERGROUND_RUINS_3, 15, 0, 61, 0
    VMJump GauntletUndergroundRuins_Doorway_End

GauntletUndergroundRuins_Doorway_ToRockPeak:
    WorkSetConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 3
    RTReserveScript SCRIPT_ID(GauntletRockPeakChamber_Event_ArriveFromRuins)
    MapChangeCore ZONE_ROCK_PEAK_CHAMBER, 15, 0, 61, 0
    VMJump GauntletUndergroundRuins_Doorway_End

GauntletUndergroundRuins_Doorway_ToIceberg:
    WorkSetConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 4
    RTReserveScript SCRIPT_ID(GauntletIcebergChamber_Event_ArriveFromRuins)
    MapChangeCore ZONE_ICEBERG_CHAMBER, 15, 0, 61, 0
    VMJump GauntletUndergroundRuins_Doorway_End

GauntletUndergroundRuins_Doorway_ToIron:
    WorkSetConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 0
    RTReserveScript SCRIPT_ID(GauntletIronChamber_Event_ArriveFromRuins)
    MapChangeCore ZONE_IRON_CHAMBER, 15, 0, 61, 0

GauntletUndergroundRuins_Doorway_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// A chamber leads back here: the player walks out of the open door, which closes behind them, as in vanilla's
// UndergroundRuins_Event_ChamberCutscene
GauntletUndergroundRuins_Event_ArriveFromChamber:
    ActorsPauseAll
    SetRuinsAnimFrame 1
    EvCameraInit
    EvCameraUnbind
    EvCameraMoveTo 5720, 0, 0xed000, 0xf8000, 0, 0x15000, 1
    EvCameraWait
    FadeInBlack
    ActorCommandExec 255, GauntletUndergroundRuins_Movement_ArriveFromChamber_Player
    VMSleep 20
    PlayRuinsAnim 0
    SEPlay SEQ_SE_SW_RELIC_03
    ActorCommandWait
    FadeWait
    VMSleep 15
    SEStop
    EvCameraMoveToDefault 10
    EvCameraWait
    EvCameraRebind
    EvCameraEnd
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The gimmick's model beside the door shows the chamber it leads to next, as vanilla's UndergroundRuins_Init_Ruins
// and UndergroundRuins_Init_Position showed the one it picked: model 0 for the Rock Peak Chamber, 1 for the Iceberg
// Chamber, 2 for the Iron Chamber and 3, the gimmick's own at first, for the Underground Ruins 2 and 3. It runs on a
// new load and on a reload, so each time the field is set up and loads the gimmick's models again
GauntletUndergroundRuins_Init_ShowNextChamber:
    WorkCmpConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 2
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_ShowNextChamber_RockPeak
    WorkCmpConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 3
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_ShowNextChamber_Iceberg
    WorkCmpConst EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER, 4
    VMJumpIf CMP_EQ, GauntletUndergroundRuins_ShowNextChamber_Iron
    ShowRuinsModel 3
    VMHalt

GauntletUndergroundRuins_ShowNextChamber_RockPeak:
    ShowRuinsModel 0
    VMHalt

GauntletUndergroundRuins_ShowNextChamber_Iceberg:
    ShowRuinsModel 1
    VMHalt

GauntletUndergroundRuins_ShowNextChamber_Iron:
    ShowRuinsModel 2
    VMHalt
    .balign 4, 0

GauntletUndergroundRuins_Movement_Doorway_From13_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 2
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

GauntletUndergroundRuins_Movement_Doorway_From14_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

GauntletUndergroundRuins_Movement_Doorway_From16_Player:
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

GauntletUndergroundRuins_Movement_Doorway_From17_Player:
    Move MOVEMENT_WALK_LEFT_8F, 2
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

GauntletUndergroundRuins_Movement_Doorway_Enter_Player:
    Move MOVEMENT_WALK_UP_16F, 2
    MoveEnd

GauntletUndergroundRuins_Movement_ArriveFromChamber_Player:
    Move MOVEMENT_WALK_DOWN_16F, 3
    MoveEnd
