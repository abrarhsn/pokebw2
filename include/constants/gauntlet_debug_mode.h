#ifndef POKEBW2_CONSTANTS_GAUNTLET_DEBUG_MODE_H
#define POKEBW2_CONSTANTS_GAUNTLET_DEBUG_MODE_H

#include "constants/directions.h"

// Where a Debug mode game starts on the Debug island (ZONE_DEBUG_ISLAND), a flat plane of 16 by 16 tiles, 8 to 23 on
// both axes of its map: near its middle, facing up, toward where the Sparring Pokémon will stand a few tiles ahead
// (gauntlet/gauntlet_debug_mode.c)
#define DEBUG_ISLAND_START_X 16
#define DEBUG_ISLAND_START_Z 20
#define DEBUG_ISLAND_START_DIRECTION DIR_UP

// Debug mode's six sets, in the debug party's order, which are the debug party's Pokémon and the Sparring Pokémon
// both: the table in gauntlet/gauntlet_battle.c
#define DEBUG_SET_ARCANINE 0
#define DEBUG_SET_NIDOKING 1
#define DEBUG_SET_MILOTIC 2
#define DEBUG_SET_FLYGON 3
#define DEBUG_SET_SNORLAX 4
#define DEBUG_SET_SABLEYE 5
#define DEBUG_SET_COUNT 6

#endif // POKEBW2_CONSTANTS_GAUNTLET_DEBUG_MODE_H
