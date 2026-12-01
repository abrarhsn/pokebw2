#include "asm/field_script.inc"
#include "text/script/gauntlet_unity_tower_2.h"

    ScriptEntry GauntletUnityTower2_Npc_ElevatorAttendant
    ScriptEntry GauntletUnityTower2_Event_ArriveByElevator
    ScriptEntriesEnd

// The elevator up to the floor room. The attendant asks one question; Yes opens vanilla's floor select, where Gauntlet
// makes every floor selectable (script_command_unity_tower.c), and a floor chosen takes the player up to
// GauntletUnityTower3_Event_ArriveByElevator with vanilla's elevator sounds. Leaving the floor select ends the script
// where the player stands. Vanilla's UnityTower2_Npc_ElevatorAttendant also walks the attendant aside and the player
// into the elevator, and sets EVENT_WORK_UNITY_TOWER_ELEVATOR_STATE for the floor's map script, which Gauntlet doesn't
// run
GauntletUnityTower2_Npc_ElevatorAttendant:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Would you like to take the elevator\nup the tower?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletUnityTower2_Text_TakeElevatorUp, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletUnityTower2_ElevatorAttendant_Stay
    FadeOutBlackQ
    FadeWait
    FieldClose
    // From the ground floor: the floor chosen, its country, and 1 when one was chosen
    UnityTowerCallFloorSelect 1, 0x8011, 0x8012, 0x8010
    FieldOpen
    FadeInBlackQ
    FadeWait
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_NE, GauntletUnityTower2_ElevatorAttendant_Stay
    // The floor room shows the chosen floor's country
    UnityTowerSetFloor 0x8012, 0x8011
    SEPlay SEQ_SE_FLD_23
    FadeOutBlackQ
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletUnityTower3_Event_ArriveByElevator)
    MapChangeCore ZONE_UNITY_TOWER_3, 10, 0, 5, 1
    // The script goes on in the floor room: the ride, then the elevator's bell
    FadeInBlackQ
    FadeWait
    VMSleep 60
    SEStop
    SEPlay SEQ_SE_FLD_87
    SEWait

GauntletUnityTower2_ElevatorAttendant_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from the floor room, which its attendant reserves once the ride is over: the elevator's door opens, the
// player walks out, and it closes, as in vanilla's UnityTower2_Event_ElevatorArrive
GauntletUnityTower2_Event_ArriveByElevator:
    ActorsPauseAll
    BMCreateHandleByGPosition 0x8020, 1, 14, 6
    BMHndAudioVisualAnimPlay 0x8020, 0
    BMHndAnimWait 0x8020
    ActorCommandExec 255, GauntletUnityTower2_Movement_ArriveByElevator_Player
    ActorCommandWait
    BMHndAudioVisualAnimPlay 0x8020, 1
    BMHndAnimWait 0x8020
    BMReleaseHandle 0x8020
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletUnityTower2_Movement_ArriveByElevator_Player:
    Move MOVEMENT_WALK_DOWN_8F, 2
    MoveEnd
