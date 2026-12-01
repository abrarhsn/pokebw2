#include "asm/field_script.inc"
#include "text/script/gauntlet_liberty_garden.h"

    ScriptEntry GauntletLibertyGarden_Npc_Pilot
    ScriptEntry GauntletLibertyGarden_Event_ArriveByBoat
    ScriptEntriesEnd

// The boat back to Castelia City. The pilot asks one question; Yes plays the boat's sound, as vanilla's
// LibertyGarden_Npc_PilotReturnToCastelia does (it has no 3D scene this way), and lands on Castelia's pier, which is
// on a rail, at GauntletCasteliaCity8_Event_ArriveByBoat. Vanilla's walk onto the boat is left out
GauntletLibertyGarden_Npc_Pilot:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to sail to\nCastelia City?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletLibertyGarden_Text_SailToCastelia, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletLibertyGarden_Pilot_Stay
    FadeOutBlackQ
    FadeWait
    SEPlay SEQ_SE_VDEMO_02
    RTReserveScript SCRIPT_ID(GauntletCasteliaCity8_Event_ArriveByBoat)
    // Rail component 0, front 2, side 11, facing right
    MapChangeRail ZONE_CASTELIA_CITY_8, 0, 2, 11, 3
    SEWait

GauntletLibertyGarden_Pilot_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from Castelia City, which its pilot reserves: the screen is black from the departure, and the player
// steps off the boat, as in vanilla's LibertyGarden_Event_FadeIn
GauntletLibertyGarden_Event_ArriveByBoat:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    ActorCommandExec 255, GauntletLibertyGarden_Movement_ArriveByBoat_Player
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletLibertyGarden_Movement_ArriveByBoat_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd
