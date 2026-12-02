#ifndef POKEBW2_CONSTANTS_GAUNTLET_BRIEFING_SCENE_H
#define POKEBW2_CONSTANTS_GAUNTLET_BRIEFING_SCENE_H

#include "constants/directions.h"
#include "constants/obj_codes.h"
#include "constants/sound.h"

// The Briefing scene's state, Gauntlet's, the value of EVENT_WORK_GAUNTLET_BRIEFING_SCENE: for its scripts
// (res/field/scripts/gauntlet_striaton_city_4.s, the Recruitment scene's end in gauntlet_aspertia_city.s) and
// Gauntlet's C. A new game leaves it not in play, and so does a save from before the scene existed; the Recruitment
// scene's end sets it to be played on its black screen, and the Briefing scene's end sets it played on its white one.
// The scene is the lab's reserved arrival, which only the Recruitment scene's end reserves, so no state of this work
// starts it
#define BRIEFING_SCENE_NOT_IN_PLAY 0
#define BRIEFING_SCENE_TO_BE_PLAYED 1
#define BRIEFING_SCENE_PLAYED 2

// Where the player arrives in the lab's upper floor (ZONE_STRIATON_CITY_4), beside the stairs at (10, 2) and facing
// into the room. The scene then puts the player out of view on the stairs, on the black screen, to come up them
// behind the first man
#define BRIEFING_SCENE_LAB_X 11
#define BRIEFING_SCENE_LAB_Z 2
#define BRIEFING_SCENE_LAB_DIRECTION DIR_DOWN

// Fennel's sprite: the female scientist's, which vanilla itself shows as Fennel, until one is drawn for her
#define BRIEFING_SCENE_FENNEL_OBJ_CODE OBJ_CODE_SCIENTIST_F_46

// The lab's music while the scene is to be played (gauntlet/gauntlet_music.c), which the map change into the lab plays
// in place of the town's theme: the arrival and the apology are in silence
#define BRIEFING_SCENE_LAB_BGM SEQ_BGM_SILENCE_FIELD

#endif // POKEBW2_CONSTANTS_GAUNTLET_BRIEFING_SCENE_H
