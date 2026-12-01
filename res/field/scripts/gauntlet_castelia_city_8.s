#include "asm/field_script.inc"
#include "text/script/gauntlet_castelia_city_8.h"

    ScriptEntry GauntletCasteliaCity8_Npc_Pilot
    ScriptEntry GauntletCasteliaCity8_Event_ArriveByBoat
    ScriptEntriesEnd

// The boat to Liberty Garden. The pilot asks one question; Yes plays the boat's 3D scene, as vanilla's
// CasteliaCity8_Npc_PilotLibertyGarden does, and lands on GauntletLibertyGarden_Event_ArriveByBoat. Vanilla's walk
// onto the boat is left out: the screen fades out where the player stands
GauntletCasteliaCity8_Npc_Pilot:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to sail to\nLiberty Garden?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletCasteliaCity8_Text_SailToLibertyGarden, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletCasteliaCity8_Pilot_Stay
    FadeOutBlackQ
    FadeWait
    FieldClose
    Call3DDemo 10, 0
    FieldOpen
    RTReserveScript SCRIPT_ID(GauntletLibertyGarden_Event_ArriveByBoat)
    MapChangeCore ZONE_LIBERTY_GARDEN, 295, 1, 748, 3

GauntletCasteliaCity8_Pilot_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from Liberty Garden, which its pilot reserves: the screen is black from the departure, and the player
// steps off the boat onto the pier, as in vanilla's CasteliaCity8_Event_ShowPlaceName
GauntletCasteliaCity8_Event_ArriveByBoat:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    ActorCommandExec 255, GauntletCasteliaCity8_Movement_ArriveByBoat_Player
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletCasteliaCity8_Movement_ArriveByBoat_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd
