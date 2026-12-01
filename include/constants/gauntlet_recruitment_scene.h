#ifndef POKEBW2_CONSTANTS_GAUNTLET_RECRUITMENT_SCENE_H
#define POKEBW2_CONSTANTS_GAUNTLET_RECRUITMENT_SCENE_H

#include "constants/directions.h"
#include "constants/sound.h"

// The Recruitment scene's state, Gauntlet's, the value of EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE: for its scripts
// (res/field/scripts/gauntlet_aspertia_city_2.s and gauntlet_aspertia_city.s) and Gauntlet's C. A new game's setup
// sets it to be played, the player's house starts the scene on that value alone, and the scene's last part writes the
// outcome, always taken by force since the player can only say no; went willingly stays defined, unused. A save from
// before the scene existed has 0, and never starts it
#define RECRUITMENT_SCENE_NOT_IN_PLAY 0
#define RECRUITMENT_SCENE_TO_BE_PLAYED 1
#define RECRUITMENT_SCENE_WENT_WILLINGLY 2
#define RECRUITMENT_SCENE_TAKEN_BY_FORCE 3

// The player's bedroom, in their house (ZONE_ASPERTIA_CITY_2), where a new game starts (LoadAspertiaCitySpawnInfo,
// system/zone/zone_spawn.c) and where the scene's end puts the player back: beside the bed, facing up, as vanilla's
// opening put them. The scene starts there, and a new game of the designer's switch gives control there
#define RECRUITMENT_SCENE_BEDROOM_X 14
#define RECRUITMENT_SCENE_BEDROOM_Z 3
#define RECRUITMENT_SCENE_BEDROOM_DIRECTION DIR_UP

// The scene's two pieces of music, provisional picks from the spec's candidates until the user chooses by ear. The
// quiet one is Aspertia City's own music while the scene is to be played (gauntlet/gauntlet_music.c), which starts as
// the player steps out of the house; the tense one starts when the men come on screen
#define RECRUITMENT_SCENE_QUIET_BGM SEQ_BGM_E_EMOTION
#define RECRUITMENT_SCENE_TENSE_BGM SEQ_BGM_DARK_TRINITY

#endif // POKEBW2_CONSTANTS_GAUNTLET_RECRUITMENT_SCENE_H
