// What the Recruitment scene leaves behind, Gauntlet's: the one place that says it, for a script that includes
// asm/field_script.inc first. Two scripts use it, so that they cannot drift apart: the scene's own end, in the city
// (GauntletAspertiaCity_Event_RecruitmentScene, res/field/scripts/gauntlet_aspertia_city.s), and the new game's setup
// of a ROM built with the designer's switch, `configure.py --skip-recruitment-scene`
// (NewGame_Global_GauntletRecruitmentScene, global_new_game.s), both with "taken by force", the only outcome a player
// can reach, so that testing past the scene sees what a player sees.
//
// Whatever else the scene's end must leave goes here too: an actor given to the scene has its hide flag set in this
// macro, after the outcome, never in the scene's scripts alone. A hide flag is clear on a new game,
// so that the actor is there for the scene, and set here, so that nothing of the scene is left once it is over.

#include "constants/gauntlet_recruitment_scene.h"

    .macro RecruitmentSceneEndState outcome
    WorkSetConst EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE, \outcome
    // The hide flags of the scene's actors follow, one FlagSet each: the house's, then the city's
    FlagSet EVENT_FLAG_GAUNTLET_HIDE_RECRUITMENT_SCENE_MOM
    FlagSet EVENT_FLAG_GAUNTLET_HIDE_RECRUITMENT_SCENE_DAD
    FlagSet EVENT_FLAG_GAUNTLET_HIDE_RECRUITMENT_SCENE_HOUSE_MUSHARNA
    .endm
