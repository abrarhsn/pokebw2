// Which of the engine's own Abyssal Ruins rules Gauntlet keeps. Neither runs from an event, so emptying the ruins'
// zones left both as vanilla had them, showing vanilla's global text. The user switched both off on 2026-12-01
// (ticket 15 of .scratch/blank-canvas-every-zone/):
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
