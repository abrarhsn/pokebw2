#include "asm/field_script.inc"

    ScriptEntry GauntletVictoryRoad20_Init_HideBoulders
    ScriptEntriesEnd

// The zone's Strength boulders as vanilla Black 2 has them: boulders 2 and 3 hidden, 0 and 1 shown. Vanilla's map
// script (VictoryRoad20_Init_Setup and _Load) sets this flag on Black 2 and _A on White 2, where the flags also hid
// ace trainers. Vanilla also moves warps 6 to 8, to Victory Road 25, out of the map on Black 2; they share their tiles
// with warps 3 to 5, to Victory Road 19, and the engine takes the first warp on a tile, so they are left in place
GauntletVictoryRoad20_Init_HideBoulders:
    FlagSet EVENT_FLAG_VICTORY_ROAD_HIDE_BOULDER_AND_ACE_TRAINERS_B
    VMHalt
    .balign 4, 0
