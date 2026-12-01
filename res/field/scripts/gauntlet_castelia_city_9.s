#include "asm/field_script.inc"
#include "text/script/gauntlet_castelia_city_9.h"

    ScriptEntry GauntletCasteliaCity9_Npc_ShipAttendant
    ScriptEntry GauntletCasteliaCity9_Event_ArriveByBoat
    ScriptEntriesEnd

// The boat to Unity Tower, from the first minute of a new game. The attendant asks one question; Yes plays the boat's
// 3D scene, as vanilla's CasteliaCity9_Npc_AttendantUnityTower does, and lands on
// GauntletUnityTower_Event_ArriveByBoat. Vanilla's test of the Wi-Fi history's countries and the player's own country,
// which a new save fails, is gone, and so is its walk onto the boat
GauntletCasteliaCity9_Npc_ShipAttendant:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to sail to\nUnity Tower?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletCasteliaCity9_Text_SailToUnityTower, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletCasteliaCity9_ShipAttendant_Stay
    FadeOutBlackQ
    FadeWait
    FieldClose
    Call3DDemo 4, 0
    FieldOpen
    RTReserveScript SCRIPT_ID(GauntletUnityTower_Event_ArriveByBoat)
    MapChangeCore ZONE_UNITY_TOWER, 407, 0, 762, 2

GauntletCasteliaCity9_ShipAttendant_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from Unity Tower, which its attendant reserves: the screen is black from the departure, and the player
// steps off the boat onto the pier, as in vanilla's CasteliaCity9_Event_ShowPlaceName
GauntletCasteliaCity9_Event_ArriveByBoat:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    ActorCommandExec 255, GauntletCasteliaCity9_Movement_ArriveByBoat_Player
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletCasteliaCity9_Movement_ArriveByBoat_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd
