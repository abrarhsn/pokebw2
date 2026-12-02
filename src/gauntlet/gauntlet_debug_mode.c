// Debug mode, the designer's way of starting a game on the Debug island. The intro asks "Enter debug mode?" before
// the gender selector (demo/intro/intro_script.c), and on Yes the new game's proc names the player Debug, a girl, and
// marks the save it fills as a Debug mode game (GauntletDebugMode_Start, demo/title/title_game_start.c) by the saved
// flag EVENT_FLAG_GAUNTLET_DEBUG_MODE, which nothing clears. The field's event work is that same block of the save,
// so the first field reads the flag back: the new game starts on the Debug island, not in the bedroom
// (EventFieldFirst_Create, field/event/event_map_change.c), and runs a setup of its own, which leaves both scenes
// played (FieldScript_CallPlayerInitSetup, field/script/script_system.c). Later debug features test the flag too.
// The file is in the field's overlay 12, which the game loads at boot and keeps loaded, so the title's new game calls
// it too.

#include "types.h"
#include "constants/flags.h"
#include "constants/gauntlet_debug_mode.h"
#include "constants/zones.h"
#include "field/field_grid.h"
#include "gauntlet/gauntlet_debug_mode.h"
#include "nitro/fx.h"
#include "system/game/game_event_work.h"
#include "system/save_data/save_data_save_control.h"
#include "system/zone/zone_data.h"

// The new game's setup scripts, entries of res/field/scripts/global_new_game.s, whose script IDs start at 9600
// (field/script/script_system.c): NewGame_Global_Start, its first, and NewGame_Global_DebugModeStart, its fourth
#define NEW_GAME_SETUP_SCRIPT 9600
#define DEBUG_MODE_SETUP_SCRIPT 9603

void GauntletDebugMode_Start(SaveControl *save) {
    EventWork_FlagSet(getConstDataBlock(save), EVENT_FLAG_GAUNTLET_DEBUG_MODE);
}

BOOL GauntletDebugMode_IsOn(void) {
    return EventWork_FlagGet(getConstDataBlock(SaveControl_GetInstance()), EVENT_FLAG_GAUNTLET_DEBUG_MODE);
}

u16 GauntletDebugMode_NewGameSetupScript(void) {
    if (GauntletDebugMode_IsOn()) {
        return DEBUG_MODE_SETUP_SCRIPT;
    }
    return NEW_GAME_SETUP_SCRIPT;
}

void GauntletDebugMode_LoadNewGameSpawn(ZoneSpawnInfo *spawn) {
    if (GauntletDebugMode_IsOn()) {
        CreateZoneChangeData(spawn, ZONE_DEBUG_ISLAND, ConvDirectionToWarpDirection(DEBUG_ISLAND_START_DIRECTION),
                             FIELD_GRID_TO_FX32(DEBUG_ISLAND_START_X), 0, FIELD_GRID_TO_FX32(DEBUG_ISLAND_START_Z));
    } else {
        LoadAspertiaCitySpawnInfo(spawn);
    }
}
