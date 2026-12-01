#include "asm/field_script.inc"

    ScriptEntry GauntletOpelucidCityGym_Init_Setup
    ScriptEntry GauntletOpelucidCityGym_Trigger_MoveUp
    ScriptEntry GauntletOpelucidCityGym_Trigger_MoveDown
    ScriptEntry GauntletOpelucidCityGym_Trigger_MoveLeft
    ScriptEntry GauntletOpelucidCityGym_Trigger_MoveRight
    ScriptEntry GauntletOpelucidCityGym_Trigger_Button
    ScriptEntriesEnd

// Opelucid City's gym. Nothing starts these scripts by number: the map script runs from the events' map scripts, and
// each other script from its triggers

// When the zone loads: puts the statues back at the entrance, as vanilla's OpelucidCityGym_Init_ResetGimmick does, and
// sets the state that vanilla's Veterans left once beaten. The statues climb a tier only once its Veterans are beaten
// and its button pressed (src/field/gimmick/gimmick_gym_opelucid.c reads their trainer flags), so the five flags are
// set and the upper tiers' buttons count as pressed. The first tier's button stays the player's to press: its trigger
// runs while its work is 1, which vanilla's first Veteran set after the battle. The four works 0x4000 to 0x4003 arm the
// four sets of statue triggers; at the entrance only the first, and only once the button is pressed
GauntletOpelucidCityGym_Init_Setup:
    GimmickResetOpelucid
    TrainerFlagSet TRAINER_VETERAN_LUCIUS
    TrainerFlagSet TRAINER_VETERAN_JERRY
    TrainerFlagSet TRAINER_VETERAN_RHONA
    TrainerFlagSet TRAINER_VETERAN_RON
    TrainerFlagSet TRAINER_VETERAN_DENAE
    WorkSetConst EVENT_WORK_OPELUCID_CITY_GYM_VETERAN_DEFENSE_OFFENSE_TALK, 2
    WorkSetConst EVENT_WORK_OPELUCID_CITY_GYM_VETERAN_TRIPLE_ROTATION_TALK, 2
    WorkSetConst EVENT_WORK_LOCAL_00, 0
    WorkSetConst EVENT_WORK_LOCAL_01, 0
    WorkSetConst EVENT_WORK_LOCAL_02, 0
    WorkSetConst EVENT_WORK_LOCAL_03, 0
    WorkCmpConst EVENT_WORK_OPELUCID_CITY_GYM_BUTTON_STATE, 2
    VMJumpIf CMP_EQ, GauntletOpelucidCityGym_Setup_ButtonPressed
    WorkSetConst EVENT_WORK_OPELUCID_CITY_GYM_BUTTON_STATE, 1
    VMHalt

GauntletOpelucidCityGym_Setup_ButtonPressed:
    WorkSetConst EVENT_WORK_LOCAL_00, 1
    VMHalt

// The statue triggers, by the way they move the statues: up and down a tier, or to the left or right column. The
// player steps off the glowing triangle and faces up before the statues move, as in vanilla. Vanilla's right-hand set
// is named OpelucidCityGym_Trigger_MoveDBattle, but it starts no battle: the battle after it in vanilla's file is the
// Veterans' own
GauntletOpelucidCityGym_Trigger_MoveUp:
    ActorsPauseAll
    SEPlay SEQ_SE_SW_DRGGYM_06
    ActorCommandExec 255, GauntletOpelucidCityGym_Movement_MoveUp_Player
    ActorCommandWait
    ActorCommandExec 255, GauntletOpelucidCityGym_Movement_FaceUp_Player
    ActorCommandWait
    OpelucidGymCallMove 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletOpelucidCityGym_Trigger_MoveDown:
    ActorsPauseAll
    SEPlay SEQ_SE_SW_DRGGYM_06
    ActorCommandExec 255, GauntletOpelucidCityGym_Movement_MoveDown_Player
    ActorCommandWait
    ActorCommandExec 255, GauntletOpelucidCityGym_Movement_FaceUp_Player
    ActorCommandWait
    OpelucidGymCallMove 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletOpelucidCityGym_Trigger_MoveLeft:
    ActorsPauseAll
    SEPlay SEQ_SE_SW_DRGGYM_06
    ActorCommandExec 255, GauntletOpelucidCityGym_Movement_MoveLeft_Player
    ActorCommandWait
    ActorCommandExec 255, GauntletOpelucidCityGym_Movement_FaceUp_Player
    ActorCommandWait
    OpelucidGymCallMove 2
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletOpelucidCityGym_Trigger_MoveRight:
    ActorsPauseAll
    SEPlay SEQ_SE_SW_DRGGYM_06
    ActorCommandExec 255, GauntletOpelucidCityGym_Movement_MoveRight_Player
    ActorCommandWait
    ActorCommandExec 255, GauntletOpelucidCityGym_Movement_FaceUp_Player
    ActorCommandWait
    OpelucidGymCallMove 3
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The first tier's button, which runs while its work is 1: presses it and arms the statue triggers of the stage
GauntletOpelucidCityGym_Trigger_Button:
    ActorsPauseAll
    WorkCmpConst EVENT_WORK_OPELUCID_CITY_GYM_BUTTON_STATE, 1
    VMJumpIf CMP_NE, GauntletOpelucidCityGym_Button_Done
    OpelucidGymCallButton 0
    WorkSetConst EVENT_WORK_OPELUCID_CITY_GYM_BUTTON_STATE, 2
    OpelucidGymRefreshVars

GauntletOpelucidCityGym_Button_Done:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletOpelucidCityGym_Movement_FaceUp_Player:
    Move MOVEMENT_STAY_WALK_UP_8F, 1
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

GauntletOpelucidCityGym_Movement_MoveUp_Player:
    Move MOVEMENT_STAY_WALK_DOWN_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletOpelucidCityGym_Movement_MoveDown_Player:
    Move MOVEMENT_STAY_WALK_UP_8F, 1
    Move MOVEMENT_FACE_UP, 1
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletOpelucidCityGym_Movement_MoveLeft_Player:
    Move MOVEMENT_STAY_WALK_RIGHT_8F, 1
    Move MOVEMENT_FACE_RIGHT, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd

GauntletOpelucidCityGym_Movement_MoveRight_Player:
    Move MOVEMENT_STAY_WALK_LEFT_8F, 1
    Move MOVEMENT_FACE_LEFT, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    MoveEnd
