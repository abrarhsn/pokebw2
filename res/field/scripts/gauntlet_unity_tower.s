#include "asm/field_script.inc"
#include "text/script/gauntlet_unity_tower.h"

    ScriptEntry GauntletUnityTower_Npc_ShipAttendant
    ScriptEntry GauntletUnityTower_Event_ArriveByBoat
    ScriptEntriesEnd

// The boat back to Castelia City. The attendant asks one question; Yes plays the boat's sound, as vanilla's
// UnityTower_Npc_ShipAttendant does (it has no 3D scene this way), and lands on
// GauntletCasteliaCity9_Event_ArriveByBoat. Vanilla's walk onto the boat is left out
GauntletUnityTower_Npc_ShipAttendant:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to sail to\nCastelia City?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletUnityTower_Text_SailToCastelia, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletUnityTower_ShipAttendant_Stay
    FadeOutBlackQ
    FadeWait
    SEPlay SEQ_SE_VDEMO_02
    RTReserveScript SCRIPT_ID(GauntletCasteliaCity9_Event_ArriveByBoat)
    MapChangeCore ZONE_CASTELIA_CITY_9, 12, 0, 11, 3
    SEWait

GauntletUnityTower_ShipAttendant_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from Castelia City, which its attendant reserves: the screen is black from the departure, and the
// player walks off the boat, as in vanilla's UnityTower_Event_FadeIn
GauntletUnityTower_Event_ArriveByBoat:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    CallPlaceNameDisplay
    ActorCommandExec 255, GauntletUnityTower_Movement_ArriveByBoat_Player
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletUnityTower_Movement_ArriveByBoat_Player:
    Move MOVEMENT_WALK_LEFT_8F, 3
    MoveEnd
