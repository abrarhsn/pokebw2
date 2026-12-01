// The battles that Gauntlet gives a party of its own in place of the player's. The Recruitment scene's rigged battle,
// against the stranger's three Krookodile (res/field/scripts/gauntlet_aspertia_city.s), is fought by the player's
// Musharna alone, which the player's party doesn't hold: the battle gets a party of just the Musharna, and its party
// isn't copied back into the player's afterwards, so the player's real party is never touched. Asked by two
// `// Gauntlet:` hooks: in EventTrainerBattleCall_Create (field/event/event_battle.c), after the battle is set up, and
// in the battle's return (battle/battle_event_battle_return.c), where a trainer battle's party is copied back.

#include "types.h"
#include "constants/moves.h"
#include "constants/species.h"
#include "constants/trainers.h"
#include "gauntlet/gauntlet_battle.h"
#include "pml/pml_met_data.h"
#include "pml/pml_pokemon_party.h"
#include "system/battle/battle_setup.h"
#include "system/game/game_data.h"
#include "system/player/player_my_status.h"

// The player's Musharna's level, as the spec gives it
#define MUSHARNA_LEVEL 20

static BOOL GauntletBattle_IsRecruitmentScene(u32 trainerId) {
    return trainerId == TRAINER_GAUNTLET_RECRUITMENT_SCENE_STRANGER;
}

void GauntletBattle_SetPlayerParty(BattleSetup *setup, GameData *gameData, u32 trainerId, HeapID heapId) {
    PlayerInfo *playerInfo;
    PartyPkm *pkm;

    if (!GauntletBattle_IsRecruitmentScene(trainerId)) {
        return;
    }
    // The player's own Pokémon, by their ID and name, so that it obeys them, with the spec's four moves
    playerInfo = GetGameDataPlayerInfo(gameData);
    pkm = PokemonParty_NewTempPkm(SPECIES_MUSHARNA, MUSHARNA_LEVEL, getIDAsUInt(playerInfo), heapId);
    PokemonParty_SetupMetData(pkm, 0, playerInfo, 0, heapId);
    PokemonParty_SetMove(pkm, MOVE_PSYCHIC, 0);
    PokemonParty_SetMove(pkm, MOVE_REST, 1);
    PokemonParty_SetMove(pkm, MOVE_CALM_MIND, 2);
    PokemonParty_SetMove(pkm, MOVE_SHADOW_BALL, 3);
    PokemonParty_Init(setup->party[0]);
    PokemonParty_AddPkm(setup->party[0], pkm);
    GFL_HeapFree(pkm);
}

BOOL GauntletBattle_KeepsPlayerParty(BattleSetup *setup) {
    return setup->trainers[1] != NULL && GauntletBattle_IsRecruitmentScene(setup->trainers[1]->trainerId);
}
