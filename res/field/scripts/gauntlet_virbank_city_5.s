#include "asm/field_script.inc"
#include "text/script/gauntlet_virbank_city_5.h"

    ScriptEntry GauntletVirbankCity5_Npc_FerryAttendant
    ScriptEntry GauntletVirbankCity5_Event_ArriveByFerry
    ScriptEntriesEnd

// The ferry to Castelia City, from the first minute of a new game. The attendant asks one question; Yes plays the
// ship's 3D scene, as vanilla's VirbankCity5_Npc_FerryAttendant does, and sails to Castelia's pier, whose script
// GauntletCasteliaCity10_Event_ArriveByFerry fades the screen back in. Vanilla's map replacement, which draws the ship
// at Castelia's pier, is not set: the pier's collision is the same without it
GauntletVirbankCity5_Npc_FerryAttendant:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to sail to\nCastelia City?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletVirbankCity5_Text_SailToCastelia, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletVirbankCity5_FerryAttendant_Stay
    FadeOutBlackQ
    BGMFadeOut 30
    FadeWait
    FieldClose
    Call3DDemo 26, 0
    FieldOpen
    RTReserveScript SCRIPT_ID(GauntletCasteliaCity10_Event_ArriveByFerry)
    MapChangeCore ZONE_CASTELIA_CITY_10, 12, 0, 10, 2

GauntletVirbankCity5_FerryAttendant_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from Castelia City, which its ferry attendant reserves: the screen is black from the departure
GauntletVirbankCity5_Event_ArriveByFerry:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
