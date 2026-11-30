#include "asm/field_script.inc"
#include "text/script/gauntlet_aspertia_gate.h"

    ScriptEntry GauntletAspertiaGate_Npc_ExitGuard
    ScriptEntriesEnd

// A placeholder for the exit of Stage 1, until the Memory Shard's check replaces it: the door to Route 19 is three
// tiles wide, so three guards stand in front of it, and each runs this script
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
