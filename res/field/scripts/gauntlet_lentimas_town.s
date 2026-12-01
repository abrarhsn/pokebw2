#include "asm/field_script.inc"
#include "text/script/gauntlet_lentimas_town.h"

    ScriptEntry GauntletLentimasTown_Npc_CargoPilot
    ScriptEntry GauntletLentimasTown_Event_ArriveByPlane
    ScriptEntriesEnd

// The cargo plane back to Mistralton City. The pilot asks one question; Yes plays the plane's 3D scene, as vanilla's
// LentimasTown_Npc_CargoPilot does, and lands on GauntletMistraltonCity3_Event_ArriveByPlane
GauntletLentimasTown_Npc_CargoPilot:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to fly to\nMistralton City?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletLentimasTown_Text_FlyToMistralton, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletLentimasTown_CargoPilot_Stay
    FadeOutBlackQ
    FadeWait
    FieldClose
    Call3DDemo 25, 0
    FieldOpen
    RTReserveScript SCRIPT_ID(GauntletMistraltonCity3_Event_ArriveByPlane)
    MapChangeCore ZONE_MISTRALTON_CITY_3, 14, 0, 19, 1

GauntletLentimasTown_CargoPilot_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from Mistralton City, which its cargo service reserves: the screen is black from the departure
GauntletLentimasTown_Event_ArriveByPlane:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
