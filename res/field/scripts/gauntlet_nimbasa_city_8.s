#include "asm/field_script.inc"

    ScriptEntry GauntletNimbasaCity8_Trigger_WarpPad
    ScriptEntriesEnd

// The lobby's warp pad leads to Small Court's two rooms in turn, the user's choice over vanilla's pick by the day's
// sport (EVENT_WORK_NIMBASA_CITY_SETUP_STATE): Nimbasa City 10, then 11, then 10 again.
// EVENT_WORK_GAUNTLET_SMALL_COURT_NEXT_ROOM holds the next one, 0 or 1 in that order (a new game's 0 is the first), and
// docs/scripts.md says why nothing else reads it. Each room's warp leads back onto the pad, as vanilla's did
GauntletNimbasaCity8_Trigger_WarpPad:
    ActorsPauseAll
    WorkCmpConst EVENT_WORK_GAUNTLET_SMALL_COURT_NEXT_ROOM, 1
    VMJumpIf CMP_EQ, GauntletNimbasaCity8_WarpPad_ToRoom11
    // 0, and any value out of the order, leads to the first room
    WorkSetConst EVENT_WORK_GAUNTLET_SMALL_COURT_NEXT_ROOM, 1
    MapChangeWarpPad ZONE_NIMBASA_CITY_10, 6, 25, 0
    VMJump GauntletNimbasaCity8_WarpPad_End

GauntletNimbasaCity8_WarpPad_ToRoom11:
    WorkSetConst EVENT_WORK_GAUNTLET_SMALL_COURT_NEXT_ROOM, 0
    MapChangeWarpPad ZONE_NIMBASA_CITY_11, 6, 25, 0

GauntletNimbasaCity8_WarpPad_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
