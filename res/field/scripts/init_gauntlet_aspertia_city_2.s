#include "asm/field_script.inc"
#include "constants/gauntlet_recruitment_scene.h"

    MapScriptConditions GauntletAspertiaCity2_MapScriptConditions
    MapScriptsEnd

// The Recruitment scene starts while it is to be played, which a new game's setup sets, and never again once its last
// part has written the outcome. The events file's init_scripts has the same condition
GauntletAspertiaCity2_MapScriptConditions:
    MapScriptCondition EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE, RECRUITMENT_SCENE_TO_BE_PLAYED, SCRIPT_ID(GauntletAspertiaCity2_Init_RecruitmentScene)
    MapScriptConditionsEnd
    .balign 4, 0
