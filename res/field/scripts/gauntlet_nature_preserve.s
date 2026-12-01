#include "asm/field_script.inc"
#include "text/script/gauntlet_nature_preserve.h"

    ScriptEntry GauntletNaturePreserve_Npc_Pilot
    ScriptEntry GauntletNaturePreserve_Event_ArriveByPlane
    ScriptEntriesEnd

// The plane back to Mistralton City. The pilot asks one question; Yes lands on
// GauntletMistraltonCity3_Event_ArriveByPlane. Vanilla's NaturePreserve_Npc_PilotReturn plays no 3D scene this way, so
// neither does this
GauntletNaturePreserve_Npc_Pilot:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to fly to\nMistralton City?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletNaturePreserve_Text_FlyToMistralton, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletNaturePreserve_Pilot_Stay
    FadeOutBlackQ
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletMistraltonCity3_Event_ArriveByPlane)
    MapChangeCore ZONE_MISTRALTON_CITY_3, 14, 0, 19, 1

GauntletNaturePreserve_Pilot_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from Mistralton City, which its cargo service reserves: the screen is black from the departure
GauntletNaturePreserve_Event_ArriveByPlane:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
