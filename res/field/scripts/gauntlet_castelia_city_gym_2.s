#include "asm/field_script.inc"

// Entries 1 and 2 are fixed: the gym's gimmick (src/field/gimmick/gimmick_gym_insect.c) starts them by number when the
// player steps onto one of this zone's two rides, so each must stay at its position. 1 starts the ride back to the
// gym's ground floor and 2 the ride back to its upper floor; each fades out and changes the map to the gym, where the
// gimmick runs the ride and ends it with the gym's script 4 or 5. The zone has no warp, so these rides and the gym's
// two that lead here are its only way in and out. The map changes' positions are vanilla's: the ride's curve, not the
// map change, puts the player where the ride lands
    ScriptEntry GauntletCasteliaCityGym2_Event_RideBackToGroundFloor
    ScriptEntry GauntletCasteliaCityGym2_Event_RideBackToUpperFloor
    ScriptEntriesEnd

GauntletCasteliaCityGym2_Event_RideBackToGroundFloor:
    ActorsPauseAll
    VMCall GauntletCasteliaCityGym2_StepIn
    MapChangeCore ZONE_CASTELIA_CITY_GYM, 4, 20, 13, 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletCasteliaCityGym2_Event_RideBackToUpperFloor:
    ActorsPauseAll
    VMCall GauntletCasteliaCityGym2_StepIn
    MapChangeCore ZONE_CASTELIA_CITY_GYM, 8, 0, 4, 2
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The player jumps into the ride, by the direction they face, and the screen fades out. The pairing of direction and
// jump is vanilla's (CasteliaCityGym2_Event_ExitToGym's), kept as it is
GauntletCasteliaCityGym2_StepIn:
    WorkSetConst 0x8020, 0
    PlayerGetDirection 0x8020
    WorkCmpConst 0x8020, 0
    VMJumpIf CMP_EQ, GauntletCasteliaCityGym2_StepIn_Facing0
    WorkCmpConst 0x8020, 1
    VMJumpIf CMP_EQ, GauntletCasteliaCityGym2_StepIn_Facing1
    WorkCmpConst 0x8020, 2
    VMJumpIf CMP_EQ, GauntletCasteliaCityGym2_StepIn_Facing2
    WorkCmpConst 0x8020, 3
    VMJumpIf CMP_EQ, GauntletCasteliaCityGym2_StepIn_Facing3
    VMJump GauntletCasteliaCityGym2_StepIn_FadeOut

GauntletCasteliaCityGym2_StepIn_Facing0:
    ActorCommandExec 255, GauntletCasteliaCityGym2_Movement_RideBackToGroundFloor_Player_1
    VMJump GauntletCasteliaCityGym2_StepIn_FadeOut

GauntletCasteliaCityGym2_StepIn_Facing1:
    ActorCommandExec 255, GauntletCasteliaCityGym2_Movement_RideBackToGroundFloor_Player_2
    VMJump GauntletCasteliaCityGym2_StepIn_FadeOut

GauntletCasteliaCityGym2_StepIn_Facing2:
    ActorCommandExec 255, GauntletCasteliaCityGym2_Movement_RideBackToGroundFloor_Player_3
    VMJump GauntletCasteliaCityGym2_StepIn_FadeOut

GauntletCasteliaCityGym2_StepIn_Facing3:
    ActorCommandExec 255, GauntletCasteliaCityGym2_Movement_RideBackToGroundFloor_Player_4

GauntletCasteliaCityGym2_StepIn_FadeOut:
    ActorCommandWait
    FadeOutBlackQ
    FadeWait
    WorkSetConst 0x8020, 0
    VMReturn
    .balign 4, 0

GauntletCasteliaCityGym2_Movement_RideBackToGroundFloor_Player_1:
    Move MOVEMENT_JUMP_LEFT_1_G8F, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

GauntletCasteliaCityGym2_Movement_RideBackToGroundFloor_Player_2:
    Move MOVEMENT_JUMP_RIGHT_1_G8F, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

GauntletCasteliaCityGym2_Movement_RideBackToGroundFloor_Player_3:
    Move MOVEMENT_JUMP_UP_2_G16F, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

GauntletCasteliaCityGym2_Movement_RideBackToGroundFloor_Player_4:
    Move MOVEMENT_JUMP_DOWN_2_G16F, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd
    .balign 4, 0
