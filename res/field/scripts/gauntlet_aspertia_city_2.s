#include "asm/field_script.inc"
#include "constants/directions.h"
#include "constants/gauntlet_recruitment_scene.h"
#include "text/script/gauntlet_aspertia_city_2.h"

    ScriptEntry GauntletAspertiaCity2_Init_RecruitmentScene
    ScriptEntry GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene
    ScriptEntriesEnd

// The Recruitment scene's first part, in the house. Its map script condition starts it while the scene is to be
// played, which a new game's setup sets: on the first field, where the player is in their bedroom and has no control
// yet. A skeleton, one placeholder line, until the parents' talk is written. It ends by changing the map to the tile
// outside the front door, where the city's part, GauntletAspertiaCity_Event_RecruitmentScene, goes on
GauntletAspertiaCity2_Init_RecruitmentScene:
    ActorsPauseAll
    // "(The Recruitment scene:\nthe house.)"
    InfoMessage GauntletAspertiaCity2_Text_RecruitmentSceneHouse, 2
    LastKeyWait
    InfoMessageClose
    FadeOutBlackQ
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletAspertiaCity_Event_RecruitmentScene)
    MapChangeCore ZONE_ASPERTIA_CITY, 47, 1, 762, DIR_DOWN
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The end of the Recruitment scene, which the city's part reserves once it has written the outcome: the screen is
// black, and fades in on the bedroom, where the player has control again. A skeleton, one placeholder line, until the
// story's next part takes the player elsewhere
GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    // "(The Recruitment scene:\nback in the bedroom.)"
    InfoMessage GauntletAspertiaCity2_Text_RecruitmentSceneBedroom, 2
    LastKeyWait
    InfoMessageClose
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
