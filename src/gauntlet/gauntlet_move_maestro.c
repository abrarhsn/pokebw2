// Gauntlet: what the Move Maestro offers, the prototype of .scratch/move-maestro-prototype/spec.md. sOffers is the one
// place that lists the moves on offer; everything his menu shows of a Base move is read from the game's move data
// and text banks, so a row here says only which move it is. His menu, gauntlet_move_maestro_screen.c, draws what
// this file says.

#include "types.h"
#include "constants/moves.h"
#include "gauntlet/gauntlet_move_maestro.h"
#include "pml/pml_move_tool.h"

// A move on offer
typedef struct {
    u16 move;
} MoveMaestroOffer;

static const MoveMaestroOffer sOffers[] = {
    { MOVE_FLAMETHROWER },
    { MOVE_SURF },
};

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
}
