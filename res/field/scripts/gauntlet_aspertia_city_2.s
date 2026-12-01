#include "asm/field_script.inc"
#include "constants/directions.h"
#include "constants/gauntlet_recruitment_scene.h"
#include "text/script/gauntlet_aspertia_city_2.h"

    ScriptEntry GauntletAspertiaCity2_Init_RecruitmentScene
    ScriptEntry GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene
    ScriptEntriesEnd

// The Recruitment scene's first part, in the house: the debt overheard. Its map script condition starts it while the
// scene is to be played, which a new game's setup sets: on the first field, where the player is in their bedroom at
// (14, 3) and has no control yet. The house's events stand Mom (actor 0) and Dad (actor 1) across the dining table and
// the player's Musharna (actor 2) beside the player, until the scene's end sets their hide flags. The player says
// nothing: the house's own music plays as the bedroom fades in and fades out at the two lines through the wall, the
// player and the Musharna go to the bedroom doorway, the view slides to the kitchen, where the quiet track starts, for
// the parents' talk and comes back, the Musharna cries, and the player crosses the main room to the front door, past
// Mom, who sees them. It ends by changing the map to the tile outside the front door, where the city's part,
// GauntletAspertiaCity_Event_RecruitmentScene, goes on with the quiet track still playing
GauntletAspertiaCity2_Init_RecruitmentScene:
    ActorsPauseAll
    VMSleep 60
    // The house's music fades out under the first line, which BGMFadeOut doesn't wait for
    BGMFadeOut 30
    // "Dad: ...That's the third notice\nthis month."
    InfoMessage GauntletAspertiaCity2_Text_DadThirdNotice, 2
    LastKeyWait
    InfoMessageClose
    ActorCommandExec 255, GauntletAspertiaCity2_Movement_RecruitmentScene_Player_1
    ActorCommandWait
    WordSetPlayerName 0
    // "Mom: Keep your voice down.\n{0100:0} is asleep."
    InfoMessage GauntletAspertiaCity2_Text_MomKeepVoiceDown, 2
    LastKeyWait
    InfoMessageClose
    VMSleep 30
    ActorCommandExec 255, GauntletAspertiaCity2_Movement_RecruitmentScene_Player_2
    ActorCommandWait
    // To the bedroom doorway, (10, 8), with the Musharna a tile behind
    ActorCommandExec 255, GauntletAspertiaCity2_Movement_RecruitmentScene_Player_3
    ActorCommandExec 2, GauntletAspertiaCity2_Movement_RecruitmentScene_Musharna_1
    ActorCommandWait
    VMSleep 15
    // The view slides to the dining table, between the parents at (1, 4) and (3, 4)
    EvCameraInit
    EvCameraUnbind
    EvCameraMoveTo 9688, 0, 0xed000, 0x28000, 0, 0x48000, 40
    EvCameraWait
    // The quiet track, which Aspertia City keeps as its own while the scene is to be played
    // (gauntlet/gauntlet_music.c), so that it runs on unbroken into the walk
    BGMPlay RECRUITMENT_SCENE_QUIET_BGM
    // "I've been through the numbers again.\nEven with the extra shifts,{be00}\nwe can't cover it."
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity2_Text_CantCoverIt, 1, 0, 0
    LastKeyWait
    MessageWindowCloseAll
    // "Then we ask for more time."
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity2_Text_AskForMoreTime, 0, 0, 0
    LastKeyWait
    MessageWindowCloseAll
    // "We asked. They said no."
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity2_Text_TheySaidNo, 1, 0, 0
    LastKeyWait
    MessageWindowCloseAll
    VMSleep 30
    // "...How long do we have?"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity2_Text_HowLongDoWeHave, 0, 0, 0
    LastKeyWait
    MessageWindowCloseAll
    // "The end of the month.\nAfter that, they take the house."
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity2_Text_TheyTakeTheHouse, 1, 0, 0
    LastKeyWait
    MessageWindowCloseAll
    WordSetPlayerName 0
    // "And {0100:0}?\nWhat do we tell {0100:0}?"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity2_Text_WhatDoWeTell, 0, 0, 0
    LastKeyWait
    MessageWindowCloseAll
    VMSleep 30
    // "Nothing. Not yet.\nOur kid shouldn't have to carry this."
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity2_Text_NothingNotYet, 1, 0, 0
    LastKeyWait
    MessageWindowCloseAll
    VMSleep 30
    // The view comes back to the player in the doorway
    EvCameraReturn 40
    EvCameraWait
    EvCameraRebind
    EvCameraEnd
    VMSleep 30
    // The Musharna's soft cry, shown in the box of a cry, as vanilla's Dreamyard shows the Latios and Latias
    PVPlay SPECIES_MUSHARNA, 0
    // "Musharna: Munnaa..."
    ScreamMessage GauntletAspertiaCity2_Text_MusharnaCry, 2
    PVWait
    MessageWaitAdvance
    InfoMessageClose
    ActorCommandExec 255, GauntletAspertiaCity2_Movement_RecruitmentScene_Player_4
    ActorCommandWait
    // Across the main room, below the table; Mom sees them, and Dad turns too
    ActorCommandExec 255, GauntletAspertiaCity2_Movement_RecruitmentScene_Player_5
    ActorCommandExec 2, GauntletAspertiaCity2_Movement_RecruitmentScene_Player_5
    ActorCommandWait
    ActorCommandExec 0, GauntletAspertiaCity2_Movement_RecruitmentScene_Mom
    ActorCommandExec 1, GauntletAspertiaCity2_Movement_RecruitmentScene_Npc1
    ActorCommandWait
    WordSetPlayerName 0
    // "{0100:0}...?"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity2_Text_MomSeesPlayer, 0, 0, 0
    LastKeyWait
    MessageWindowCloseAll
    // On to the doormat, (5, 9), without a look back
    ActorCommandExec 255, GauntletAspertiaCity2_Movement_RecruitmentScene_Player_6
    ActorCommandExec 2, GauntletAspertiaCity2_Movement_RecruitmentScene_Musharna_2
    ActorCommandWait
    // "Wait.\nHow much did you hear?"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity2_Text_HowMuchDidYouHear, 0, 0, 0
    LastKeyWait
    MessageWindowCloseAll
    VMSleep 30
    // Out of the front door, with no answer
    ActorCommandExec 255, GauntletAspertiaCity2_Movement_RecruitmentScene_Player_7
    ActorCommandExec 2, GauntletAspertiaCity2_Movement_RecruitmentScene_Player_7
    ActorCommandWait
    // The sound of going out with no door on this side, which vanilla's own way out of a house plays as the screen
    // fades (EntranceEffect_DepartureCallback): the house's door is a prop of the city, which opens on the other side
    SEPlay SEQ_SE_KAIDAN
    FadeOutBlackQ
    SEWait
    FadeWait
    // Onto the city's tile of the front door, (47, 761), where the city's part opens the door to let the player out
    RTReserveScript SCRIPT_ID(GauntletAspertiaCity_Event_RecruitmentScene)
    MapChangeCore ZONE_ASPERTIA_CITY, 47, 1, 761, DIR_DOWN
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The end of the Recruitment scene, which the city's part reserves once it has written the outcome: the screen is
// black, and fades in on the bedroom, where a new game starts, and the player has control again, as on a new game of
// the designer's switch. It stands in for where the story's next part takes the player
GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

// Toward the wall the voices come through
GauntletAspertiaCity2_Movement_RecruitmentScene_Player_1:
    Move MOVEMENT_FACE_LEFT, 1
    Move MOVEMENT_WAIT_16F, 1
    MoveEnd

GauntletAspertiaCity2_Movement_RecruitmentScene_Player_2:
    Move MOVEMENT_ELLIPSIS, 1
    MoveEnd

// From (14, 3) to the bedroom doorway, (10, 8)
GauntletAspertiaCity2_Movement_RecruitmentScene_Player_3:
    Move MOVEMENT_WALK_DOWN_8F, 5
    Move MOVEMENT_WALK_LEFT_8F, 4
    MoveEnd

// From (15, 3), through each tile the player has just left, to (11, 8)
GauntletAspertiaCity2_Movement_RecruitmentScene_Musharna_1:
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 5
    Move MOVEMENT_WALK_LEFT_8F, 3
    MoveEnd

// A look back at the Musharna after its cry
GauntletAspertiaCity2_Movement_RecruitmentScene_Player_4:
    Move MOVEMENT_FACE_RIGHT, 1
    Move MOVEMENT_WAIT_32F, 1
    Move MOVEMENT_FACE_LEFT, 1
    Move MOVEMENT_WAIT_16F, 1
    MoveEnd

// From the doorway to (6, 8), below the table
GauntletAspertiaCity2_Movement_RecruitmentScene_Player_5:
    Move MOVEMENT_WALK_LEFT_8F, 4
    MoveEnd

GauntletAspertiaCity2_Movement_RecruitmentScene_Mom:
    Move MOVEMENT_FACE_DOWN, 1
    Move MOVEMENT_EXCLAMATION_MARK, 1
    MoveEnd

GauntletAspertiaCity2_Movement_RecruitmentScene_Npc1:
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

// To the doormat, (5, 9)
GauntletAspertiaCity2_Movement_RecruitmentScene_Player_6:
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

GauntletAspertiaCity2_Movement_RecruitmentScene_Musharna_2:
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_WALK_LEFT_8F, 2
    MoveEnd

// Onto the front door, (5, 10)
GauntletAspertiaCity2_Movement_RecruitmentScene_Player_7:
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd
