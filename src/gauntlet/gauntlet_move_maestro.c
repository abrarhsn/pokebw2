// Gauntlet: what the Move Maestro offers, the prototype of .scratch/move-maestro-prototype/spec.md. sOffers is the one
// place that lists the moves on offer and sVariants the one that lists their Move variants; everything his menu shows
// of a Base move is read from the game's move data and text banks, so a row of sOffers says only which move it is,
// and a Move variant only what it changes. How a Move variant compares with its Base move is decided here, apart
// from the drawing. His menu, gauntlet_move_maestro_screen.c, draws what this file says.

#include "types.h"
#include "constants/battle.h"
#include "constants/moves.h"
#include "gauntlet/gauntlet_move_maestro.h"
#include "pml/pml_move_tool.h"
#include "text/script/gauntlet_debug_island.h"

// A move on offer
typedef struct {
    u16 move;
} MoveMaestroOffer;

static const MoveMaestroOffer sOffers[] = {
    { MOVE_FLAMETHROWER },
    { MOVE_SURF },
};

// The Move variants of the moves on offer, each move's in the order the menu lists them: the spec's seven examples,
// placeholders all, numbers and prices alike. Surf has no Effect variant, since it inflicts nothing to raise
static const GauntletMoveMaestroVariant sVariants[] = {
    { MOVE_FLAMETHROWER, GAUNTLET_MOVE_MAESTRO_KIND_POWER,
      GAUNTLET_MOVE_MAESTRO_CHANGES_POWER | GAUNTLET_MOVE_MAESTRO_CHANGES_ACCURACY, 115, 85, 0, 0, 0, 0,
      GauntletDebugIsland_Text_MoveMaestroFlamethrowerPower, 3 },
    { MOVE_FLAMETHROWER, GAUNTLET_MOVE_MAESTRO_KIND_EFFECT,
      GAUNTLET_MOVE_MAESTRO_CHANGES_POWER | GAUNTLET_MOVE_MAESTRO_CHANGES_CONDITION_CHANCE, 70, 0, 0, 0, 50, 0,
      GauntletDebugIsland_Text_MoveMaestroFlamethrowerEffect, 3 },
    { MOVE_FLAMETHROWER, GAUNTLET_MOVE_MAESTRO_KIND_PRIORITY,
      GAUNTLET_MOVE_MAESTRO_CHANGES_POWER | GAUNTLET_MOVE_MAESTRO_CHANGES_PRIORITY, 60, 0, 0, 1, 0, 0,
      GauntletDebugIsland_Text_MoveMaestroFlamethrowerPriority, 4 },
    { MOVE_FLAMETHROWER, GAUNTLET_MOVE_MAESTRO_KIND_USER_EFFECT, GAUNTLET_MOVE_MAESTRO_CHANGES_POWER, 110, 0, 0, 0, 0,
      -10, GauntletDebugIsland_Text_MoveMaestroFlamethrowerUserEffect, 4 },
    { MOVE_SURF, GAUNTLET_MOVE_MAESTRO_KIND_POWER,
      GAUNTLET_MOVE_MAESTRO_CHANGES_POWER | GAUNTLET_MOVE_MAESTRO_CHANGES_ACCURACY, 115, 85, 0, 0, 0, 0,
      GauntletDebugIsland_Text_MoveMaestroSurfPower, 3 },
    { MOVE_SURF, GAUNTLET_MOVE_MAESTRO_KIND_PRIORITY,
      GAUNTLET_MOVE_MAESTRO_CHANGES_POWER | GAUNTLET_MOVE_MAESTRO_CHANGES_PRIORITY, 60, 0, 0, 1, 0, 0,
      GauntletDebugIsland_Text_MoveMaestroSurfPriority, 4 },
    { MOVE_SURF, GAUNTLET_MOVE_MAESTRO_KIND_USER_EFFECT, GAUNTLET_MOVE_MAESTRO_CHANGES_POWER, 80, 0, 0, 0, 0, 10,
      GauntletDebugIsland_Text_MoveMaestroSurfUserEffect, 4 },
};

// The highest accuracy a move's data gives as a chance; above it, and at 0, a move never misses, which is better
// than any chance
#define MOVE_MAESTRO_MAX_ACCURACY 100
#define MOVE_MAESTRO_NEVER_MISSES (MOVE_MAESTRO_MAX_ACCURACY + 1)

u32 GauntletMoveMaestro_GetOfferCount(void) {
    return NELEMS(sOffers);
}

u16 GauntletMoveMaestro_GetOfferedMove(u32 index) {
    return sOffers[index].move;
}

void GauntletMoveMaestro_ReadBaseMove(u16 move, GauntletMoveMaestroMoveData *data) {
    data->type = PML_MoveGetParam(move, MOVE_PARAM_TYPE);
    data->category = PML_MoveGetParam(move, MOVE_PARAM_CATEGORY);
    data->power = PML_MoveGetParam(move, MOVE_PARAM_POWER);
    data->accuracy = PML_MoveGetParam(move, MOVE_PARAM_ACCURACY);
    data->pp = PML_MoveGetParam(move, MOVE_PARAM_PP);
    data->priority = PML_MoveGetParam(move, MOVE_PARAM_PRIORITY);
    data->target = PML_MoveGetParam(move, MOVE_PARAM_TARGET);
    data->condition = PML_MoveGetParam(move, MOVE_PARAM_CONDITION);
    data->conditionChance = PML_MoveGetParam(move, MOVE_PARAM_CONDITION_CHANCE);
    data->userHp = 0;
}

u32 GauntletMoveMaestro_GetVariantCount(u32 offer) {
    u32 count = 0;
    u32 i;

    for (i = 0; i < NELEMS(sVariants); i++) {
        if (sVariants[i].move == sOffers[offer].move) {
            count++;
        }
    }
    return count;
}

const GauntletMoveMaestroVariant *GauntletMoveMaestro_GetVariant(u32 offer, u32 index) {
    u32 i;

    for (i = 0; i < NELEMS(sVariants); i++) {
        if (sVariants[i].move == sOffers[offer].move) {
            if (index == 0) {
                return &sVariants[i];
            }
            index--;
        }
    }
    return NULL;
}

// The verdict on a number of which more is better for the player
static u8 GauntletMoveMaestro_JudgeMore(int before, int after) {
    if (after > before) {
        return GAUNTLET_MOVE_MAESTRO_VERDICT_BETTER;
    }
    if (after < before) {
        return GAUNTLET_MOVE_MAESTRO_VERDICT_WORSE;
    }
    return GAUNTLET_MOVE_MAESTRO_VERDICT_UNCHANGED;
}

BOOL GauntletMoveMaestro_NeverMisses(u8 accuracy) {
    return accuracy == 0 || accuracy > MOVE_MAESTRO_MAX_ACCURACY;
}

// An accuracy as a number of which more is better, a move that never misses above every chance
static int GauntletMoveMaestro_GetHitChance(u8 accuracy) {
    if (GauntletMoveMaestro_NeverMisses(accuracy)) {
        return MOVE_MAESTRO_NEVER_MISSES;
    }
    return accuracy;
}

void GauntletMoveMaestro_CompareVariant(const GauntletMoveMaestroMoveData *base,
                                        const GauntletMoveMaestroVariant *variant, GauntletMoveMaestroMoveData *after,
                                        u8 *verdicts) {
    *after = *base;
    if (variant->changes & GAUNTLET_MOVE_MAESTRO_CHANGES_POWER) {
        after->power = variant->power;
    }
    if (variant->changes & GAUNTLET_MOVE_MAESTRO_CHANGES_ACCURACY) {
        after->accuracy = variant->accuracy;
    }
    if (variant->changes & GAUNTLET_MOVE_MAESTRO_CHANGES_PP) {
        after->pp = variant->pp;
    }
    if (variant->changes & GAUNTLET_MOVE_MAESTRO_CHANGES_PRIORITY) {
        after->priority = variant->priority;
    }
    // A chance of nothing is no chance: a move that inflicts nothing keeps its chance
    if ((variant->changes & GAUNTLET_MOVE_MAESTRO_CHANGES_CONDITION_CHANCE) && base->condition != CONDITION_NONE) {
        after->conditionChance = variant->conditionChance;
    }
    after->userHp = variant->userHp;

    verdicts[GAUNTLET_MOVE_MAESTRO_ROW_POWER] = GauntletMoveMaestro_JudgeMore(base->power, after->power);
    verdicts[GAUNTLET_MOVE_MAESTRO_ROW_ACCURACY] = GauntletMoveMaestro_JudgeMore(
        GauntletMoveMaestro_GetHitChance(base->accuracy), GauntletMoveMaestro_GetHitChance(after->accuracy));
    verdicts[GAUNTLET_MOVE_MAESTRO_ROW_PP] = GauntletMoveMaestro_JudgeMore(base->pp, after->pp);
    verdicts[GAUNTLET_MOVE_MAESTRO_ROW_PRIORITY] = GauntletMoveMaestro_JudgeMore(base->priority, after->priority);
    verdicts[GAUNTLET_MOVE_MAESTRO_ROW_TARGET] = GAUNTLET_MOVE_MAESTRO_VERDICT_UNCHANGED;
    verdicts[GAUNTLET_MOVE_MAESTRO_ROW_EFFECT] =
        GauntletMoveMaestro_JudgeMore(base->conditionChance, after->conditionChance);
    // Something given to the user is better and something taken from it worse
    verdicts[GAUNTLET_MOVE_MAESTRO_ROW_USER_EFFECT] = GauntletMoveMaestro_JudgeMore(0, after->userHp);
}
