// What the Briefing scene leaves behind, Gauntlet's: the one place that says it, for a script that includes
// asm/field_script.inc first. Two scripts use it, so that they cannot drift apart: the scene's own end, in the lab
// (GauntletStriatonCity4_Event_BriefingScene, res/field/scripts/gauntlet_striaton_city_4.s), and the new game's setup
// of a ROM built with the designer's switch, `configure.py --skip-recruitment-scene`
// (NewGame_Global_GauntletRecruitmentScene, global_new_game.s), which starts past both scenes. The scene creates its
// actors itself, so none needs a hide flag.

#include "constants/gauntlet_briefing_scene.h"

    .macro BriefingSceneEndState
    WorkSetConst EVENT_WORK_GAUNTLET_BRIEFING_SCENE, BRIEFING_SCENE_PLAYED
    .endm
