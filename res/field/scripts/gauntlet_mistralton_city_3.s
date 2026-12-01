#include "asm/field_script.inc"
#include "text/script/gauntlet_mistralton_city_3.h"

    ScriptEntry GauntletMistraltonCity3_Npc_CargoService
    ScriptEntry GauntletMistraltonCity3_Event_ArriveByPlane
    ScriptEntriesEnd

// The cargo plane to Lentimas Town or the Nature Preserve, from the first minute of a new game. The attendant asks
// where to fly; either destination plays the plane's 3D scene, as vanilla's MistraltonCity3_Npc_CargoService does,
// and lands on the destination's own arrival. Vanilla's story condition for Lentimas and its Permit for the Nature
// Preserve are gone
GauntletMistraltonCity3_Npc_CargoService:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Where would you like to fly?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletMistraltonCity3_Text_WhereToFly, 0, 0
    // The list's value, or 0xfffe for B
    ListMenuAnchorTopRight 31, 5, 0, 1, 0x8010
    ListMenuAdd GauntletMistraltonCity3_Text_LentimasTown, 65535, 0
    ListMenuAdd GauntletMistraltonCity3_Text_NaturePreserve, 65535, 1
    ListMenuAdd GauntletMistraltonCity3_Text_Cancel, 65535, 2
    ListMenuShow
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 0
    VMJumpIf CMP_EQ, GauntletMistraltonCity3_CargoService_Lentimas
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletMistraltonCity3_CargoService_NaturePreserve
    VMJump GauntletMistraltonCity3_CargoService_Stay

GauntletMistraltonCity3_CargoService_Lentimas:
    FadeOutBlackQ
    FadeWait
    FieldClose
    Call3DDemo 24, 0
    FieldOpen
    RTReserveScript SCRIPT_ID(GauntletLentimasTown_Event_ArriveByPlane)
    // y is -5
    MapChangeCore ZONE_LENTIMAS_TOWN, 616, 65531, 305, 1
    VMJump GauntletMistraltonCity3_CargoService_Stay

GauntletMistraltonCity3_CargoService_NaturePreserve:
    FadeOutBlackQ
    FadeWait
    FieldClose
    Call3DDemo 24, 0
    FieldOpen
    RTReserveScript SCRIPT_ID(GauntletNaturePreserve_Event_ArriveByPlane)
    MapChangeCore ZONE_NATURE_PRESERVE, 21, 0, 31, 0

GauntletMistraltonCity3_CargoService_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from Lentimas Town or the Nature Preserve, which their pilots reserve: the screen is black from the
// departure
GauntletMistraltonCity3_Event_ArriveByPlane:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
