#include "asm/field_script.inc"

// Entries 1 to 5 are fixed: the gym's gimmick (src/field/gimmick/gimmick_gym_insect.c) starts them by number, from the
// ride the player steps onto, so each must stay at its position. 1 starts every ride of the gym, 2 ends a ride within
// the gym and 3 a ride that leaves for the second zone (ZONE_CASTELIA_CITY_GYM_2), and 4 and 5 end the two rides that
// come back from it, to the ground floor and to the upper floor. The gimmick gives each script the ride's index in
// 0x8000 and its end parameter in 0x8001. The rides start no battle, and the shortcut from the ground floor into the
// second zone, which vanilla's script 4 opened by setting EVENT_FLAG_CASTELIA_CITY_GYM_FOUND_INSECT_OBJECT, stays shut
    ScriptEntry GauntletCasteliaCityGym_Event_RideStart
    ScriptEntry GauntletCasteliaCityGym_Event_RideEnd
    ScriptEntry GauntletCasteliaCityGym_Event_RideToSecondZone
    ScriptEntry GauntletCasteliaCityGym_Event_RideBackToGroundFloor
    ScriptEntry GauntletCasteliaCityGym_Event_RideBackToUpperFloor
    ScriptEntriesEnd

// The start of a ride: the cocoon's effect, and the player steps into it from the direction they face
GauntletCasteliaCityGym_Event_RideStart:
    WorkSetConst 0x8020, 0
    PlayerGetDirection 0x8020
    GymInsectShowEffect
    // 0 up, 2 left, 3 right
    WorkCmpConst 0x8020, 0
    VMJumpIf CMP_EQ, GauntletCasteliaCityGym_RideStart_Up
    WorkCmpConst 0x8020, 2
    VMJumpIf CMP_EQ, GauntletCasteliaCityGym_RideStart_Left
    WorkCmpConst 0x8020, 3
    VMJumpIf CMP_EQ, GauntletCasteliaCityGym_RideStart_Right
    VMJump GauntletCasteliaCityGym_RideStart_Enter

GauntletCasteliaCityGym_RideStart_Up:
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideStart_Player_1
    VMJump GauntletCasteliaCityGym_RideStart_Enter

GauntletCasteliaCityGym_RideStart_Left:
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideStart_Player_2
    VMJump GauntletCasteliaCityGym_RideStart_Enter

GauntletCasteliaCityGym_RideStart_Right:
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideStart_Player_3

GauntletCasteliaCityGym_RideStart_Enter:
    ActorCommandWait
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideStart_Player_4
    ActorCommandWait
    WorkSetConst 0x8020, 0
    VMHalt

// The end of a ride within the gym: the player steps off, by the ride's end parameter (sRides gives these rides only 1
// and 3)
GauntletCasteliaCityGym_Event_RideEnd:
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideEnd_Player_1
    ActorCommandWait
    WorkCmpConst 0x8001, 1
    VMJumpIf CMP_EQ, GauntletCasteliaCityGym_RideEnd_JumpOff
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideEnd_Player_3
    VMJump GauntletCasteliaCityGym_RideEnd_Land

GauntletCasteliaCityGym_RideEnd_JumpOff:
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideEnd_Player_2

GauntletCasteliaCityGym_RideEnd_Land:
    SEPlay SEQ_SE_GYM_M03
    ActorCommandWait
    VMHalt

// The end of a ride to the second zone, with the screen faded out: ride 14, from the upper floor, arrives by the second
// zone's ride back to the upper floor, and ride 8, the shortcut from the ground floor, by its ride back to the ground
// floor
GauntletCasteliaCityGym_Event_RideToSecondZone:
    WorkCmpConst 0x8000, 14
    VMJumpIf CMP_EQ, GauntletCasteliaCityGym_RideToSecondZone_FromUpperFloor
    MapChangeCore ZONE_CASTELIA_CITY_GYM_2, 9, 65535, 13, 0
    VMJump GauntletCasteliaCityGym_RideToSecondZone_Arrive

GauntletCasteliaCityGym_RideToSecondZone_FromUpperFloor:
    MapChangeCore ZONE_CASTELIA_CITY_GYM_2, 15, 65535, 20, 0

GauntletCasteliaCityGym_RideToSecondZone_Arrive:
    FadeInBlackQ
    FadeWait
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideToSecondZone_Player
    SEPlay SEQ_SE_GYM_M03
    ActorCommandWait
    VMHalt

// The end of the second zone's ride back to the ground floor
GauntletCasteliaCityGym_Event_RideBackToGroundFloor:
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideEnd_Player_1
    ActorCommandWait
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideBackToGroundFloor_Player
    SEPlay SEQ_SE_GYM_M03
    ActorCommandWait
    VMHalt

// The end of the second zone's ride back to the upper floor
GauntletCasteliaCityGym_Event_RideBackToUpperFloor:
    ActorCommandExec 255, GauntletCasteliaCityGym_Movement_RideBackToUpperFloor_Player
    SEPlay SEQ_SE_GYM_M03
    ActorCommandWait
    VMHalt
    .balign 4, 0

GauntletCasteliaCityGym_Movement_RideStart_Player_1:
    Move MOVEMENT_EXCLAMATION_MARK, 1
    Move MOVEMENT_STAY_WALK_UP_2F, 2
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_SET_ANIM_PAUSE_FLAG, 1
    Move MOVEMENT_WALK_UP_2F, 2
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_CLEAR_ANIM_PAUSE_FLAG, 1
    MoveEnd

GauntletCasteliaCityGym_Movement_RideStart_Player_2:
    Move MOVEMENT_EXCLAMATION_MARK, 1
    Move MOVEMENT_STAY_WALK_LEFT_2F, 2
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_SET_ANIM_PAUSE_FLAG, 1
    Move MOVEMENT_WALK_LEFT_2F, 2
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_CLEAR_ANIM_PAUSE_FLAG, 1
    MoveEnd

GauntletCasteliaCityGym_Movement_RideStart_Player_3:
    Move MOVEMENT_EXCLAMATION_MARK, 1
    Move MOVEMENT_STAY_WALK_RIGHT_2F, 2
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_SET_ANIM_PAUSE_FLAG, 1
    Move MOVEMENT_WALK_RIGHT_2F, 2
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_CLEAR_ANIM_PAUSE_FLAG, 1
    MoveEnd

GauntletCasteliaCityGym_Movement_RideStart_Player_4:
    Move MOVEMENT_SET_HIDDEN_FLAG, 1
    MoveEnd

GauntletCasteliaCityGym_Movement_RideEnd_Player_1:
    Move MOVEMENT_CLEAR_HIDDEN_FLAG, 1
    MoveEnd

GauntletCasteliaCityGym_Movement_RideEnd_Player_2:
    Move MOVEMENT_JUMP_DOWN_2_G16F, 1
    MoveEnd

GauntletCasteliaCityGym_Movement_RideEnd_Player_3:
    Move MOVEMENT_JUMP_RIGHT_2_G16F, 1
    MoveEnd

GauntletCasteliaCityGym_Movement_RideToSecondZone_Player:
    Move MOVEMENT_JUMP_UP_1_G8F, 1
    MoveEnd

GauntletCasteliaCityGym_Movement_RideBackToGroundFloor_Player:
    Move MOVEMENT_CLEAR_HIDDEN_FLAG, 1
    Move MOVEMENT_JUMP_DOWN_2_G16F, 1
    MoveEnd

GauntletCasteliaCityGym_Movement_RideBackToUpperFloor_Player:
    Move MOVEMENT_CLEAR_HIDDEN_FLAG, 1
    Move MOVEMENT_JUMP_LEFT_2_G16F, 1
    MoveEnd
    .balign 4, 0
