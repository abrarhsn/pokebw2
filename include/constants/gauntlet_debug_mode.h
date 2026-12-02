#ifndef POKEBW2_CONSTANTS_GAUNTLET_DEBUG_MODE_H
#define POKEBW2_CONSTANTS_GAUNTLET_DEBUG_MODE_H

#include "constants/directions.h"

// Where a Debug mode game starts on the Debug island (ZONE_DEBUG_ISLAND), a flat plane of 16 by 16 tiles, 8 to 23 on
// both axes of its map: near its middle, facing up, toward where the Sparring Pokémon will stand a few tiles ahead
// (gauntlet/gauntlet_debug_mode.c)
#define DEBUG_ISLAND_START_X 16
#define DEBUG_ISLAND_START_Z 20
#define DEBUG_ISLAND_START_DIRECTION DIR_UP

#endif // POKEBW2_CONSTANTS_GAUNTLET_DEBUG_MODE_H
