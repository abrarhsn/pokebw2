#include "asm/field_script.inc"
#include "text/script/gauntlet_abyssal_ruins_8.h"

    ScriptEntry GauntletAbyssalRuins8_Trigger_ClimbDown
    ScriptEntry GauntletAbyssalRuins8_Event_ArriveFromBelow
    ScriptEntriesEnd

// The stairs down to GauntletAbyssalRuins7, the trigger at (12, 21), three tiles wide, as vanilla's
// AbyssalRuins8_Trigger_ClimbToAbyssalRuins7 does: on Yes the player steps onto the middle of the stairs, sinks and
// fades out, and on No steps back off the trigger
GauntletAbyssalRuins8_Trigger_ClimbDown:
    ActorsPauseAll
    SystemMessage GauntletAbyssalRuins8_Text_ClimbDown, 2
    YesNoWindow 0x8010
    SystemMessageClose
    // 1 is No
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins8_ClimbDown_StepBack
    PlayerGetGPosition 0x8011, 0x8012
    WorkCmpConst 0x8011, 12
    VMJumpIf CMP_EQ, GauntletAbyssalRuins8_ClimbDown_FromLeft
    WorkCmpConst 0x8011, 14
    VMJumpIf CMP_EQ, GauntletAbyssalRuins8_ClimbDown_FromRight
    ActorCommandExec 255, GauntletAbyssalRuins8_Movement_ClimbDownMiddle_Player
    VMJump GauntletAbyssalRuins8_ClimbDown_Sink

GauntletAbyssalRuins8_ClimbDown_FromLeft:
    ActorCommandExec 255, GauntletAbyssalRuins8_Movement_ClimbDownFromLeft_Player
    VMJump GauntletAbyssalRuins8_ClimbDown_Sink

GauntletAbyssalRuins8_ClimbDown_FromRight:
    ActorCommandExec 255, GauntletAbyssalRuins8_Movement_ClimbDownFromRight_Player

GauntletAbyssalRuins8_ClimbDown_Sink:
    ActorCommandWait
    PlayerMoveToYAsync 0, 60, 64, 0
    VMSleep 40
    FadeOutBlack
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAbyssalRuins7_Event_ArriveFromAbove)
    MapChangeCore ZONE_ABYSSAL_RUINS_7, 42, 3, 24, 1
    VMJump GauntletAbyssalRuins8_ClimbDown_End

GauntletAbyssalRuins8_ClimbDown_StepBack:
    VMCall GauntletAbyssalRuins8_StepBack

GauntletAbyssalRuins8_ClimbDown_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from GauntletAbyssalRuins7, which its stairs up reserve: the player comes off the stairs as the screen
// fades back in, as vanilla's AbyssalRuins8_Event_FadeInPlaceSign does
GauntletAbyssalRuins8_Event_ArriveFromBelow:
    ActorsPauseAll
    SEPlay SEQ_SE_KAIDAN
    SEWait
    ActorCommandExec 255, GauntletAbyssalRuins8_Movement_ArriveFromBelow_Player
    FadeInBlack
    FadeWait
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// Steps the player one tile back off the stairs' trigger, away from the way they face
GauntletAbyssalRuins8_StepBack:
    PlayerGetDirection 0x8013
    // 0 is up, 1 down, 2 left, 3 right
    WorkCmpConst 0x8013, 0
    VMJumpIf CMP_EQ, GauntletAbyssalRuins8_StepBack_Down
    WorkCmpConst 0x8013, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins8_StepBack_Up
    WorkCmpConst 0x8013, 2
    VMJumpIf CMP_EQ, GauntletAbyssalRuins8_StepBack_Right
    ActorCommandExec 255, GauntletAbyssalRuins8_Movement_StepLeft_Player
    VMJump GauntletAbyssalRuins8_StepBack_Wait

GauntletAbyssalRuins8_StepBack_Down:
    ActorCommandExec 255, GauntletAbyssalRuins8_Movement_StepDown_Player
    VMJump GauntletAbyssalRuins8_StepBack_Wait

GauntletAbyssalRuins8_StepBack_Up:
    ActorCommandExec 255, GauntletAbyssalRuins8_Movement_StepUp_Player
    VMJump GauntletAbyssalRuins8_StepBack_Wait

GauntletAbyssalRuins8_StepBack_Right:
    ActorCommandExec 255, GauntletAbyssalRuins8_Movement_StepRight_Player

GauntletAbyssalRuins8_StepBack_Wait:
    ActorCommandWait
    VMReturn
    .balign 4, 0

GauntletAbyssalRuins8_Movement_ClimbDownFromLeft_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

GauntletAbyssalRuins8_Movement_ClimbDownMiddle_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletAbyssalRuins8_Movement_ClimbDownFromRight_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

GauntletAbyssalRuins8_Movement_ArriveFromBelow_Player:
    Move MOVEMENT_WALK_UP_16F, 1
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletAbyssalRuins8_Movement_StepUp_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletAbyssalRuins8_Movement_StepDown_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletAbyssalRuins8_Movement_StepLeft_Player:
    Move MOVEMENT_WALK_LEFT_8F, 1
    MoveEnd

GauntletAbyssalRuins8_Movement_StepRight_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd
