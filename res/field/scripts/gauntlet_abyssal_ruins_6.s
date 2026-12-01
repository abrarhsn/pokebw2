#include "asm/field_script.inc"
#include "text/script/gauntlet_abyssal_ruins_6.h"

    ScriptEntry GauntletAbyssalRuins6_Trigger_ClimbUpNorth
    ScriptEntry GauntletAbyssalRuins6_Trigger_ClimbUpSouth
    ScriptEntry GauntletAbyssalRuins6_Trigger_ClimbDown
    ScriptEntry GauntletAbyssalRuins6_Event_ArriveFromBelow
    ScriptEntry GauntletAbyssalRuins6_Event_ArriveFromAbove
    ScriptEntriesEnd

// The northern stairs up to GauntletAbyssalRuins7, the trigger at (14, 20), two tiles tall, as vanilla's
// AbyssalRuins6_Trigger_ClimbToAbyssalRuins7 does: on Yes the player steps onto the stairs, rises and fades out, and on
// No steps back off the trigger. Vanilla's wall in the corridor west of the stairs was an NPC, which Flash moved, so it
// is gone and the stairs need no wall puzzle
GauntletAbyssalRuins6_Trigger_ClimbUpNorth:
    ActorsPauseAll
    SystemMessage GauntletAbyssalRuins6_Text_ClimbUp, 2
    YesNoWindow 0x8010
    SystemMessageClose
    // 1 is No
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_ClimbUpNorth_StepBack
    PlayerGetGPosition 0x8011, 0x8012
    WorkCmpConst 0x8012, 21
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_ClimbUpNorth_FromBelow
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ClimbUp_Player
    VMJump GauntletAbyssalRuins6_ClimbUpNorth_Rise

GauntletAbyssalRuins6_ClimbUpNorth_FromBelow:
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ClimbUpFromBelow_Player

GauntletAbyssalRuins6_ClimbUpNorth_Rise:
    ActorCommandWait
    PlayerMoveToYAsync 0, 60, 64, 1
    VMSleep 40
    FadeOutBlack
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAbyssalRuins7_Event_ArriveFromBelow)
    MapChangeCore ZONE_ABYSSAL_RUINS_7, 12, 3, 20, 3
    VMJump GauntletAbyssalRuins6_End

GauntletAbyssalRuins6_ClimbUpNorth_StepBack:
    VMCall GauntletAbyssalRuins6_StepBack
    VMJump GauntletAbyssalRuins6_End

// The southern stairs up to GauntletAbyssalRuins7, the trigger at (14, 32), two tiles tall, as vanilla's
// AbyssalRuins6_Trigger_ClimbToAbyssalRuins7LooksLike does
GauntletAbyssalRuins6_Trigger_ClimbUpSouth:
    ActorsPauseAll
    SystemMessage GauntletAbyssalRuins6_Text_ClimbUp, 2
    YesNoWindow 0x8010
    SystemMessageClose
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_ClimbUpSouth_StepBack
    PlayerGetGPosition 0x8011, 0x8012
    WorkCmpConst 0x8012, 33
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_ClimbUpSouth_FromBelow
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ClimbUp_Player
    VMJump GauntletAbyssalRuins6_ClimbUpSouth_Rise

GauntletAbyssalRuins6_ClimbUpSouth_FromBelow:
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ClimbUpFromBelow_Player

GauntletAbyssalRuins6_ClimbUpSouth_Rise:
    ActorCommandWait
    PlayerMoveToYAsync 0, 60, 64, 1
    VMSleep 40
    FadeOutBlack
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAbyssalRuins7_Event_ArriveFromBelow)
    MapChangeCore ZONE_ABYSSAL_RUINS_7, 12, 3, 32, 3
    VMJump GauntletAbyssalRuins6_End

GauntletAbyssalRuins6_ClimbUpSouth_StepBack:
    VMCall GauntletAbyssalRuins6_StepBack
    VMJump GauntletAbyssalRuins6_End

// The stairs down to GauntletAbyssalRuins5, the trigger at (29, 32), three tiles wide and two tall, as vanilla's
// AbyssalRuins6_Trigger_ClimbToAbyssalRuins5 does, with its moves to the stairs from each tile
GauntletAbyssalRuins6_Trigger_ClimbDown:
    ActorsPauseAll
    SystemMessage GauntletAbyssalRuins6_Text_ClimbDown, 2
    YesNoWindow 0x8010
    SystemMessageClose
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_ClimbDown_StepBack
    PlayerGetGPosition 0x8011, 0x8012
    WorkCmpConst 0x8011, 29
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_ClimbDown_FromLeft
    WorkCmpConst 0x8011, 30
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_ClimbDown_FromMiddle
    WorkCmpConst 0x8012, 32
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_ClimbDown_FromRight
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ClimbDownFromBelowRight_Player
    VMJump GauntletAbyssalRuins6_ClimbDown_Sink

GauntletAbyssalRuins6_ClimbDown_FromLeft:
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ClimbDownFromLeft_Player
    VMJump GauntletAbyssalRuins6_ClimbDown_Sink

GauntletAbyssalRuins6_ClimbDown_FromMiddle:
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ClimbDownFromMiddle_Player
    VMJump GauntletAbyssalRuins6_ClimbDown_Sink

GauntletAbyssalRuins6_ClimbDown_FromRight:
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ClimbDownFromRight_Player

GauntletAbyssalRuins6_ClimbDown_Sink:
    ActorCommandWait
    PlayerMoveToYAsync 0, 60, 64, 0
    VMSleep 40
    FadeOutBlack
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAbyssalRuins5_Event_ArriveFromAbove)
    MapChangeCore ZONE_ABYSSAL_RUINS_5, 81, 3, 75, 1
    VMJump GauntletAbyssalRuins6_End

GauntletAbyssalRuins6_ClimbDown_StepBack:
    VMCall GauntletAbyssalRuins6_StepBack

GauntletAbyssalRuins6_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from GauntletAbyssalRuins5, which its stairs up reserve: the player comes off the stairs as the screen
// fades back in, as vanilla's AbyssalRuins6_Event_FadeInAfterClimb does
GauntletAbyssalRuins6_Event_ArriveFromBelow:
    ActorsPauseAll
    SEPlay SEQ_SE_KAIDAN
    SEWait
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ArriveFromBelow_Player
    FadeInBlack
    FadeWait
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from GauntletAbyssalRuins7, which both its stairs down reserve, as vanilla's
// AbyssalRuins6_Event_FadeInAfterClimbDown does
GauntletAbyssalRuins6_Event_ArriveFromAbove:
    ActorsPauseAll
    SEPlay SEQ_SE_KAIDAN
    SEWait
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_ArriveFromAbove_Player
    FadeInBlack
    FadeWait
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// Steps the player one tile back off a stairs' trigger, away from the way they face
GauntletAbyssalRuins6_StepBack:
    PlayerGetDirection 0x8013
    // 0 is up, 1 down, 2 left, 3 right
    WorkCmpConst 0x8013, 0
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_StepBack_Down
    WorkCmpConst 0x8013, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_StepBack_Up
    WorkCmpConst 0x8013, 2
    VMJumpIf CMP_EQ, GauntletAbyssalRuins6_StepBack_Right
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_StepLeft_Player
    VMJump GauntletAbyssalRuins6_StepBack_Wait

GauntletAbyssalRuins6_StepBack_Down:
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_StepDown_Player
    VMJump GauntletAbyssalRuins6_StepBack_Wait

GauntletAbyssalRuins6_StepBack_Up:
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_StepUp_Player
    VMJump GauntletAbyssalRuins6_StepBack_Wait

GauntletAbyssalRuins6_StepBack_Right:
    ActorCommandExec 255, GauntletAbyssalRuins6_Movement_StepRight_Player

GauntletAbyssalRuins6_StepBack_Wait:
    ActorCommandWait
    VMReturn
    .balign 4, 0

GauntletAbyssalRuins6_Movement_ClimbUp_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_ClimbUpFromBelow_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_FACE_RIGHT, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_ClimbDownFromLeft_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_ClimbDownFromMiddle_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_ClimbDownFromRight_Player:
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_ClimbDownFromBelowRight_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_ArriveFromBelow_Player:
    Move MOVEMENT_WALK_DOWN_16F, 1
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_ArriveFromAbove_Player:
    Move MOVEMENT_WALK_LEFT_16F, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_StepUp_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_StepDown_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_StepLeft_Player:
    Move MOVEMENT_WALK_LEFT_8F, 1
    MoveEnd

GauntletAbyssalRuins6_Movement_StepRight_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd
