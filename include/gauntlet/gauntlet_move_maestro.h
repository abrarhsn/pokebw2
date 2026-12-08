#ifndef POKEBW2_GAUNTLET_GAUNTLET_MOVE_MAESTRO_H
#define POKEBW2_GAUNTLET_GAUNTLET_MOVE_MAESTRO_H

#include "types.h"

// Gauntlet: what the Move Maestro offers, apart from how his menu draws it (gauntlet_move_maestro_screen.c), so that it
// compiles for the computer that builds the game and is tested there (tools/gauntlet/test_move_maestro_menu.py)

// A move's numbers as his menu's panel shows them, read from the game's move data
typedef struct {
    u8 type;
    u8 category;
    u8 power;
    u8 accuracy;
    u8 pp;
    s8 priority;
    // MOVE_TARGET_*, and the condition it inflicts on the target (CONDITION_*, CONDITION_NONE for none) and how often
    u8 target;
    u8 condition;
    u8 conditionChance;
} GauntletMoveMaestroMoveData;

// The moves on offer, in the order his menu lists them
u32 GauntletMoveMaestro_GetOfferCount(void);
u16 GauntletMoveMaestro_GetOfferedMove(u32 index);
// Reads a move's numbers from the game's move data, as a Base move has them
void GauntletMoveMaestro_ReadBaseMove(u16 move, GauntletMoveMaestroMoveData *data);

#endif // POKEBW2_GAUNTLET_GAUNTLET_MOVE_MAESTRO_H
