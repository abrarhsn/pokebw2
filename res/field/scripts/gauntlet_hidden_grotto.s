#include "asm/field_script.inc"

// The way out: a trigger on the tile where the player arrives, which fires when they walk down from it, and returns
// them to the entrance they came in by. The grotto is empty: what vanilla put in it, its map scripts created.
    ScriptEntry GauntletHiddenGrotto_Trigger_WarpOut
    ScriptEntriesEnd

GauntletHiddenGrotto_Trigger_WarpOut:
    ActorsPauseAll
    ActorCommandExec 255, GauntletHiddenGrotto_Movement_WarpOut_Player
    ActorCommandWait
    SEPlay SEQ_SE_KAIDAN
    HiddenHollowCallWarpOut
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletHiddenGrotto_Movement_WarpOut_Player:
    Move MOVEMENT_STAY_WALK_DOWN_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd
