#include "asm/field_script.inc"
#include "asm/gauntlet_briefing_scene.inc"
#include "constants/gauntlet_recruitment_scene.h"
#include "text/script/gauntlet_striaton_city_4.h"

    ScriptEntry GauntletStriatonCity4_Event_BriefingScene
    ScriptEntriesEnd

// The Briefing scene, the story's second, on the upper floor of Fennel's old lab in Striaton City: the arrival that the
// Recruitment scene's end reserves, on its black screen, once it has set the scene to be played. The lab is lit as at
// night and silent while the scene is to be played (gauntlet/gauntlet_night.c, gauntlet_music.c). The player stands
// beside the stairs, and has no control until the bedroom. The scene ends on a white screen, sets itself played
// (asm/gauntlet_briefing_scene.inc), so that the bedroom loads on the clock, and changes the map to the bedroom's
// tile, where the arrival, GauntletAspertiaCity2_Event_ArriveAfterBriefingScene, fades in from white
GauntletStriatonCity4_Event_BriefingScene:
    ActorsPauseAll
    // Line 0, a box over black. The screen comes black from the city's fade, the master brightness of both screens,
    // which hides a box too. A box shows over the field's other black, a brightness blend of every layer but BG1,
    // where the box is drawn, as vanilla's Route 21 shows its gangplank's line: so the blend darkens both screens
    // under the master brightness (CallFieldFadeOut with 0, which leaves the master brightness alone), and the main
    // screen's master brightness lifts (FadeEx on the main screen's black, 1), with nothing but the box to show
    CallFieldFadeOut 1, 0
    FadeEx 1, 16, 0, 0
    FadeExWait
    VMSleep 30
    // "Hours later..."
    InfoMessage GauntletStriatonCity4_Text_HoursLater, 2
    MessageWaitAdvance
    InfoMessageClose
    VMSleep 30
    // The lab fades in: the sub screen's master brightness lifts (FadeEx on its black, 2), and the blend on both
    // screens fades out with CallFieldFadeIn, which waits for both
    FadeEx 2, 16, 0, 0
    CallFieldFadeIn 1, 0
    VMSleep 30
    // "(The Briefing scene\nwill play here.)"
    InfoMessage GauntletStriatonCity4_Text_Placeholder, 2
    MessageWaitAdvance
    InfoMessageClose
    VMSleep 30
    FadeOutWhite
    FadeWait
    BriefingSceneEndState
    RTReserveScript SCRIPT_ID(GauntletAspertiaCity2_Event_ArriveAfterBriefingScene)
    MapChangeCore ZONE_ASPERTIA_CITY_2, RECRUITMENT_SCENE_BEDROOM_X, 0, RECRUITMENT_SCENE_BEDROOM_Z, RECRUITMENT_SCENE_BEDROOM_DIRECTION
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
