// Which of the engine's own Abyssal Ruins rules Gauntlet keeps: neither. Both start global scripts from the engine
// rather than from an event, so the ruins' zones, emptied of their events, would still run them, with vanilla's text.
// docs/stages.md records the decision.
//
// - The step limit: event_abyssal_ruins.c starts global_abyssal_ruins.s's scripts at the 0th, 100th, 300th and 450th
//   step on the floors, and at the 500th and every step after it the torrent that washes the player out to Undella
//   Bay. The count itself stays in the player save, for a stage to use.
// - The walls: Flash and Strength used in front of two of the floors' walls start the global scripts that move them.
//   The walls were NPCs, which are gone, so the scripts would only shake the camera and say that a wall moved.

#include "types.h"
#include "gauntlet/gauntlet_abyssal_ruins.h"

BOOL GauntletAbyssalRuins_StartsStepScripts(void) {
    return FALSE;
}

BOOL GauntletAbyssalRuins_OffersWallMoves(void) {
    return FALSE;
}
