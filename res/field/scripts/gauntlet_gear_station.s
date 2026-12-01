#include "asm/field_script.inc"

    ScriptEntry GauntletGearStation_Init_WalkIn
    ScriptEntry GauntletGearStation_Trigger_WarpToNimbasa
    ScriptEntriesEnd

// Nimbasa City's door arrives at the station's ninth warp, on a rail of its own: the player walks in from it to the
// station's floor, as vanilla's GearStation_Init_PlaceName did. Nimbasa City's map script sets the work, so that this
// runs only when the player comes from there and not from a platform
GauntletGearStation_Init_WalkIn:
    ActorsPauseAll
    CallPlaceNameDisplay
    ActorCommandExec 255, GauntletGearStation_Movement_WalkIn_Player
    ActorCommandWait
    PlayerSetRailPosition 2, 0, 1
    WorkSetConst EVENT_WORK_GEAR_STATION_PLACE_NAME_STATE, 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The station's ninth warp has no destination, so its way out is this trigger at the entrance: the player walks out
// along the rail of the exit and arrives in Nimbasa City, as vanilla's GearStation_Trigger_WarpToNimbasa did
GauntletGearStation_Trigger_WarpToNimbasa:
    ActorsPauseAll
    PlayerSetRailPosition 6, 0, 0
    ActorCommandExec 255, GauntletGearStation_Movement_WalkOut_Player
    ActorCommandWait
    RTReserveScript SCRIPT_ID(GauntletNimbasaCity_Event_ArriveFromGearStation)
    LensFlareRequest
    MapChangeWarp ZONE_NIMBASA_CITY, 422, 459, 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletGearStation_Movement_WalkIn_Player:
    Move MOVEMENT_WALK_LEFT_8F, 10
    MoveEnd

GauntletGearStation_Movement_WalkOut_Player:
    Move MOVEMENT_WALK_RIGHT_8F, 8
    MoveEnd
