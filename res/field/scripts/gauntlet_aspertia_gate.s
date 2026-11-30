#include "asm/field_script.inc"
#include "text/script/gauntlet_aspertia_gate.h"

    ScriptEntry GauntletAspertiaGate_Npc_ExitGuard
    ScriptEntriesEnd

// The pattern for the block of Stage 1's exit, which comes back with the Memory Shard's check: the door to Route 19 is
// three tiles wide, so three guards stood in front of it, and each ran this script. No event runs it now: the guards
// left the gate's events when every zone was made a blank canvas, so that the player walks on to Route 19
GauntletAspertiaGate_Npc_ExitGuard:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "The way to Route 19 is closed."
    ParentActorMessage MSGFILE_SCRIPT, GauntletAspertiaGate_Text_WayClosed, 0, 0
    LastKeyWait
    ActorMessageClose
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
