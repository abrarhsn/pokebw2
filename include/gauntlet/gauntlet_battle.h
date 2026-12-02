#ifndef POKEBW2_GAUNTLET_GAUNTLET_BATTLE_H
#define POKEBW2_GAUNTLET_GAUNTLET_BATTLE_H

#include "types.h"
#include "gfl/heap/heap.h"
#include "system/battle/battle_setup.h"
#include "system/game/game_data.h"

// The trainer battles that Gauntlet gives a party of its own, in place of the player's or the trainer's
// (gauntlet_battle.c)

// Gives the battle against the trainer its own party for either side, if Gauntlet has one: the Recruitment scene's
// Musharna alone for the player against the stranger, and the Sparring trainer the one Pokémon of the Debug mode set
// in EVENT_WORK_GAUNTLET_SPARRING_SET
void GauntletBattle_SetParties(BattleSetup *setup, GameData *gameData, u32 trainerId, HeapID heapId);
// Whether the battle's party for the player is Gauntlet's, which isn't copied back into the player's party
BOOL GauntletBattle_KeepsPlayerParty(BattleSetup *setup);

// Allocates a Pokémon of one of Debug mode's sets (DEBUG_SET_*) for the trainer of the ID: the set's species at level
// 50 with every IV 31, its four moves with full PP, its item, ability, nature and EVs, and its stats from them
PartyPkm *GauntletBattle_NewDebugSetPkm(u32 set, u32 trainerId, HeapID heapId);

#endif // POKEBW2_GAUNTLET_GAUNTLET_BATTLE_H
