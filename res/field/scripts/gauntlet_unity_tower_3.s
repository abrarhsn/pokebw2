#include "asm/field_script.inc"
#include "text/script/gauntlet_unity_tower_3.h"

    ScriptEntry GauntletUnityTower3_Npc_ElevatorAttendant
    ScriptEntry GauntletUnityTower3_Event_ArriveByElevator
    ScriptEntriesEnd

// The elevator back down to the ground floor. The attendant asks one question; Yes takes the player down to
// GauntletUnityTower2_Event_ArriveByElevator with vanilla's elevator sounds. Vanilla's UnityTower3_Npc_Attendant
// offers the entrance or another floor, and walks the player into the elevator
GauntletUnityTower3_Npc_ElevatorAttendant:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to take the elevator\ndown to the entrance?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletUnityTower3_Text_TakeElevatorDown, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletUnityTower3_ElevatorAttendant_Stay
    SEPlay SEQ_SE_FLD_23
    FadeOutBlackQ
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletUnityTower2_Event_ArriveByElevator)
    MapChangeCore ZONE_UNITY_TOWER_2, 14, 0, 5, 1
    // The script goes on on the ground floor: the ride, then the elevator's bell
    FadeInBlackQ
    FadeWait
    VMSleep 60
    SEStop
    SEPlay SEQ_SE_FLD_87
    SEWait

GauntletUnityTower3_ElevatorAttendant_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from the ground floor, which its attendant reserves once the ride is over: the elevator's door opens,
// the player walks out, and it closes, as in vanilla's UnityTower3_Event_ElevatorArrive
GauntletUnityTower3_Event_ArriveByElevator:
    ActorsPauseAll
    BMCreateHandleByGPosition 0x8020, 1, 10, 6
    BMHndAudioVisualAnimPlay 0x8020, 0
    BMHndAnimWait 0x8020
    ActorCommandExec 255, GauntletUnityTower3_Movement_ArriveByElevator_Player
    ActorCommandWait
    BMHndAudioVisualAnimPlay 0x8020, 1
    BMHndAnimWait 0x8020
    BMReleaseHandle 0x8020
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletUnityTower3_Movement_ArriveByElevator_Player:
    Move MOVEMENT_WALK_DOWN_8F, 2
    MoveEnd
