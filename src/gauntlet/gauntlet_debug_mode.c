// Debug mode, the designer's way of starting a game on the Debug island. The intro asks "Enter debug mode?" before
// the gender selector (demo/intro/intro_script.c), and on Yes the new game's proc names the player Debug, a girl, and
// marks the save it fills as a Debug mode game (GauntletDebugMode_Start, demo/title/title_game_start.c) by the saved
// flag EVENT_FLAG_GAUNTLET_DEBUG_MODE, which nothing clears. The field's event work is that same block of the save,
// so the first field reads the flag back: the new game starts on the Debug island, not in the bedroom
// (EventFieldFirst_Create, field/event/event_map_change.c), and runs a setup of its own, which leaves both scenes
// played (FieldScript_CallPlayerInitSetup, field/script/script_system.c), and gets the debug party, six Pokémon of
// Debug mode's sets (GauntletBattle_NewDebugSetPkm, gauntlet/gauntlet_battle.c), built in C since script commands can't
// set a nature or EVs. Later debug features test the flag too.
// The file is in the field's overlay 12, which the game loads at boot and keeps loaded, so the title's new game calls
// it too.

#include "types.h"
#include "constants/flags.h"
#include "constants/gauntlet_debug_mode.h"
#include "constants/moves.h"
#include "constants/zones.h"
#include "field/field_grid.h"
#include "gauntlet/gauntlet_battle.h"
#include "gauntlet/gauntlet_debug_mode.h"
#include "gfl/heap/heap.h"
#include "nitro/fx.h"
#include "pml/pml_met_data.h"
#include "pml/pml_pokemon_party.h"
#include "system/game/game_data.h"
#include "system/game/game_event_work.h"
#include "system/player/player_my_status.h"
#include "system/save_data/save_data_save_control.h"
#include "system/zone/zone_data.h"

// The new game's setup scripts, entries of res/field/scripts/global_new_game.s, whose script IDs start at 9600
// (field/script/script_system.c): NewGame_Global_Start, its first, and NewGame_Global_DebugModeStart, its fourth
#define NEW_GAME_SETUP_SCRIPT 9600
#define DEBUG_MODE_SETUP_SCRIPT 9603

// The slot of Fire Punch in Flygon's set, which the debug party's Flygon knows Fly in place of, so that the designer
// can fly from the island, until Fly becomes a key item. The Sparring Flygon keeps Fire Punch
#define DEBUG_PARTY_FLY_SLOT 3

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

void GauntletDebugMode_GiveNewGameParty(GameData *gameData) {
    PlayerInfo *playerInfo;
    PokemonParty *party;
    PartyPkm *pkm;
    u32 set;

    if (!GauntletDebugMode_IsOn()) {
        return;
    }
    // The player's own Pokémon, by their ID and name, so that they obey them
    playerInfo = GetGameDataPlayerInfo(gameData);
    party = GameData_GetParty(gameData);
    for (set = 0; set < DEBUG_SET_COUNT; set++) {
        pkm = GauntletBattle_NewDebugSetPkm(set, getIDAsUInt(playerInfo), HEAPID_GAME_EVENT);
        PokemonParty_SetupMetData(pkm, 0, playerInfo, 0, HEAPID_GAME_EVENT);
        if (set == DEBUG_SET_FLYGON) {
            PokemonParty_SetMove(pkm, MOVE_FLY, DEBUG_PARTY_FLY_SLOT);
        }
        PokemonParty_AddPkm(party, pkm);
        GFL_HeapFree(pkm);
    }
}
