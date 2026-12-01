#ifndef POKEBW2_CONSTANTS_GAUNTLET_RECRUITMENT_SCENE_H
#define POKEBW2_CONSTANTS_GAUNTLET_RECRUITMENT_SCENE_H

// The Recruitment scene's state, Gauntlet's, the value of EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE: for its scripts
// (res/field/scripts/gauntlet_aspertia_city_2.s and gauntlet_aspertia_city.s) and Gauntlet's C. A new game's setup
// sets it to be played, the player's house starts the scene on that value alone, and the scene's last part writes the
// outcome. A save from before the scene existed has 0, and never starts it
#define RECRUITMENT_SCENE_NOT_IN_PLAY 0
#define RECRUITMENT_SCENE_TO_BE_PLAYED 1
#define RECRUITMENT_SCENE_WENT_WILLINGLY 2
#define RECRUITMENT_SCENE_TAKEN_BY_FORCE 3

#endif // POKEBW2_CONSTANTS_GAUNTLET_RECRUITMENT_SCENE_H
