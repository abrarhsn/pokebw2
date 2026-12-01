#include "asm/field_script.inc"

    ScriptEntry GauntletNimbasaCity_Init_GearStationWalkIn
    ScriptEntry GauntletNimbasaCity_Event_ArriveFromGearStation
    ScriptEntriesEnd

// Gear Station walks the player in from its entrance when they come from here, as vanilla's NimbasaCity_Init_Setup
// asked it to
GauntletNimbasaCity_Init_GearStationWalkIn:
    WorkSetConst EVENT_WORK_GEAR_STATION_PLACE_NAME_STATE, 1
    VMHalt

// The player steps out of Gear Station's door, as vanilla's NimbasaCity_Event_PlaceName had them do
GauntletNimbasaCity_Event_ArriveFromGearStation:
    ActorsPauseAll
    CallPlaceNameDisplay
    ActorCommandExec 255, GauntletNimbasaCity_Movement_ArriveFromGearStation_Player
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletNimbasaCity_Movement_ArriveFromGearStation_Player:
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd
