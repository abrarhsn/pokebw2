#include "asm/field_script.inc"
#include "text/script/gauntlet_anville_town.h"

    ScriptEntry GauntletAnvilleTown_Event_ArriveByTrain
    ScriptEntry GauntletAnvilleTown_Npc_TrainToGearStation
    ScriptEntriesEnd

GauntletAnvilleTown_Event_ArriveByTrain:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletAnvilleTown_Npc_TrainToGearStation:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletAnvilleTown_Text_TrainToNimbasa, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAnvilleTown_TrainToGearStation_Stay
    // The player walks to the train's door below the agent, from the side they stand on, and the train leaves
    PlayerGetDirection 0x8010
    WorkCmpConst 0x8010, 0
    VMJumpIf CMP_EQ, GauntletAnvilleTown_TrainToGearStation_BoardFacingUp
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAnvilleTown_TrainToGearStation_BoardFacingDown
    ActorCommandExec 255, GauntletAnvilleTown_Movement_BoardFromTheSide_Player
    VMSleep 8
    ActorCommandExec 2, GauntletAnvilleTown_Movement_Board_DepotAgent
    ActorCommandWait
    VMJump GauntletAnvilleTown_TrainToGearStation_Leave

GauntletAnvilleTown_TrainToGearStation_BoardFacingUp:
    ActorCommandExec 255, GauntletAnvilleTown_Movement_BoardFacingUp_Player
    ActorCommandWait
    VMJump GauntletAnvilleTown_TrainToGearStation_Leave

GauntletAnvilleTown_TrainToGearStation_BoardFacingDown:
    ActorCommandExec 255, GauntletAnvilleTown_Movement_BoardFacingDown_Player
    VMSleep 24
    ActorCommandExec 2, GauntletAnvilleTown_Movement_Board_DepotAgent
    ActorCommandWait

GauntletAnvilleTown_TrainToGearStation_Leave:
    VMSleep 16
    FadeOutBlackQ
    FadeWait
    VMSleep 15
    SEPlay SEQ_SE_BDEMO_02
    VMSleep 30
    RTReserveScript SCRIPT_ID(GauntletGearStation9_Event_ArriveByTrain)
    MapChangeCore ZONE_GEAR_STATION_9, 16, 0, 14, 1

GauntletAnvilleTown_TrainToGearStation_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletAnvilleTown_Movement_BoardFacingUp_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_STAY_WALK_RIGHT_8F, 1
    MoveEnd

GauntletAnvilleTown_Movement_BoardFacingDown_Player:
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 3
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd

GauntletAnvilleTown_Movement_BoardFromTheSide_Player:
    Move MOVEMENT_WALK_DOWN_8F, 2
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd

GauntletAnvilleTown_Movement_Board_DepotAgent:
    Move MOVEMENT_STAY_WALK_DOWN_8F, 1
    MoveEnd
