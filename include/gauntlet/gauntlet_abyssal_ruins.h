#ifndef POKEBW2_GAUNTLET_GAUNTLET_ABYSSAL_RUINS_H
#define POKEBW2_GAUNTLET_GAUNTLET_ABYSSAL_RUINS_H

#include "types.h"

// Which of the engine's own Abyssal Ruins rules Gauntlet keeps (gauntlet_abyssal_ruins.c)

// Whether the engine starts the step limit's global scripts as the player walks the ruins' floors. The steps are
// counted either way
BOOL GauntletAbyssalRuins_StartsStepScripts(void);

// Whether the party menu offers Flash and Strength at the spots in front of the ruins' old walls, which start the
// global scripts that move them
BOOL GauntletAbyssalRuins_OffersWallMoves(void);

#endif // POKEBW2_GAUNTLET_GAUNTLET_ABYSSAL_RUINS_H
