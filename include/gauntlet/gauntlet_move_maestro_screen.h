#ifndef POKEBW2_GAUNTLET_GAUNTLET_MOVE_MAESTRO_SCREEN_H
#define POKEBW2_GAUNTLET_GAUNTLET_MOVE_MAESTRO_SCREEN_H

#include "types.h"
#include "gfl/heap/heap.h"

// Gauntlet: the Move Maestro's menu, a screen of the field's bottom-screen table
// (FIELD_SUBSCREEN_ID_GAUNTLET_MOVE_MAESTRO in field/menu/menu_subscreen.h), which the Debug island's Move Maestro
// opens with FieldSubscreenChange and which his script waits on until it is closed

typedef struct GauntletMoveMaestroScreen GauntletMoveMaestroScreen;

// Takes the bottom screen's layers and loads the screen's graphics, while the bottom screen is faded out
GauntletMoveMaestroScreen *GauntletMoveMaestroScreen_Create(HeapID heapId);
// Gives the layers back and frees the screen, while the bottom screen is faded out
void GauntletMoveMaestroScreen_Free(GauntletMoveMaestroScreen *screen);
// Runs a frame of the screen: its background drifts, and, where acceptsInput (once the bottom screen has faded in), it
// reads the buttons
void GauntletMoveMaestroScreen_Update(GauntletMoveMaestroScreen *screen, BOOL acceptsInput);
// Whether the screen is still open, which is until the player closes it
BOOL GauntletMoveMaestroScreen_IsOpen(GauntletMoveMaestroScreen *screen);

#endif // POKEBW2_GAUNTLET_GAUNTLET_MOVE_MAESTRO_SCREEN_H
