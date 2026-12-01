#include "asm/field_script.inc"
#include "constants/directions.h"
#include "constants/gauntlet_recruitment_scene.h"
#include "text/script/gauntlet_aspertia_city.h"

    ScriptEntry GauntletAspertiaCity_Event_RecruitmentScene
    ScriptEntriesEnd

// The Recruitment scene's second part, in the city, which the house's part reserves: the screen is black, and the
// player stands outside their front door. A skeleton, one placeholder line, until the walk to the outlook and the
// men's offer are written; it always records that the player went willingly. The outcome is written before the map
// changes back, so that the house loads without the scene, and the bedroom's arrival,
// GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene, gives the player control
GauntletAspertiaCity_Event_RecruitmentScene:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    // "(The Recruitment scene:\nthe city.)"
    InfoMessage GauntletAspertiaCity_Text_RecruitmentSceneCity, 2
    LastKeyWait
    InfoMessageClose
    FadeOutBlackQ
    FadeWait
    // The house's actors, gone once the scene is over (ticket 04's; they move to the scene's end state of ticket 03)
    FlagSet EVENT_FLAG_GAUNTLET_HIDE_RECRUITMENT_SCENE_MOM
    FlagSet EVENT_FLAG_GAUNTLET_HIDE_RECRUITMENT_SCENE_DAD
    FlagSet EVENT_FLAG_GAUNTLET_HIDE_RECRUITMENT_SCENE_HOUSE_MUSHARNA
    WorkSetConst EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE, RECRUITMENT_SCENE_WENT_WILLINGLY
    RTReserveScript SCRIPT_ID(GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene)
    MapChangeCore ZONE_ASPERTIA_CITY_2, 14, 0, 3, DIR_UP
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
