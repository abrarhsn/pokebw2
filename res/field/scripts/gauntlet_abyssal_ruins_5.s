#include "asm/field_script.inc"
#include "text/script/gauntlet_abyssal_ruins_5.h"

    ScriptEntry GauntletAbyssalRuins5_Trigger_ClimbUp
    ScriptEntry GauntletAbyssalRuins5_Event_ArriveFromAbove
    ScriptEntriesEnd

// The stairs up to GauntletAbyssalRuins6, the trigger across the corridor at (80, 76), as vanilla's
// AbyssalRuins5_Trigger_ClimbToAbyssalRuins6 does: on Yes the player steps onto the middle of the stairs, rises and
// fades out, and on No steps back off the trigger. Vanilla's two walls in the corridor were NPCs, so they are gone and
// the stairs need no wall puzzle
GauntletAbyssalRuins5_Trigger_ClimbUp:
    ActorsPauseAll
    SystemMessage GauntletAbyssalRuins5_Text_ClimbUp, 2
    YesNoWindow 0x8010
    SystemMessageClose
    // 1 is No
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins5_ClimbUp_StepBack
    PlayerGetGPosition 0x8011, 0x8012
    WorkCmpConst 0x8011, 80
    VMJumpIf CMP_EQ, GauntletAbyssalRuins5_ClimbUp_FromLeft
    WorkCmpConst 0x8011, 82
    VMJumpIf CMP_EQ, GauntletAbyssalRuins5_ClimbUp_FromRight
    ActorCommandExec 255, GauntletAbyssalRuins5_Movement_ClimbUpMiddle_Player
    VMJump GauntletAbyssalRuins5_ClimbUp_Rise

GauntletAbyssalRuins5_ClimbUp_FromLeft:
    ActorCommandExec 255, GauntletAbyssalRuins5_Movement_ClimbUpFromLeft_Player
    VMJump GauntletAbyssalRuins5_ClimbUp_Rise

GauntletAbyssalRuins5_ClimbUp_FromRight:
    ActorCommandExec 255, GauntletAbyssalRuins5_Movement_ClimbUpFromRight_Player

GauntletAbyssalRuins5_ClimbUp_Rise:
    ActorCommandWait
    PlayerMoveToYAsync 0, 60, 64, 1
    VMSleep 20
    FadeOutBlack
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAbyssalRuins6_Event_ArriveFromBelow)
    MapChangeCore ZONE_ABYSSAL_RUINS_6, 30, 3, 32, 1
    VMJump GauntletAbyssalRuins5_ClimbUp_End

GauntletAbyssalRuins5_ClimbUp_StepBack:
    VMCall GauntletAbyssalRuins5_StepBack

GauntletAbyssalRuins5_ClimbUp_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from GauntletAbyssalRuins6, which its stairs down reserve: the player comes down the stairs as the
// screen fades back in, as vanilla's AbyssalRuins5_Event_FadeInAfterClimb does
GauntletAbyssalRuins5_Event_ArriveFromAbove:
    ActorsPauseAll
    SEPlay SEQ_SE_KAIDAN
    SEWait
    FadeInBlackQ
    FadeWait
    ActorCommandExec 255, GauntletAbyssalRuins5_Movement_ArriveFromAbove_Player
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// Steps the player one tile back off the stairs' trigger, away from the way they face
GauntletAbyssalRuins5_StepBack:
    PlayerGetDirection 0x8013
    // 0 is up, 1 down, 2 left, 3 right
    WorkCmpConst 0x8013, 0
    VMJumpIf CMP_EQ, GauntletAbyssalRuins5_StepBack_Down
    WorkCmpConst 0x8013, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins5_StepBack_Up
    WorkCmpConst 0x8013, 2
    VMJumpIf CMP_EQ, GauntletAbyssalRuins5_StepBack_Right
    ActorCommandExec 255, GauntletAbyssalRuins5_Movement_StepLeft_Player
    VMJump GauntletAbyssalRuins5_StepBack_Wait

GauntletAbyssalRuins5_StepBack_Down:
    ActorCommandExec 255, GauntletAbyssalRuins5_Movement_StepDown_Player
    VMJump GauntletAbyssalRuins5_StepBack_Wait

GauntletAbyssalRuins5_StepBack_Up:
    ActorCommandExec 255, GauntletAbyssalRuins5_Movement_StepUp_Player
    VMJump GauntletAbyssalRuins5_StepBack_Wait

GauntletAbyssalRuins5_StepBack_Right:
    ActorCommandExec 255, GauntletAbyssalRuins5_Movement_StepRight_Player

GauntletAbyssalRuins5_StepBack_Wait:
    ActorCommandWait
    VMReturn
    .balign 4, 0

GauntletAbyssalRuins5_Movement_ClimbUpFromLeft_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

GauntletAbyssalRuins5_Movement_ClimbUpMiddle_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletAbyssalRuins5_Movement_ClimbUpFromRight_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

GauntletAbyssalRuins5_Movement_ArriveFromAbove_Player:
    Move MOVEMENT_WALK_DOWN_16F, 1
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletAbyssalRuins5_Movement_StepUp_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletAbyssalRuins5_Movement_StepDown_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletAbyssalRuins5_Movement_StepLeft_Player:
    Move MOVEMENT_WALK_LEFT_8F, 1
    MoveEnd

GauntletAbyssalRuins5_Movement_StepRight_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd
