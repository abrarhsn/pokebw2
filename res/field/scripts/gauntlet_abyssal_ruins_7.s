#include "asm/field_script.inc"
#include "text/script/gauntlet_abyssal_ruins_7.h"

    ScriptEntry GauntletAbyssalRuins7_Trigger_ClimbUp
    ScriptEntry GauntletAbyssalRuins7_Trigger_ClimbDownNorth
    ScriptEntry GauntletAbyssalRuins7_Trigger_ClimbDownSouth
    ScriptEntry GauntletAbyssalRuins7_Event_ArriveFromBelow
    ScriptEntry GauntletAbyssalRuins7_Event_ArriveFromAbove
    ScriptEntriesEnd

// The stairs up to GauntletAbyssalRuins8, the trigger at (41, 25), three tiles wide, as vanilla's
// AbyssalRuins7_Trigger_ClimbToRuins8Medal does: on Yes the player steps onto the middle of the stairs, rises and fades
// out, and on No steps back off the trigger. Vanilla also gave a medal. Its wall in front of the stairs was an NPC,
// which Strength moved, so it is gone and the stairs need no wall puzzle
GauntletAbyssalRuins7_Trigger_ClimbUp:
    ActorsPauseAll
    SystemMessage GauntletAbyssalRuins7_Text_ClimbUp, 2
    YesNoWindow 0x8010
    SystemMessageClose
    // 1 is No
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins7_ClimbUp_StepBack
    PlayerGetGPosition 0x8011, 0x8012
    WorkCmpConst 0x8011, 41
    VMJumpIf CMP_EQ, GauntletAbyssalRuins7_ClimbUp_FromLeft
    WorkCmpConst 0x8011, 43
    VMJumpIf CMP_EQ, GauntletAbyssalRuins7_ClimbUp_FromRight
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_ClimbUpMiddle_Player
    VMJump GauntletAbyssalRuins7_ClimbUp_Rise

GauntletAbyssalRuins7_ClimbUp_FromLeft:
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_ClimbUpFromLeft_Player
    VMJump GauntletAbyssalRuins7_ClimbUp_Rise

GauntletAbyssalRuins7_ClimbUp_FromRight:
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_ClimbUpFromRight_Player

GauntletAbyssalRuins7_ClimbUp_Rise:
    ActorCommandWait
    PlayerMoveToYAsync 0, 60, 64, 1
    VMSleep 40
    FadeOutBlack
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAbyssalRuins8_Event_ArriveFromBelow)
    MapChangeCore ZONE_ABYSSAL_RUINS_8, 13, 3, 22, 0
    VMJump GauntletAbyssalRuins7_End

GauntletAbyssalRuins7_ClimbUp_StepBack:
    VMCall GauntletAbyssalRuins7_StepBack
    VMJump GauntletAbyssalRuins7_End

// The northern stairs down to GauntletAbyssalRuins6, the trigger at (13, 20), two tiles tall, as vanilla's
// AbyssalRuins7_Trigger_ClimbToAbyssalRuins6 does
GauntletAbyssalRuins7_Trigger_ClimbDownNorth:
    ActorsPauseAll
    SystemMessage GauntletAbyssalRuins7_Text_ClimbDown, 2
    YesNoWindow 0x8010
    SystemMessageClose
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins7_ClimbDownNorth_StepBack
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_ClimbDown_Player
    ActorCommandWait
    PlayerMoveToYAsync 0, 60, 64, 0
    VMSleep 40
    FadeOutBlack
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAbyssalRuins6_Event_ArriveFromAbove)
    MapChangeCore ZONE_ABYSSAL_RUINS_6, 15, 3, 20, 2
    VMJump GauntletAbyssalRuins7_End

GauntletAbyssalRuins7_ClimbDownNorth_StepBack:
    VMCall GauntletAbyssalRuins7_StepBack
    VMJump GauntletAbyssalRuins7_End

// The southern stairs down to GauntletAbyssalRuins6, the trigger at (13, 32), two tiles tall, as vanilla's
// AbyssalRuins7_Trigger_ClimbToAbyssalRuins6LooksLike does
GauntletAbyssalRuins7_Trigger_ClimbDownSouth:
    ActorsPauseAll
    SystemMessage GauntletAbyssalRuins7_Text_ClimbDown, 2
    YesNoWindow 0x8010
    SystemMessageClose
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins7_ClimbDownSouth_StepBack
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_ClimbDown_Player
    ActorCommandWait
    PlayerMoveToYAsync 0, 60, 64, 0
    VMSleep 40
    FadeOutBlack
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAbyssalRuins6_Event_ArriveFromAbove)
    MapChangeCore ZONE_ABYSSAL_RUINS_6, 15, 3, 32, 2
    VMJump GauntletAbyssalRuins7_End

GauntletAbyssalRuins7_ClimbDownSouth_StepBack:
    VMCall GauntletAbyssalRuins7_StepBack

GauntletAbyssalRuins7_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from GauntletAbyssalRuins6, which both its stairs up reserve: the player comes off the stairs as the
// screen fades back in, as vanilla's AbyssalRuins7_Event_FadeInAfterClimb does
GauntletAbyssalRuins7_Event_ArriveFromBelow:
    ActorsPauseAll
    SEPlay SEQ_SE_KAIDAN
    SEWait
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_ArriveFromBelow_Player
    FadeInBlack
    FadeExWait
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from GauntletAbyssalRuins8, which its stairs down reserve, as vanilla's
// AbyssalRuins7_Event_FadeInAfterClimbDown does
GauntletAbyssalRuins7_Event_ArriveFromAbove:
    ActorsPauseAll
    SEPlay SEQ_SE_KAIDAN
    SEWait
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_ArriveFromAbove_Player
    FadeInBlack
    FadeExWait
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// Steps the player one tile back off a stairs' trigger, away from the way they face
GauntletAbyssalRuins7_StepBack:
    PlayerGetDirection 0x8013
    // 0 is up, 1 down, 2 left, 3 right
    WorkCmpConst 0x8013, 0
    VMJumpIf CMP_EQ, GauntletAbyssalRuins7_StepBack_Down
    WorkCmpConst 0x8013, 1
    VMJumpIf CMP_EQ, GauntletAbyssalRuins7_StepBack_Up
    WorkCmpConst 0x8013, 2
    VMJumpIf CMP_EQ, GauntletAbyssalRuins7_StepBack_Right
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_StepLeft_Player
    VMJump GauntletAbyssalRuins7_StepBack_Wait

GauntletAbyssalRuins7_StepBack_Down:
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_StepDown_Player
    VMJump GauntletAbyssalRuins7_StepBack_Wait

GauntletAbyssalRuins7_StepBack_Up:
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_StepUp_Player
    VMJump GauntletAbyssalRuins7_StepBack_Wait

GauntletAbyssalRuins7_StepBack_Right:
    ActorCommandExec 255, GauntletAbyssalRuins7_Movement_StepRight_Player

GauntletAbyssalRuins7_StepBack_Wait:
    ActorCommandWait
    VMReturn
    .balign 4, 0

GauntletAbyssalRuins7_Movement_ClimbUpFromLeft_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

GauntletAbyssalRuins7_Movement_ClimbUpMiddle_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletAbyssalRuins7_Movement_ClimbUpFromRight_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

GauntletAbyssalRuins7_Movement_ClimbDown_Player:
    Move MOVEMENT_WALK_LEFT_8F, 1
    MoveEnd

GauntletAbyssalRuins7_Movement_ArriveFromBelow_Player:
    Move MOVEMENT_WALK_RIGHT_16F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd

GauntletAbyssalRuins7_Movement_ArriveFromAbove_Player:
    Move MOVEMENT_WALK_DOWN_16F, 1
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletAbyssalRuins7_Movement_StepUp_Player:
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletAbyssalRuins7_Movement_StepDown_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletAbyssalRuins7_Movement_StepLeft_Player:
    Move MOVEMENT_WALK_LEFT_8F, 1
    MoveEnd

GauntletAbyssalRuins7_Movement_StepRight_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd
