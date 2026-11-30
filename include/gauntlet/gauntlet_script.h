#ifndef POKEBW2_GAUNTLET_GAUNTLET_SCRIPT_H
#define POKEBW2_GAUNTLET_GAUNTLET_SCRIPT_H

#include "types.h"

// Gauntlet's checks on the field scripts (gauntlet_script.c)

// Whether script file fileId of the field scripts' archive, loaded at scriptData, has the script at index in its
// entry table, so that the script system can jump to it
BOOL GauntletScript_HasEntry(u16 fileId, const void *scriptData, u32 index);

#endif // POKEBW2_GAUNTLET_GAUNTLET_SCRIPT_H
