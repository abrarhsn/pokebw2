#include "asm/field_script.inc"
#include "text/script/gauntlet_gear_station_9.h"

// Script plugin 1, the Battle Subway's, which the zone loads: the train is its gimmick's, and Tool drives it

    ScriptEntry GauntletGearStation9_Init_Train
    ScriptEntry GauntletGearStation9_Npc_AnvilleTrain
    ScriptEntry GauntletGearStation9_Trigger_AnvilleTrain
    ScriptEntry GauntletGearStation9_Event_ArriveByTrain
    ScriptEntriesEnd

// Both map scripts start the effect of the train at the platform, which the departure animates, as vanilla's did
GauntletGearStation9_Init_Train:
    Tool 34, 0, 0, 0
    VMHalt

GauntletGearStation9_Npc_AnvilleTrain:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye

GauntletGearStation9_AnvilleTrain_Ask:
    ActorMessage MSGFILE_SCRIPT, GauntletGearStation9_Text_TrainToAnville, 0, 2, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletGearStation9_AnvilleTrain_Stay
    // The player and the agent walk onto the train, from the side the player stands on, and it leaves
    Tool 23, 255, 0, 0
    PlayerGetDirection 0x8010
    WorkCmpConst 0x8010, 0
    VMJumpIf CMP_EQ, GauntletGearStation9_AnvilleTrain_BoardFacingUp
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletGearStation9_AnvilleTrain_BoardFacingDown
    WorkCmpConst 0x8010, 2
    VMJumpIf CMP_EQ, GauntletGearStation9_AnvilleTrain_BoardFacingLeft
    ActorCommandExec 0, GauntletGearStation9_Movement_Board_DepotAgent
    ActorCommandExec 255, GauntletGearStation9_Movement_BoardFacingRight_Player
    VMJump GauntletGearStation9_AnvilleTrain_Leave

GauntletGearStation9_AnvilleTrain_BoardFacingUp:
    ActorCommandExec 0, GauntletGearStation9_Movement_Board_DepotAgent
    ActorCommandExec 255, GauntletGearStation9_Movement_BoardFacingUp_Player
    VMJump GauntletGearStation9_AnvilleTrain_Leave

GauntletGearStation9_AnvilleTrain_BoardFacingDown:
    ActorCommandExec 0, GauntletGearStation9_Movement_Board_DepotAgent
    ActorCommandExec 255, GauntletGearStation9_Movement_BoardFacingDown_Player
    VMJump GauntletGearStation9_AnvilleTrain_Leave

GauntletGearStation9_AnvilleTrain_BoardFacingLeft:
    ActorCommandExec 0, GauntletGearStation9_Movement_BoardFacingLeft_DepotAgent
    ActorCommandExec 255, GauntletGearStation9_Movement_BoardFacingLeft_Player

GauntletGearStation9_AnvilleTrain_Leave:
    ActorCommandWait
    Tool 19, 3, 0, 0
    SEPlay SEQ_SE_BDEMO_01
    VMSleep 20
    SEPlay SEQ_SE_BDEMO_02
    VMSleep 30
    FadeOutBlackQ
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAnvilleTown_Event_ArriveByTrain)
    MapChangeCore ZONE_ANVILLE_TOWN, 22, 0, 54, 2
    VMJump GauntletGearStation9_AnvilleTrain_End

// No: a player who stepped onto the trigger above or below the agent steps back off it
GauntletGearStation9_AnvilleTrain_Stay:
    ActorGetGPosition 255, 0x8008, 0x8009
    WorkCmpConst 0x8009, 14
    VMJumpIf CMP_EQ, GauntletGearStation9_AnvilleTrain_StepBack
    WorkCmpConst 0x8009, 16
    VMJumpIf CMP_EQ, GauntletGearStation9_AnvilleTrain_StepBack
    VMJump GauntletGearStation9_AnvilleTrain_End

GauntletGearStation9_AnvilleTrain_StepBack:
    ActorCommandExec 255, GauntletGearStation9_Movement_StepBack_Player
    ActorCommandExec 0, GauntletGearStation9_Movement_StepBack_DepotAgent
    ActorCommandWait

GauntletGearStation9_AnvilleTrain_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The trigger in front of the platform turns the player and the agent to face each other, and the agent asks
GauntletGearStation9_Trigger_AnvilleTrain:
    ActorsPauseAll
    ActorGetGPosition 255, 0x8008, 0x8009
    WorkCmpConst 0x8009, 14
    VMJumpIf CMP_EQ, GauntletGearStation9_AnvilleTrain_FromAbove
    WorkCmpConst 0x8009, 16
    VMJumpIf CMP_EQ, GauntletGearStation9_AnvilleTrain_FromBelow
    WorkCmpConst 0x8009, 17
    VMJumpIf CMP_EQ, GauntletGearStation9_AnvilleTrain_FromFarBelow
    VMJump GauntletGearStation9_AnvilleTrain_Ask

GauntletGearStation9_AnvilleTrain_FromAbove:
    ActorCommandExec 255, GauntletGearStation9_Movement_FaceDown
    ActorCommandExec 0, GauntletGearStation9_Movement_FaceUp
    ActorCommandWait
    VMJump GauntletGearStation9_AnvilleTrain_Ask

GauntletGearStation9_AnvilleTrain_FromBelow:
    ActorCommandExec 255, GauntletGearStation9_Movement_FaceUp
    ActorCommandExec 0, GauntletGearStation9_Movement_FaceDown
    ActorCommandWait
    VMJump GauntletGearStation9_AnvilleTrain_Ask

GauntletGearStation9_AnvilleTrain_FromFarBelow:
    ActorCommandExec 255, GauntletGearStation9_Movement_FromFarBelow_Player
    ActorCommandExec 0, GauntletGearStation9_Movement_FaceDown
    ActorCommandWait
    VMJump GauntletGearStation9_AnvilleTrain_Ask

// The player gets off the train from Anville Town, which vanilla's GearStationAgent_Global_ReturnFromSubway does for
// every train: the player stands in the train's door, hidden, and the agent turns to them as the screen fades in
GauntletGearStation9_Event_ArriveByTrain:
    Tool 23, 255, 0, 0
    ActorSetGPosition 255, 16, 0, 13, 1
    Tool 13, 255, 1, 0
    ActorCommandExec 0, GauntletGearStation9_Movement_ArriveByTrain_DepotAgent
    ActorCommandWait
    FadeInBlackQ
    FadeWait
    VMSleep 30
    ActorCommandExec 0, GauntletGearStation9_Movement_ArriveByTrain_DepotAgent_2
    ActorCommandExec 255, GauntletGearStation9_Movement_ArriveByTrain_Player
    ActorCommandWait
    Tool 24, 255, 0, 0
    VMHalt
    .balign 4, 0

GauntletGearStation9_Movement_Board_DepotAgent:
    Move MOVEMENT_WALK_RIGHT_8F, 5
    Move MOVEMENT_STAY_WALK_UP_8F, 1
    MoveEnd

GauntletGearStation9_Movement_BoardFacingLeft_DepotAgent:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 2
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 3
    Move MOVEMENT_STAY_WALK_UP_8F, 1
    MoveEnd

GauntletGearStation9_Movement_BoardFacingUp_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 4
    Move MOVEMENT_WALK_UP_8F, 2
    Move MOVEMENT_WAIT_4F, 4
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

GauntletGearStation9_Movement_BoardFacingDown_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 4
    Move MOVEMENT_WALK_UP_8F, 2
    Move MOVEMENT_WAIT_4F, 4
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

GauntletGearStation9_Movement_BoardFacingLeft_Player:
    Move MOVEMENT_WAIT_16F, 4
    Move MOVEMENT_WALK_RIGHT_8F, 3
    Move MOVEMENT_WALK_UP_8F, 2
    Move MOVEMENT_WAIT_4F, 4
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

GauntletGearStation9_Movement_BoardFacingRight_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 5
    Move MOVEMENT_WALK_UP_8F, 2
    Move MOVEMENT_WAIT_4F, 4
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

GauntletGearStation9_Movement_StepBack_Player:
    Move MOVEMENT_WALK_LEFT_8F, 1
    MoveEnd

GauntletGearStation9_Movement_StepBack_DepotAgent:
    Move MOVEMENT_STAY_WALK_LEFT_8F, 1
    MoveEnd

GauntletGearStation9_Movement_FaceDown:
    Move MOVEMENT_STAY_WALK_DOWN_8F, 1
    MoveEnd

GauntletGearStation9_Movement_FaceUp:
    Move MOVEMENT_STAY_WALK_UP_8F, 1
    MoveEnd

GauntletGearStation9_Movement_FromFarBelow_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletGearStation9_Movement_ArriveByTrain_DepotAgent:
    Move MOVEMENT_FACE_RIGHT, 1
    MoveEnd

GauntletGearStation9_Movement_ArriveByTrain_DepotAgent_2:
    Move MOVEMENT_WAIT_4F, 5
    Move MOVEMENT_WAIT_16F, 5
    Move MOVEMENT_STAY_WALK_DOWN_8F, 1
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_STAY_WALK_LEFT_8F, 1
    MoveEnd

GauntletGearStation9_Movement_ArriveByTrain_Player:
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WAIT_4F, 4
    Move MOVEMENT_WALK_DOWN_8F, 3
    Move MOVEMENT_WALK_LEFT_8F, 5
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_STAY_WALK_RIGHT_8F, 1
    MoveEnd
