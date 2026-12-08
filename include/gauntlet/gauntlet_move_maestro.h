#ifndef POKEBW2_GAUNTLET_GAUNTLET_MOVE_MAESTRO_H
#define POKEBW2_GAUNTLET_GAUNTLET_MOVE_MAESTRO_H

#include "types.h"

// Gauntlet: what the Move Maestro offers, apart from how his menu draws it (gauntlet_move_maestro_screen.c), so that it
// compiles for the computer that builds the game and is tested there (tools/gauntlet/test_move_maestro_menu.py)

// A move's numbers as his menu's panel shows them: a Base move's read from the game's move data, or a Move variant's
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
    // What the move does to its user, in percent of the user's HP: healed where positive, lost where negative, and
    // nothing at 0, which is every Base move's
    s8 userHp;
} GauntletMoveMaestroMoveData;

// The kinds of Move variant, which name its row of the menu's list
enum {
    GAUNTLET_MOVE_MAESTRO_KIND_POWER,
    GAUNTLET_MOVE_MAESTRO_KIND_EFFECT,
    GAUNTLET_MOVE_MAESTRO_KIND_PRIORITY,
    GAUNTLET_MOVE_MAESTRO_KIND_USER_EFFECT,
};

// The numbers of the Base move that a Move variant changes, by bit; the others stay the Base move's
#define GAUNTLET_MOVE_MAESTRO_CHANGES_POWER (1 << 0)
#define GAUNTLET_MOVE_MAESTRO_CHANGES_ACCURACY (1 << 1)
#define GAUNTLET_MOVE_MAESTRO_CHANGES_PP (1 << 2)
#define GAUNTLET_MOVE_MAESTRO_CHANGES_PRIORITY (1 << 3)
#define GAUNTLET_MOVE_MAESTRO_CHANGES_CONDITION_CHANCE (1 << 4)

// A Move variant of a move on offer: its kind, the numbers it changes and what they become, what it does to the user
// (as GauntletMoveMaestroMoveData's userHp), its description, a line of the Debug island's text bank, and its price in
// Heart Scales. No Move variant changes a move's type, category, target or condition
typedef struct {
    u16 move;
    u8 kind;
    u8 changes;
    u8 power;
    u8 accuracy;
    u8 pp;
    s8 priority;
    u8 conditionChance;
    s8 userHp;
    u16 description;
    u8 price;
} GauntletMoveMaestroVariant;

// The rows of the panel, which a comparison judges one by one: the user effect is a line of its own under the effect
enum {
    GAUNTLET_MOVE_MAESTRO_ROW_POWER,
    GAUNTLET_MOVE_MAESTRO_ROW_ACCURACY,
    GAUNTLET_MOVE_MAESTRO_ROW_PP,
    GAUNTLET_MOVE_MAESTRO_ROW_PRIORITY,
    GAUNTLET_MOVE_MAESTRO_ROW_TARGET,
    GAUNTLET_MOVE_MAESTRO_ROW_EFFECT,
    GAUNTLET_MOVE_MAESTRO_ROW_USER_EFFECT,
    GAUNTLET_MOVE_MAESTRO_ROW_COUNT,
};

// What a Move variant does to a row of the Base move, for the player
enum {
    GAUNTLET_MOVE_MAESTRO_VERDICT_UNCHANGED,
    GAUNTLET_MOVE_MAESTRO_VERDICT_BETTER,
    GAUNTLET_MOVE_MAESTRO_VERDICT_WORSE,
};

// The moves on offer, in the order his menu lists them
u32 GauntletMoveMaestro_GetOfferCount(void);
u16 GauntletMoveMaestro_GetOfferedMove(u32 index);
// Reads a move's numbers from the game's move data, as a Base move has them
void GauntletMoveMaestro_ReadBaseMove(u16 move, GauntletMoveMaestroMoveData *data);
// Whether a move of this accuracy never misses: the move data's 0, and anything above 100, are not a chance
BOOL GauntletMoveMaestro_NeverMisses(u8 accuracy);
// The Move variants of a move on offer, by the offer's index, in the order his menu lists them
u32 GauntletMoveMaestro_GetVariantCount(u32 offer);
const GauntletMoveMaestroVariant *GauntletMoveMaestro_GetVariant(u32 offer, u32 index);
// Compares a Move variant with its Base move: gives the Move variant's numbers in after, and for each row
// (GAUNTLET_MOVE_MAESTRO_ROW_*) whether the Move variant leaves it unchanged or makes it better or worse for the player
void GauntletMoveMaestro_CompareVariant(const GauntletMoveMaestroMoveData *base,
                                        const GauntletMoveMaestroVariant *variant, GauntletMoveMaestroMoveData *after,
                                        u8 *verdicts);

#endif // POKEBW2_GAUNTLET_GAUNTLET_MOVE_MAESTRO_H
