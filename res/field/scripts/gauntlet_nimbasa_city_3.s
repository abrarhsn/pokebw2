#include "asm/field_script.inc"

    ScriptEntry GauntletNimbasaCity3_Trigger_WarpPad
    ScriptEntriesEnd

// The lobby's warp pad leads to Big Stadium's three rooms in a fixed order, the user's choice over vanilla's pick by
// the day's sport (EVENT_WORK_NIMBASA_CITY_SETUP_STATE): Nimbasa City 5, 6 and 7, then the first again.
// EVENT_WORK_GAUNTLET_BIG_STADIUM_NEXT_ROOM holds the next one, 0 to 2 in that order (a new game's 0 is the first), and
// docs/scripts.md says why nothing else reads it. Each room's warp leads back onto the pad, as vanilla's did
GauntletNimbasaCity3_Trigger_WarpPad:
    ActorsPauseAll
    WorkCmpConst EVENT_WORK_GAUNTLET_BIG_STADIUM_NEXT_ROOM, 1
    VMJumpIf CMP_EQ, GauntletNimbasaCity3_WarpPad_ToRoom6
    WorkCmpConst EVENT_WORK_GAUNTLET_BIG_STADIUM_NEXT_ROOM, 2
    VMJumpIf CMP_EQ, GauntletNimbasaCity3_WarpPad_ToRoom7
    // 0, and any value out of the order, leads to the first room
    WorkSetConst EVENT_WORK_GAUNTLET_BIG_STADIUM_NEXT_ROOM, 1
    MapChangeWarpPad ZONE_NIMBASA_CITY_5, 9, 29, 0
    VMJump GauntletNimbasaCity3_WarpPad_End

GauntletNimbasaCity3_WarpPad_ToRoom6:
    WorkSetConst EVENT_WORK_GAUNTLET_BIG_STADIUM_NEXT_ROOM, 2
    MapChangeWarpPad ZONE_NIMBASA_CITY_6, 9, 61, 0
    VMJump GauntletNimbasaCity3_WarpPad_End

GauntletNimbasaCity3_WarpPad_ToRoom7:
    WorkSetConst EVENT_WORK_GAUNTLET_BIG_STADIUM_NEXT_ROOM, 0
    MapChangeWarpPad ZONE_NIMBASA_CITY_7, 10, 29, 0

GauntletNimbasaCity3_WarpPad_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
