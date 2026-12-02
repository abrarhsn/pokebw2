// The trainer battles that Gauntlet gives a party of its own, in place of the player's or the trainer's. The
// Recruitment scene's rigged battle, against the stranger's three Krookodile
// (res/field/scripts/gauntlet_aspertia_city.s), is fought by the player's Musharna alone, which the player's party
// doesn't hold: the battle gets a party of just the Musharna, and its party isn't copied back into the player's
// afterwards, so the player's real party is never touched. A Sparring Pokémon's battle, on the Debug island
// (res/field/scripts/gauntlet_debug_island.s), is fought against one Pokémon of Debug mode's sets, the one whose index
// the script left in EVENT_WORK_GAUNTLET_SPARRING_SET, in place of the Sparring trainer's stand-in party. Asked by two
// `// Gauntlet:` hooks: in EventTrainerBattleCall_Create (field/event/event_battle.c), after the battle is set up, and
// in the battle's return (battle/battle_event_battle_return.c), where a trainer battle's party is copied back.
//
// The file also holds Debug mode's six sets, each a Pokémon with four moves, a held item, an ability, a nature and EVs,
// and makes a Pokémon of one: the debug party is made of them (gauntlet/gauntlet_debug_mode.c), and so are the
// Sparring Pokémon. The file is in ARM9 main, which every module can reach, so the new game's first field frame and a
// battle's setup both can.

#include "types.h"
#include "constants/abilities.h"
#include "constants/gauntlet_debug_mode.h"
#include "constants/items.h"
#include "constants/moves.h"
#include "constants/natures.h"
#include "constants/pokemon.h"
#include "constants/species.h"
#include "constants/trainers.h"
#include "constants/vars.h"
#include "gauntlet/gauntlet_battle.h"
#include "pml/pml_met_data.h"
#include "pml/pml_pokemon_party.h"
#include "system/battle/battle_setup.h"
#include "system/game/game_data.h"
#include "system/game/game_event_work.h"
#include "system/player/player_my_status.h"

// The player's Musharna's level, as the spec gives it
#define MUSHARNA_LEVEL 20

// The level of a Pokémon of Debug mode's sets, and its IVs, six 5-bit IVs packed (PokemonParty_CreatePkm), every one
// 31, Gauntlet's rule for IVs
#define DEBUG_SET_LEVEL 50
#define DEBUG_SET_IVS 0x3fffffff
#define DEBUG_SET_MOVE_COUNT 4

// A Pokémon's EVs, as many as each stat's
typedef struct {
    u8 hp;
    u8 attack;
    u8 defense;
    u8 specialAttack;
    u8 specialDefense;
    u8 speed;
} DebugSetEVs;

// One of Debug mode's sets. The ability is set on the Pokémon directly, whichever of its species' it is, with
// hiddenAbility saying that it is the species' hidden one
typedef struct {
    u16 species;
    u16 moves[DEBUG_SET_MOVE_COUNT];
    u16 item;
    u16 ability;
    u8 hiddenAbility;
    u8 nature;
    DebugSetEVs evs;
} DebugSet;

// Generation 5 UU sets read from Smogon's Black and White pages on 2026-12-02, the first of a slot's alternatives
// taken, as Debug mode's spec gives them (.scratch/debug-mode/spec.md). Smogon's level 100 EV spreads, used at level 50
static const DebugSet sDebugSets[DEBUG_SET_COUNT] = {
    [DEBUG_SET_ARCANINE] = {
        .species = SPECIES_ARCANINE,
        .moves = { MOVE_FLARE_BLITZ, MOVE_EXTREME_SPEED, MOVE_WILD_CHARGE, MOVE_CLOSE_COMBAT },
        .item = ITEM_LIFE_ORB,
        .ability = ABILITY_INTIMIDATE,
        .hiddenAbility = FALSE,
        .nature = NATURE_ADAMANT,
        .evs = { .hp = 72, .attack = 252, .specialDefense = 8, .speed = 176 },
    },
    [DEBUG_SET_NIDOKING] = {
        .species = SPECIES_NIDOKING,
        .moves = { MOVE_EARTH_POWER, MOVE_FIRE_BLAST, MOVE_ICE_BEAM, MOVE_SUBSTITUTE },
        .item = ITEM_LIFE_ORB,
        .ability = ABILITY_SHEER_FORCE,
        .hiddenAbility = TRUE,
        .nature = NATURE_TIMID,
        .evs = { .specialAttack = 252, .specialDefense = 4, .speed = 252 },
    },
    [DEBUG_SET_MILOTIC] = {
        .species = SPECIES_MILOTIC,
        .moves = { MOVE_SCALD, MOVE_RECOVER, MOVE_ICE_BEAM, MOVE_HAZE },
        .item = ITEM_LEFTOVERS,
        .ability = ABILITY_MARVEL_SCALE,
        .hiddenAbility = FALSE,
        .nature = NATURE_BOLD,
        .evs = { .hp = 248, .defense = 252, .speed = 8 },
    },
    [DEBUG_SET_FLYGON] = {
        .species = SPECIES_FLYGON,
        .moves = { MOVE_OUTRAGE, MOVE_EARTHQUAKE, MOVE_U_TURN, MOVE_FIRE_PUNCH },
        .item = ITEM_CHOICE_SCARF,
        .ability = ABILITY_LEVITATE,
        .hiddenAbility = FALSE,
        .nature = NATURE_JOLLY,
        .evs = { .attack = 252, .specialDefense = 4, .speed = 252 },
    },
    [DEBUG_SET_SNORLAX] = {
        .species = SPECIES_SNORLAX,
        .moves = { MOVE_CURSE, MOVE_BODY_SLAM, MOVE_EARTHQUAKE, MOVE_REST },
        .item = ITEM_LEFTOVERS,
        .ability = ABILITY_THICK_FAT,
        .hiddenAbility = FALSE,
        .nature = NATURE_CAREFUL,
        .evs = { .hp = 144, .defense = 188, .specialDefense = 176 },
    },
    // Prankster is Sableye's hidden ability in this generation, as Sheer Force is Nidoking's
    [DEBUG_SET_SABLEYE] = {
        .species = SPECIES_SABLEYE,
        .moves = { MOVE_RECOVER, MOVE_WILL_O_WISP, MOVE_TAUNT, MOVE_FOUL_PLAY },
        .item = ITEM_LEFTOVERS,
        .ability = ABILITY_PRANKSTER,
        .hiddenAbility = TRUE,
        .nature = NATURE_CALM,
        .evs = { .hp = 252, .defense = 120, .specialDefense = 136 },
    },
};

static BOOL GauntletBattle_IsRecruitmentScene(u32 trainerId) {
    return trainerId == TRAINER_GAUNTLET_RECRUITMENT_SCENE_STRANGER;
}

// Makes the party just the Pokémon, and frees the Pokémon, which the party holds a copy of
static void GauntletBattle_ReplaceParty(PokemonParty *party, PartyPkm *pkm) {
    PokemonParty_Init(party);
    PokemonParty_AddPkm(party, pkm);
    GFL_HeapFree(pkm);
}

// The Recruitment scene's party for the player: the player's own Musharna, by their ID and name, so that it obeys
// them, with the spec's four moves
static void GauntletBattle_SetMusharnaParty(BattleSetup *setup, GameData *gameData, HeapID heapId) {
    PlayerInfo *playerInfo = GetGameDataPlayerInfo(gameData);
    PartyPkm *pkm = PokemonParty_NewTempPkm(SPECIES_MUSHARNA, MUSHARNA_LEVEL, getIDAsUInt(playerInfo), heapId);

    PokemonParty_SetupMetData(pkm, 0, playerInfo, 0, heapId);
    PokemonParty_SetMove(pkm, MOVE_PSYCHIC, 0);
    PokemonParty_SetMove(pkm, MOVE_REST, 1);
    PokemonParty_SetMove(pkm, MOVE_CALM_MIND, 2);
    PokemonParty_SetMove(pkm, MOVE_SHADOW_BALL, 3);
    GauntletBattle_ReplaceParty(setup->party[0], pkm);
}

// The Sparring trainer's party: the one Pokémon of the set that the Sparring Pokémon's script chose. The set comes
// from the save, so one out of range, from a stale or edited save, falls back to the first rather than reading past
// the table
static void GauntletBattle_SetSparringParty(BattleSetup *setup, GameData *gameData, HeapID heapId) {
    u16 set = *EventWork_GetWorkPtr(GameData_GetEventWork(gameData), EVENT_WORK_GAUNTLET_SPARRING_SET);

    if (set >= DEBUG_SET_COUNT) {
        set = 0;
    }
    GauntletBattle_ReplaceParty(setup->party[1], GauntletBattle_NewDebugSetPkm(set, 0, heapId));
}

void GauntletBattle_SetParties(BattleSetup *setup, GameData *gameData, u32 trainerId, HeapID heapId) {
    if (GauntletBattle_IsRecruitmentScene(trainerId)) {
        GauntletBattle_SetMusharnaParty(setup, gameData, heapId);
    } else if (trainerId == TRAINER_GAUNTLET_SPARRING) {
        GauntletBattle_SetSparringParty(setup, gameData, heapId);
    }
}

BOOL GauntletBattle_KeepsPlayerParty(BattleSetup *setup) {
    return setup->trainers[1] != NULL && GauntletBattle_IsRecruitmentScene(setup->trainers[1]->trainerId);
}

PartyPkm *GauntletBattle_NewDebugSetPkm(u32 set, u32 trainerId, HeapID heapId) {
    const DebugSet *debugSet = &sDebugSets[set];
    PartyPkm *pkm =
        PokemonParty_NewPkm(debugSet->species, DEBUG_SET_LEVEL, trainerId, DEBUG_SET_IVS, PKM_PID_RANDOM, heapId);
    int i;

    // Each move with its full PP, in place of the level-up moves the Pokémon was made with
    for (i = 0; i < DEBUG_SET_MOVE_COUNT; i++) {
        PokemonParty_SetMove(pkm, debugSet->moves[i], i);
    }
    PokemonParty_SetParam(pkm, PKM_PARAM_ITEM, debugSet->item);
    PokemonParty_SetParam(pkm, PKM_PARAM_ABILITY, debugSet->ability);
    PokemonParty_SetParam(pkm, PKM_PARAM_HIDDEN_ABILITY, debugSet->hiddenAbility);
    PokemonParty_SetParam(pkm, PKM_PARAM_NATURE, debugSet->nature);
    PokemonParty_SetParam(pkm, PKM_PARAM_EV_HP, debugSet->evs.hp);
    PokemonParty_SetParam(pkm, PKM_PARAM_EV_ATTACK, debugSet->evs.attack);
    PokemonParty_SetParam(pkm, PKM_PARAM_EV_DEFENSE, debugSet->evs.defense);
    PokemonParty_SetParam(pkm, PKM_PARAM_EV_SP_ATTACK, debugSet->evs.specialAttack);
    PokemonParty_SetParam(pkm, PKM_PARAM_EV_SP_DEFENSE, debugSet->evs.specialDefense);
    PokemonParty_SetParam(pkm, PKM_PARAM_EV_SPEED, debugSet->evs.speed);
    // The stats from the nature and the EVs, the HP staying full
    PokemonParty_RecalcStats(pkm);
    return pkm;
}
