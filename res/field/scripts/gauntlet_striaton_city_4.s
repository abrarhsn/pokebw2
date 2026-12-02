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
// its speaker with no name, placed by the engine (the position 0). After the apology Alder walks back to the window,
// Fennel crosses to the Musharna and back to the console, Burgh goes to Alder's side, and the dive ends with the player
// at the bedside, (7, 7), the Musharna at the machine, (8, 5), and Fennel at the console; nobody stands on the bed,
// and the white comes before anyone would lie in it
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
    FadeEx BRIEFING_SCENE_FADE_MAIN_BLACK, 16, 0, 0
    FadeExWait
    VMSleep 30
    // "Hours later..."
    InfoMessage GauntletStriatonCity4_Text_HoursLater, 2
    MessageWaitAdvance
    InfoMessageClose
    VMSleep 30
    // The lab fades in: the sub screen's master brightness lifts (FadeEx on its black, 2), and the blend on both
    // screens fades out with CallFieldFadeIn, which waits for both
    FadeEx BRIEFING_SCENE_FADE_SUB_BLACK, 16, 0, 0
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
    // The outcome of the Recruitment scene: taken by force, or anything else, which counts as went willingly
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
    // The explanation, lines 18 to 40, the same both ways: its music starts, and Alder turns away and walks back to
    // the window, (14, 7), as he starts to talk, and stands there with his back to the room
    VMSleep 30
    BGMPlay BRIEFING_SCENE_EXPLANATION_BGM
    VMSleep 30
    ActorCommandExec 227, GauntletStriatonCity4_Movement_BriefingScene_AlderBackToWindow
    // "Team Plasma is gathering again.{be01}\nQuietly, for now.\nIt won't stay quiet.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_PlasmaGathering, 227, 0, 0
    MessageWindowCloseAll
    ActorCommandWait
    // "I've seen them myself, in the\nsewers under Castelia.{be01}\nMore every week.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_SeenThemMyself, 228, 0, 0
    MessageWindowCloseAll
    // "They were stopped once.\nI was there.{be01}\nI know how it was done.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_StoppedOnce, 227, 0, 0
    MessageWindowCloseAll
    ActorCommandExec 227, GauntletStriatonCity4_Movement_BriefingScene_Ellipsis
    ActorCommandWait
    // "...I knew.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_IKnew, 227, 0, 0
    MessageWindowCloseAll
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_QuestionMark
    ActorCommandWait
    // "What do you mean, you knew?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WhatDoYouMean, 255, 0, 0
    MessageWindowCloseAll
    // "My memory is going, {0100:0}.{be01}\nNot all at once.{be01}\nA name. A road.\nThen a whole year.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_MemoryIsGoing, 227, 0, 0
    MessageWindowCloseAll
    // "How Plasma was stopped is\nalready gone.{be01}\nI reach for it, and there is\nnothing there.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_AlreadyGone, 227, 0, 0
    MessageWindowCloseAll
    // "Nobody else knows.{be01}\nIf Unova heard its Champion's\nmind was failing,{be01}\nPlasma would march
    // tomorrow.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_NobodyElseKnows, 228, 0, 0
    MessageWindowCloseAll
    // "...I'm sorry.{be01}\nBut what does any of that\nhave to do with me?{be01}\nOr my Musharna?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WhatToDoWithMe, 255, 0, 0
    MessageWindowCloseAll
    // Fennel turns from the console, if she has not already, and speaks
    ActorCommandExec 229, GauntletStriatonCity4_Movement_BriefingScene_FennelTurnsRound
    ActorCommandWait
    // "That part is mine to explain.{be01}\nI'm Fennel. I study dreams.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_ImFennel, 229, 0, 0
    MessageWindowCloseAll
    // She walks over to the Musharna, to (11, 7), below it; it turns to her and backs off a tile, to (11, 5), with
    // its cry, and then holds still as she steps up beside it, to (11, 6)
    ActorCommandExec 229, GauntletStriatonCity4_Movement_BriefingScene_FennelToMusharna
    ActorCommandWait
    ActorCommandExec 224, GauntletStriatonCity4_Movement_BriefingScene_MusharnaShies
    ActorCommandWait
    PVPlay SPECIES_MUSHARNA, 0
    // "Munnaa...!"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_MusharnaShies, 224, 0, 0
    PVWait
    MessageWaitAdvance
    MessageWindowCloseAll
    // "I won't hurt it. May I?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WontHurtIt, 229, 0, 0
    MessageWindowCloseAll
    ActorCommandExec 229, GauntletStriatonCity4_Movement_BriefingScene_FennelStepsUp
    ActorCommandWait
    // "Every Musharna's mist shows\ndreams.{be01}\nYou watch them like pictures\non a wall.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_EveryMusharna, 229, 0, 0
    MessageWindowCloseAll
    // "Yours is different.{be01}\nIts mist doesn't show a dream.\nIt opens one,{be01}\nand a person can walk in\nwide
    // awake.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_YoursIsDifferent, 229, 0, 0
    MessageWindowCloseAll
    // "I have looked for one like it\nfor years.{be01}\nI had begun to think there\nwasn't one.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_LookedForYears, 229, 0, 0
    MessageWindowCloseAll
    // "Walk in... to what?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WalkInToWhat, 255, 0, 0
    MessageWindowCloseAll
    // "To his memories.{be01}\nEach place he remembers is a\nmemory you can walk through.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_ToHisMemories, 229, 0, 0
    MessageWindowCloseAll
    // "Its broken pieces will stand\nin your way, as trainers.{be01}\nBeat enough of them and the\nmemory mends.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_BrokenPieces, 229, 0, 0
    MessageWindowCloseAll
    // "A mended memory leaves a\nshard.{be01}\nBring it back, and that piece\nof him comes back with it.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_Shard, 229, 0, 0
    MessageWindowCloseAll
    // "If all your Pokémon fall,\nthe memory collapses{be01}\nand starts over.{be01}\nYou wake at its
    // edge,\nunharmed.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_StartsOver, 229, 0, 0
    MessageWindowCloseAll
    // "You won't be him.{be01}\nYou'll be walking where he\nwalked.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WontBeHim, 229, 0, 0
    MessageWindowCloseAll
    // "Your Musharna stays here with\nme. It can't go in.{be01}\nIt's what holds the door open.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_MusharnaStays, 229, 0, 0
    MessageWindowCloseAll
    // "You expect me to believe this?{be01}\nThat a Champion just...\nforgets?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_ExpectMeToBelieve, 255, 0, 0
    MessageWindowCloseAll
    VMSleep 30
    // The slip, lines 41 to 52: the music cut dead to silence, and Alder turns from the window to the room
    BGMPlayEx BRIEFING_SCENE_SLIP_BGM, BRIEFING_SCENE_SLIP_FADE_FRAMES
    VMSleep 30
    ActorCommandExec 227, GauntletStriatonCity4_Movement_BriefingScene_FaceLeft
    ActorCommandWait
    VMSleep 15
    // "...Burgh.\nWho's the youngster?{be01}\nHave they come about the\nmachine?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WhosTheYoungster, 227, 0, 0
    MessageWindowCloseAll
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_QuestionMark
    ActorCommandWait
    // "...What?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_What, 255, 0, 0
    MessageWindowCloseAll
    // Burgh goes to Alder's side, to (13, 7), from wherever he stood, and faces him
    WorkCmpConst EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE, RECRUITMENT_SCENE_TAKEN_BY_FORCE
    VMCallIf CMP_EQ, GauntletStriatonCity4_BriefingScene_BurghFromBetween
    VMCallIf CMP_NE, GauntletStriatonCity4_BriefingScene_BurghFromTheDesk
    // "This is {0100:0}, Alder.\nYou sent for them.{be01}\nWe've been talking a while\nnow.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_YouSentForThem, 228, 0, 0
    MessageWindowCloseAll
    // "...{0100:0}.\nYes. Of course.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_OfCourse, 227, 0, 0
    MessageWindowCloseAll
    ActorCommandExec 227, GauntletStriatonCity4_Movement_BriefingScene_Ellipsis
    ActorCommandWait
    // "...It happened again,\ndidn't it.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_HappenedAgain, 227, 0, 0
    MessageWindowCloseAll
    // Fennel goes back to the console, round below the player, and faces it
    ActorCommandExec 229, GauntletStriatonCity4_Movement_BriefingScene_FennelBackToConsole
    ActorCommandWait
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_FaceLeft
    ActorCommandWait
    // "That's the third time tonight.{be01}\nLast month it was once a\nweek.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_ThirdTimeTonight, 228, 0, 0
    MessageWindowCloseAll
    // "...I didn't know.\nI'm sorry.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_IDidntKnow, 255, 0, 0
    MessageWindowCloseAll
    // "Your men knew about my\nparents.{be01}\nThe notices. The house.\nHow?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_YourMenKnew, 255, 0, 0
    MessageWindowCloseAll
    // "I had your family looked into.{be01}\nI'm not proud of it.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_LookedInto, 227, 0, 0
    MessageWindowCloseAll
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_FaceRight
    ActorCommandWait
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_QuestionMark
    ActorCommandWait
    // "...Looked into?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_LookedIntoQuestion, 228, 0, 0
    MessageWindowCloseAll
    // "Help me, and the debt is paid.{be01}\nAll of it, by my own hand.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_DebtIsPaid, 227, 0, 0
    MessageWindowCloseAll
    // "That's a promise.{be01}\nI have few enough left that I\ncan still keep.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_APromise, 227, 0, 0
    MessageWindowCloseAll
    VMSleep 30
    // The agreement, lines 53 to 59: the last piece of music, and Fennel turns from the console to Alder and then to
    // the player, both east of her
    BGMPlay BRIEFING_SCENE_DIVE_BGM
    ActorCommandExec 229, GauntletStriatonCity4_Movement_BriefingScene_FennelTurnsRound
    ActorCommandWait
    // "Alder.\nBefore anything else.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_BeforeAnythingElse, 229, 0, 0
    MessageWindowCloseAll
    // The outcome of the Recruitment scene again, for Fennel's line on consent
    WorkCmpConst EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE, RECRUITMENT_SCENE_TAKEN_BY_FORCE
    VMJumpIf CMP_EQ, GauntletStriatonCity4_BriefingScene_ConsentTakenByForce
    // "I was told {0100:0} knew what\nthey'd be asked.{be01}\nI won't start the machine on\nsomeone who didn't.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_KnewWhatTheydBeAsked, 229, 0, 0
    MessageWindowCloseAll
    VMJump GauntletStriatonCity4_BriefingScene_Asking

GauntletStriatonCity4_BriefingScene_ConsentTakenByForce:
    // "I was told {0100:0} had agreed\nto this.{be01}\nI won't start the machine on\nsomeone who was dragged
    // here.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WasDraggedHere, 229, 0, 0
    MessageWindowCloseAll
GauntletStriatonCity4_BriefingScene_Asking:
    VMSleep 15
    // "So I'm asking, since nobody\nelse did.{be01}\nIf you say no, I'll see you\nhome myself.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_SoImAsking, 229, 0, 0
    MessageWindowCloseAll
    VMSleep 30
    // The player steps forward, to (11, 6), the first movement they make by themselves
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_PlayerStepsForward
    ActorCommandWait
    VMSleep 15
    // "...My parents can't lose the\nhouse.{be01}\nAnd he really doesn't\nremember.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_CantLoseTheHouse, 255, 0, 0
    MessageWindowCloseAll
    // "...All right. I'll do it.{be01}\nTell me what to do.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_IllDoIt, 255, 0, 0
    MessageWindowCloseAll
    // "Thank you.{be01}\nI won't forget...{be01}\nI'll try not to forget this.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_WontForget, 227, 0, 0
    MessageWindowCloseAll
    // "Stand by the bed.{be01}\nMusharna, up here by the\ntank, please.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_StandByTheBed, 229, 0, 0
    MessageWindowCloseAll
    // The dive, lines 60 to 64: the player round to the bedside, at (7, 7) on the bed's east side below the console,
    // facing the bed; the Musharna along to (8, 5), at the machine beside the bed's head and above Fennel, the tile
    // nearest the tank that the room's walkable floor gives it from where it floats; Fennel back to the console; Alder
    // and Burgh stand back where they are, Burgh watching the player
    ActorCommandExec 255, GauntletStriatonCity4_Movement_BriefingScene_PlayerToBedside
    ActorCommandExec 224, GauntletStriatonCity4_Movement_BriefingScene_MusharnaToTank
    ActorCommandExec 229, GauntletStriatonCity4_Movement_BriefingScene_FaceLeft
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_FaceLeft
    ActorCommandWait
    VMSleep 15
    // "{0100:0}.{be01}\nWhatever you find in there,\nbring it back as it was.{be01}\nAll of it.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_BringItBack, 227, 0, 0
    MessageWindowCloseAll
    // Burgh turns to Alder and holds it a moment, then back to the player
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_FaceRight
    ActorCommandWait
    VMSleep 45
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_FaceLeft
    ActorCommandWait
    // "Go carefully.{be01}\nAnd come back and tell me\nwhat it looks like.{be01}\nI'd like to paint it.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_GoCarefully, 228, 0, 0
    MessageWindowCloseAll
    // "Starting now.\nBreathe slowly.{be01}\nDon't fight the mist.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_StartingNow, 229, 0, 0
    MessageWindowCloseAll
    VMSleep 15
    PVPlay SPECIES_MUSHARNA, 0
    // "Munnaa..."
    ActorMessage MSGFILE_SCRIPT, GauntletStriatonCity4_Text_MusharnaGoesUnder, 224, 0, 0
    PVWait
    MessageWaitAdvance
    MessageWindowCloseAll
    // The machine starts: the room shakes once, and the screen and the music fade slowly to white
    VMSleep 15
    // EvCameraShake's arguments (field/script/script_command_camera.c): the sideways and up-and-down amplitudes, the
    // period, the steps, the sideways and up-and-down decays, the step the decay starts at and its interval
    EvCameraShake 0, BRIEFING_SCENE_SHAKE_STRENGTH, BRIEFING_SCENE_SHAKE_PERIOD, BRIEFING_SCENE_SHAKE_STEPS, BRIEFING_SCENE_SHAKE_DECAY_X, 0, BRIEFING_SCENE_SHAKE_DECAY_START, BRIEFING_SCENE_SHAKE_DECAY_INTERVAL
    VMSleep 15
    FadeEx BRIEFING_SCENE_FADE_BOTH_WHITE, 0, 16, BRIEFING_SCENE_DIVE_FADE_SLOWNESS
    BGMFadeOut BRIEFING_SCENE_DIVE_BGM_FADE_FRAMES
    FadeExWait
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

// Burgh to Alder's side, (13, 7): from between Alder and the player, (12, 6), on taken by force
GauntletStriatonCity4_BriefingScene_BurghFromBetween:
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_BurghFromBetween
    ActorCommandWait
    VMReturn

// From the desk, (13, 8), on went willingly
GauntletStriatonCity4_BriefingScene_BurghFromTheDesk:
    ActorCommandExec 228, GauntletStriatonCity4_Movement_BriefingScene_BurghFromTheDesk
    ActorCommandWait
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

GauntletStriatonCity4_Movement_BriefingScene_FaceLeft:
    Move MOVEMENT_FACE_LEFT, 1
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_Ellipsis:
    Move MOVEMENT_ELLIPSIS, 1
    MoveEnd

// Alder from (13, 6) back to the window, (14, 7), at a slow walk, and turns his back to the room
GauntletStriatonCity4_Movement_BriefingScene_AlderBackToWindow:
    Move MOVEMENT_WALK_RIGHT_16F, 1
    Move MOVEMENT_WALK_DOWN_16F, 1
    Move MOVEMENT_FACE_RIGHT, 1
    MoveEnd

// Fennel from the console, (8, 6), round to (11, 7), below the Musharna, and faces it
GauntletStriatonCity4_Movement_BriefingScene_FennelToMusharna:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 3
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

// The Musharna turns to her and backs off a tile, from (11, 6) to (11, 5), still facing her
GauntletStriatonCity4_Movement_BriefingScene_MusharnaShies:
    Move MOVEMENT_FACE_DOWN, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_UP_4F, 1
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

// Fennel steps up beside it, to (11, 6), slowly
GauntletStriatonCity4_Movement_BriefingScene_FennelStepsUp:
    Move MOVEMENT_WALK_UP_16F, 1
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_BurghFromBetween:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    MoveEnd

GauntletStriatonCity4_Movement_BriefingScene_BurghFromTheDesk:
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_FACE_RIGHT, 1
    MoveEnd

// Fennel from (11, 6) round below the player, (10, 6), back to the console, (8, 6), and faces it
GauntletStriatonCity4_Movement_BriefingScene_FennelBackToConsole:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_LEFT_8F, 3
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_FACE_LEFT, 1
    MoveEnd

// The player steps forward a tile, from (10, 6) to (11, 6), slowly
GauntletStriatonCity4_Movement_BriefingScene_PlayerStepsForward:
    Move MOVEMENT_WALK_RIGHT_16F, 1
    MoveEnd

// The player from (11, 6) round to the bedside, (7, 7), and faces the bed
GauntletStriatonCity4_Movement_BriefingScene_PlayerToBedside:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_LEFT_8F, 4
    Move MOVEMENT_FACE_LEFT, 1
    MoveEnd

// The Musharna from (11, 5) along to (8, 5), at the machine, and faces it, a step behind the player
GauntletStriatonCity4_Movement_BriefingScene_MusharnaToTank:
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_WALK_LEFT_16F, 3
    Move MOVEMENT_FACE_LEFT, 1
    MoveEnd
