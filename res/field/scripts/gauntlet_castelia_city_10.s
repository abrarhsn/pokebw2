#include "asm/field_script.inc"
#include "text/script/gauntlet_castelia_city_10.h"

    ScriptEntry GauntletCasteliaCity10_Npc_FerryAttendant
    ScriptEntry GauntletCasteliaCity10_Event_ArriveByFerry
    ScriptEntriesEnd

// The ferry to Virbank City. The attendant asks one question; Yes sails to Virbank's pier, whose script
// GauntletVirbankCity5_Event_ArriveByFerry fades the screen back in. Vanilla's CasteliaCity10_Npc_FerryAttendant
// plays no 3D scene this way, so neither does this
GauntletCasteliaCity10_Npc_FerryAttendant:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to sail to\nVirbank City?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletCasteliaCity10_Text_SailToVirbank, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletCasteliaCity10_FerryAttendant_Stay
    FadeOutBlackQ
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletVirbankCity5_Event_ArriveByFerry)
    MapChangeCore ZONE_VIRBANK_CITY_5, 6, 0, 5, 1

GauntletCasteliaCity10_FerryAttendant_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from Virbank City, which its ferry attendant reserves: the screen is black from the departure
GauntletCasteliaCity10_Event_ArriveByFerry:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
