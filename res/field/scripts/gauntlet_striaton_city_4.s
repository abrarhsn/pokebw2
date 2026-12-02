#include "asm/field_script.inc"
#include "asm/gauntlet_briefing_scene.inc"
#include "constants/directions.h"
#include "constants/gauntlet_recruitment_scene.h"
#include "constants/move_codes.h"
#include "constants/obj_codes.h"
#include "text/script/gauntlet_striaton_city_4.h"

    ScriptEntry GauntletStriatonCity4_Event_BriefingScene
    ScriptEntriesEnd

// The Briefing scene, the story's second, on the upper floor of Fennel's old lab in Striaton City: the arrival that the
// Recruitment scene's end reserves, on its black screen, once it has set the scene to be played. The lab is lit as at
// night and silent while the scene is to be played (gauntlet/gauntlet_night.c, gauntlet_music.c). The player has no
// control until the bedroom. The scene ends on a white screen, sets itself played (asm/gauntlet_briefing_scene.inc),
// so that the bedroom loads on the clock, and changes the map to the bedroom's tile, where the arrival,
// GauntletAspertiaCity2_Event_ArriveAfterBriefingScene, fades in from white.
//
// The cast are actors the script creates, so that the lab's events hold none of them and the map change at the end
// leaves none behind: the Musharna (224), the two men (225, who announces the player, and 226, who remarks on how they
// came), Alder (227), Burgh (228) and Fennel (229). Alder stands at the east window with his back to the room, at
// (14, 7); Burgh by the desk in the south-east, at (13, 8), turned to it; Fennel at the machine's console, at (8, 6),
// turned to it. The men, the player and the Musharna wait out of view on the stairs, at (10, 2), whose own tile is
// not walkable, and come up them one after another into the corridor, as anyone arriving by stairs steps off them;
// the men leave by stepping back onto the stairs, with the stairs' sound, and are hidden there. Every balloon is on
// its speaker with no name, placed by the engine (the position 0)
GauntletStriatonCity4_Event_BriefingScene:
    ActorsPauseAll
    // On the black screen: Alder, Burgh and Fennel in place, and the men, the player and the Musharna hidden on the
    // stairs
    ActorNew 14, 7, DIR_RIGHT, 227, OBJ_CODE_ALDER, MOVE_CODE_NONE
    ActorNew 13, 8, DIR_LEFT, 228, OBJ_CODE_BURGH, MOVE_CODE_NONE
    ActorNew 8, 6, DIR_LEFT, 229, BRIEFING_SCENE_FENNEL_OBJ_CODE, MOVE_CODE_NONE
    ActorNew 10, 2, DIR_RIGHT, 225, OBJ_CODE_CLERK_M_67, MOVE_CODE_NONE
    ActorNew 10, 2, DIR_RIGHT, 224, OBJ_CODE_MUSHARNA, MOVE_CODE_NONE
    ActorNew 10, 2, DIR_RIGHT, 226, OBJ_CODE_CLERK_M_67, MOVE_CODE_NONE
    ActorSetGPosition 255, 10, 0, 2, DIR_RIGHT
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_Hide
    ActorCommandExec 225, GauntletStriatonCity4_Movement_BriefingScene_Hide
    ActorCommandExec 224, GauntletStriatonCity4_Movement_BriefingScene_Hide
    ActorCommandExec 226, GauntletStriatonCity4_Movement_BriefingScene_Hide
    ActorCommandWait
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
    // The men walk the player and the Musharna in, in single file down the corridor from the stairs: the first man
    // to (11, 7), the player to (11, 6), the Musharna to (11, 5) and the second man to (11, 4)
    ActorCommandExec 225, GauntletStriatonCity4_Movement_BriefingScene_ArriveFirstMan
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_ArrivePlayer
    ActorCommandExec 224, GauntletStriatonCity4_Movement_BriefingScene_ArriveMusharna
    ActorCommandExec 226, GauntletStriatonCity4_Movement_BriefingScene_ArriveSecondMan
    ActorCommandWait
    VMSleep 15
    ActorCommandExec 225, GauntletStriatonCity4_Movement_BriefingScene_FaceRight
    ActorCommandWait
    WordSetPlayerName 0
    // "Sir. {0100:0},\nand the Musharna.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_SirAndTheMusharna, 225, 0, 0
    MessageWindowCloseAll
    // The outcome of the Recruitment scene, read once: taken by force, or anything else, which counts as went
    // willingly
    WorkCmpConst EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE, RECRUITMENT_SCENE_TAKEN_BY_FORCE
    VMJumpIf CMP_EQ, GauntletStriatonCity4_BriefingScene_TakenByForce
    VMCall GauntletStriatonCity4_BriefingScene_Dismissal
    // "...Where is this?{be01}\nThey said someone here could\nhelp my family.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_HelpMyFamily, 255, 0, 0
    MessageWindowCloseAll
    VMCall GauntletStriatonCity4_BriefingScene_YouHaveMyWord
    // "You came because strangers\nasked, and gave you no reason.{be01}\nThat took more nerve than I\nhad any right to
    // expect.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_TookNerve, 227, 0, 0
    MessageWindowCloseAll
    // "I'm sorry for the secrecy,\nand for the hour.{be01}\nThere isn't time to do this\nproperly.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_SorryForTheSecrecy, 227, 0, 0
    MessageWindowCloseAll
    VMJump GauntletStriatonCity4_BriefingScene_WhoAreYou

GauntletStriatonCity4_BriefingScene_TakenByForce:
    // "This one didn't come\nquietly.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_DidntComeQuietly, 226, 0, 0
    MessageWindowCloseAll
    VMCall GauntletStriatonCity4_BriefingScene_Dismissal
    // "S-stay back!\nWhere is this?{be01}\nWhat do you want with us?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_StayBack, 255, 0, 0
    MessageWindowCloseAll
    VMCall GauntletStriatonCity4_BriefingScene_YouHaveMyWord
    // "Your word?{be01}\nYour men set three Krookodile\non us!{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_YourWord, 255, 0, 0
    MessageWindowCloseAll
    // Burgh learns of it, and Fennel turns round from the console for the first time
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_Exclamation
    ActorCommandExec 229, GauntletStriatonCity4_Movement_BriefingScene_FennelTurnsRound
    ActorCommandWait
    // "...They did what?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_TheyDidWhat, 228, 0, 0
    MessageWindowCloseAll
    // Burgh crosses the room and stands between Alder and the player, facing Alder
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_BurghStepsBetween
    ActorCommandWait
    // "Alder.\nTell me that isn't true.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_TellMeIsntTrue, 228, 0, 0
    MessageWindowCloseAll
    VMSleep 15
    // "It's true. I told them not to\ncome back without {0100:0}.{be01}\nThat was my word, not theirs.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_ItsTrue, 227, 0, 0
    MessageWindowCloseAll
    // "I'm sorry. Truly.{be01}\nAnd I would give the same\norder again.{be01}\nThere isn't time to do this\nkindly.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_SameOrderAgain, 227, 0, 0
    MessageWindowCloseAll
// Both ways again: the player asks who these people are, and Burgh answers, from where he stands
GauntletStriatonCity4_BriefingScene_WhoAreYou:
    VMSleep 15
    // "...Who are you people?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WhoAreYouPeople, 255, 0, 0
    MessageWindowCloseAll
    // "This is Alder.\nUnova's Champion,{be01}\nuntil he laid the title down.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_ThisIsAlder, 228, 0, 0
    MessageWindowCloseAll
    // "I'm Burgh. I keep the Gym in\nCastelia, and I paint.{be01}\nTonight I seem to be the one\nwho vouches for
    // people.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_ImBurgh, 228, 0, 0
    MessageWindowCloseAll
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_QuestionMark
    ActorCommandWait
    // "The Champion...?{be01}\nNo. Why would the Champion\nneed me?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WhyWouldTheChampion, 255, 0, 0
    MessageWindowCloseAll
    VMSleep 30
    FadeOutWhite
    FadeWait
    BriefingSceneEndState
    RTReserveScript SCRIPT_ID(GauntletAspertiaCity2_Event_ArriveAfterBriefingScene)
    MapChangeCore ZONE_ASPERTIA_CITY_2, RECRUITMENT_SCENE_BEDROOM_X, 0, RECRUITMENT_SCENE_BEDROOM_Z, RECRUITMENT_SCENE_BEDROOM_DIRECTION
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// Both ways: Alder dismisses the men without turning, and they go back up the corridor and down the stairs, the second
// man first; then Alder turns and walks up to (13, 6), the player steps back to (10, 6), still facing him, and the
// Musharna moves down in front of them, to (11, 6)
GauntletStriatonCity4_BriefingScene_Dismissal:
    VMSleep 15
    // "...Thank you.\nThat will be all.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_ThatWillBeAll, 227, 0, 0
    MessageWindowCloseAll
    VMSleep 15
    ActorCommandExec 226, GauntletStriatonCity4_Movement_BriefingScene_LeaveSecondMan_1
    ActorCommandExec 225, GauntletStriatonCity4_Movement_BriefingScene_LeaveFirstMan_1
    ActorCommandWait
    SEPlay SEQ_SE_KAIDAN
    ActorCommandExec 226, GauntletStriatonCity4_Movement_BriefingScene_DownTheStairs
    ActorCommandExec 225, GauntletStriatonCity4_Movement_BriefingScene_LeaveFirstMan_2
    ActorCommandWait
    ActorCommandExec 225, GauntletStriatonCity4_Movement_BriefingScene_LeaveFirstMan_3
    ActorCommandWait
    SEPlay SEQ_SE_KAIDAN
    ActorCommandExec 225, GauntletStriatonCity4_Movement_BriefingScene_DownTheStairs
    ActorCommandWait
    VMSleep 30
    ActorCommandExec 227, GauntletStriatonCity4_Movement_BriefingScene_AlderTurns
    ActorCommandWait
    ActorCommandExec 227, GauntletStriatonCity4_Movement_BriefingScene_AlderWalksUp
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_FaceRight
    ActorCommandWait
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_Exclamation
    ActorCommandWait
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_PlayerStepsBack
    ActorCommandExec 224, GauntletStriatonCity4_Movement_BriefingScene_MusharnaShields
    ActorCommandWait
    VMSleep 15
    VMReturn

// Both ways: Alder's word
GauntletStriatonCity4_BriefingScene_YouHaveMyWord:
    // "Easy. Nobody here will lay\na hand on you.{be01}\nYou have my word.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_YouHaveMyWord, 227, 0, 0
    MessageWindowCloseAll
    VMReturn

    .balign 4, 0
GauntletStriatonCity4_Movement_BriefingScene_Hide:
    Move MOVEMENT_SET_HIDDEN_FLAG, 1
    MoveEnd

// Up the stairs one after another, each 8 frames behind the one ahead, so that each comes into view on the stairs as
// the one ahead steps off them: off the stairs to (11, 2) and down the corridor, x 11
GauntletStriatonCity4_Movement_BriefingScene_ArriveFirstMan:
    Move MOVEMENT_CLEAR_HIDDEN_FLAG, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 5
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_ArrivePlayer:
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_CLEAR_HIDDEN_FLAG, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 4
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_ArriveMusharna:
    Move MOVEMENT_WAIT_8F, 2
    Move MOVEMENT_CLEAR_HIDDEN_FLAG, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 3
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_ArriveSecondMan:
    Move MOVEMENT_WAIT_8F, 3
    Move MOVEMENT_CLEAR_HIDDEN_FLAG, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 2
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_FaceRight:
    Move MOVEMENT_FACE_RIGHT, 1
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_Exclamation:
    Move MOVEMENT_EXCLAMATION_MARK, 1
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_QuestionMark:
    Move MOVEMENT_QUESTION_MARK, 1
    MoveEnd

// The second man, from (11, 4) up the corridor to (11, 2), beside the stairs, while the first goes round the player
// and the Musharna, from (11, 7) to (10, 6)
GauntletStriatonCity4_Movement_BriefingScene_LeaveSecondMan_1:
    Move MOVEMENT_WALK_UP_8F, 2
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_LeaveFirstMan_1:
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

// The first man on up past them to (10, 5), and then round into the corridor and up it to (11, 2)
GauntletStriatonCity4_Movement_BriefingScene_LeaveFirstMan_2:
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_LeaveFirstMan_3:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_WALK_UP_8F, 2
    MoveEnd

// From (11, 2) onto the stairs, (10, 2), and out of view down them
GauntletStriatonCity4_Movement_BriefingScene_DownTheStairs:
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_SET_HIDDEN_FLAG, 1
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_AlderTurns:
    Move MOVEMENT_FACE_LEFT, 1
    Move MOVEMENT_WAIT_16F, 1
    MoveEnd

// Alder from the window, (14, 7), to (13, 6), facing the player two tiles off
GauntletStriatonCity4_Movement_BriefingScene_AlderWalksUp:
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_FACE_LEFT, 1
    MoveEnd

// The player backs off a tile, from (11, 6) to (10, 6), still facing Alder
GauntletStriatonCity4_Movement_BriefingScene_PlayerStepsBack:
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

// The Musharna drifts down from behind the player, (11, 5), into the tile they left, (11, 6), and faces Alder
GauntletStriatonCity4_Movement_BriefingScene_MusharnaShields:
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_WALK_DOWN_16F, 1
    Move MOVEMENT_FACE_RIGHT, 1
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_FennelTurnsRound:
    Move MOVEMENT_FACE_RIGHT, 1
    MoveEnd

// Burgh from the desk, (13, 8), up past where Alder stood and round to (12, 6), between Alder and the Musharna, and
// faces Alder
GauntletStriatonCity4_Movement_BriefingScene_BurghStepsBetween:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_FACE_RIGHT, 1
    MoveEnd
