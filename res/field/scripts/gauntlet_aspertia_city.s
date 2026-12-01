#include "asm/field_script.inc"
#include "asm/gauntlet_recruitment_scene.inc"
#include "constants/directions.h"
#include "constants/move_codes.h"
#include "constants/obj_codes.h"
#include "text/script/gauntlet_aspertia_city.h"

    ScriptEntry GauntletAspertiaCity_Event_RecruitmentScene
    ScriptEntriesEnd

// The Recruitment scene's second part, in the city, which the house's part reserves: the screen is black, the quiet
// track the house started goes on (Aspertia's own music while the scene is to be played, gauntlet/gauntlet_music.c),
// and the player stands on the tile of their front door, at (47, 761), hidden until the door opens. The Musharna (224)
// and the two men (225, who talks, and 226, who watches the Musharna) are actors the script creates, so that the
// zone's events hold none of them and the map change at the end leaves none behind; none has a hide flag. The player
// and the Musharna walk down the middle of the streets to the foot of the outlook's lower stair, where the player
// thinks aloud, and climb side by side to the rail. The men come up behind; at the first man's call the player walks
// back to them, out of the wide view that Aspertia's camera gives the rail's top (res/field/cameras/areas/001.json,
// tiles 32 to 38 by 709 to 715), and the talk happens on the top of the upper stairs, with the field's usual camera.
// The answer is the outcome. The scene's end state, the outcome and whatever else the scene leaves
// (asm/gauntlet_recruitment_scene.inc), is written before the map changes back, so that the house loads without the
// scene, and the bedroom's arrival, GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene, gives the player control.
// Every balloon of the talk is at the top of the screen (the position 1), clear of the player, the Musharna and the
// men below them
GauntletAspertiaCity_Event_RecruitmentScene:
    ActorsPauseAll
    // The player and the Musharna wait behind the door, on its tile, hidden
    ActorNew 47, 761, DIR_DOWN, 224, OBJ_CODE_MUSHARNA, MOVE_CODE_NONE
    ActorSetGPosition 224, 47, 1, 761, DIR_DOWN
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_1
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Player_1
    ActorCommandWait
    FadeInBlackQ
    FadeWait
    VMSleep 15
    // The front door opens with its own animation and sound, the player steps out and aside and the Musharna after
    // them, and the door closes behind them, as vanilla's arrival through a door goes (EntranceEffect_ArrivalCallback)
    BMCreateHandleByGPosition 0x8020, 1, 47, 761
    BMHndAudioVisualAnimPlay 0x8020, 0
    BMHndAnimWait 0x8020
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_2
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_1
    ActorCommandWait
    BMHndAudioVisualAnimPlay 0x8020, 1
    BMHndAnimWait 0x8020
    BMReleaseHandle 0x8020
    VMSleep 30
    // Down the middle of the streets to the foot of the outlook's lower stair, the Musharna a step behind: 57 tiles
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_3
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_2
    ActorCommandWait
    VMSleep 30
    // "...I wish there was something\nI could do.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_WishICouldHelp, 255, 0, 0
    MessageWindowCloseAll
    VMSleep 15
    // "I can't think straight.{be01}\nMaybe the outlook will help.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_CantThinkStraight, 255, 0, 0
    MessageWindowCloseAll
    VMSleep 15
    // Up the lower stair, across the terrace and up the middle of the upper stairs, side by side, to the rail at
    // (37, 709) and (38, 709)
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_4
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Player_4
    ActorCommandWait
    VMSleep 90
    // The men come up the upper stairs from the terrace, out of view, and stop on them below the top
    ActorNew 37, 724, DIR_UP, 225, OBJ_CODE_CLERK_M_67, MOVE_CODE_NONE
    ActorSetGPosition 225, 37, 5, 724, DIR_UP
    ActorNew 38, 724, DIR_UP, 226, OBJ_CODE_CLERK_M_67, MOVE_CODE_NONE
    ActorSetGPosition 226, 38, 5, 724, DIR_UP
    BGMPlay RECRUITMENT_SCENE_TENSE_BGM
    ActorCommandExec 225, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_1
    ActorCommandExec 226, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_1
    ActorCommandWait
    VMSleep 15
    // From behind the player, who still looks out from the rail: "Quite a view.{be01}\nHard to enjoy with so much\non
    // your mind, I'd imagine.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_QuiteAView, 225, 1, 0
    MessageWindowCloseAll
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_5
    ActorCommandWait
    // The player turns and walks back towards the men with the Musharna, out of the wide view
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_6
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Player_6
    ActorCommandWait
    // "Wait...{be01}\nWho are you?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_WhoAreYou, 255, 1, 0
    MessageWindowCloseAll
    WordSetPlayerName 0
    // "{0100:0}, isn't it?\nDon't be alarmed.{be01}\nWe've been hoping to meet you.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_HopingToMeetYou, 225, 1, 0
    MessageWindowCloseAll
    // "How do you know my name?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_HowDoYouKnowMyName, 255, 1, 0
    MessageWindowCloseAll
    // "We make it our business\nto know things.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_OurBusinessToKnow, 225, 1, 0
    MessageWindowCloseAll
    // The second man steps up towards the Musharna, which he has watched from below it, and stays turned to it
    ActorCommandExec 226, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_2
    ActorCommandWait
    // "That's the one.\nLook at the mist coming off it.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_ThatsTheOne, 226, 1, 0
    MessageWindowCloseAll
    // The player looks at the Musharna as they ask, then back at the men
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_7
    ActorCommandWait
    // "My Musharna...?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_MyMusharna, 255, 1, 0
    MessageWindowCloseAll
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_8
    ActorCommandWait
    // "Your Musharna is remarkable.{be01}\nIt can do something no other\nMusharna can.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_MusharnaIsRemarkable, 225, 1, 0
    MessageWindowCloseAll
    // "What are you talking about?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_WhatAreYouTalkingAbout, 255, 1, 0
    MessageWindowCloseAll
    // "We represent people who need\nexactly that,{be01}\nand who pay for what they need.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_PeopleWhoNeedThat, 225, 1, 0
    MessageWindowCloseAll
    // "We know about the notices.{be01}\nThe end of the month.\nThe house.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_WeKnowAboutTheNotices, 225, 1, 0
    MessageWindowCloseAll
    // "Wait, what?{be01}\nHow do you know about that?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_HowDoYouKnowAboutThat, 255, 1, 0
    MessageWindowCloseAll
    // "That isn't important.{be01}\nWhat's important is that we\ncan help.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_WeCanHelp, 225, 1, 0
    MessageWindowCloseAll
    // "Help us, and your parents'\ndebt disappears.{be01}\nAll of it.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_DebtDisappears, 225, 1, 0
    MessageWindowCloseAll
    // "...All of it?{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_AllOfIt, 255, 1, 0
    MessageWindowCloseAll
    // "All we ask is that you and your\nMusharna come with us.{be01}\nWill you?"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_ComeWithUs, 225, 1, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAspertiaCity_RecruitmentScene_Refuse
    // "A sensible answer.{be01}\nYour parents raised you well.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_SensibleAnswer, 225, 1, 0
    MessageWindowCloseAll
    // "The car is waiting.\nThis way.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_CarIsWaiting, 226, 1, 0
    MessageWindowCloseAll
    // The men turn and lead the way down, and the player and the Musharna follow them two steps behind
    ActorCommandExec 225, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_3
    ActorCommandExec 226, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_3
    VMSleep 16
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_9
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Player_9
    VMSleep 24
    FadeOutBlackQ
    BGMFadeOut 30
    FadeWait
    ActorCommandWait
    RecruitmentSceneEndState RECRUITMENT_SCENE_WENT_WILLINGLY
    VMJump GauntletAspertiaCity_RecruitmentScene_End

// The refusal: the Musharna backs away behind the player, to (37, 715), between them and the rail, and each man sends
// out a Machamp (227 and 228, created by the script like the scene's other actors), which appear on the player's left
// and right, (36, 716) and (38, 716). The stairs' top is three tiles wide, so the Musharna makes room: everyone stays
// on walkable tiles. The Musharna's tile is in the rectangle of Aspertia's wide view, but the camera follows the
// player's tile alone (FieldCameraArea_Update), so the view stays the field's usual one. The ball's opening sound is
// the one the field's own Poké Ball effects play (SpecialPokemonEvent_Appear), played by SEPlay as any other sound
// effect. The player cries out, looks from one Machamp to the other and jumps, the Musharna cries, and the Machamp
// carry the player and the Musharna off
GauntletAspertiaCity_RecruitmentScene_Refuse:
    // "...That's a shame.{be01}\nI wanted this to be pleasant.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_ThatsAShame, 225, 1, 0
    MessageWindowCloseAll
    // "We weren't really asking.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_NotReallyAsking, 226, 1, 0
    MessageWindowCloseAll
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_3
    ActorCommandWait
    VMSleep 15
    // The first man's Machamp, at the player's left
    SEPlay SEQ_SE_BOWA2
    ActorNew 36, 716, DIR_RIGHT, 227, OBJ_CODE_POKEMON_MACHAMP, MOVE_CODE_NONE
    ActorSetGPosition 227, 36, 9, 716, DIR_RIGHT
    PVPlay SPECIES_MACHAMP, 0
    PVWait
    VMSleep 10
    // The second man's, at the player's right, where the Musharna stood
    SEPlay SEQ_SE_BOWA2
    ActorNew 38, 716, DIR_LEFT, 228, OBJ_CODE_POKEMON_MACHAMP, MOVE_CODE_NONE
    ActorSetGPosition 228, 38, 9, 716, DIR_LEFT
    PVPlay SPECIES_MACHAMP, 0
    PVWait
    // "H-hey! Let go!{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_LetGo, 255, 1, 0
    MessageWindowCloseAll
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_10
    ActorCommandWait
    VMSleep 15
    // The Musharna cries as the Machamp take hold, shown in the box of a cry
    PVPlay SPECIES_MUSHARNA, 0
    // "Musharna: Munnaa..."
    ScreamMessage GauntletAspertiaCity_Text_MusharnaCry, 2
    PVWait
    MessageWaitAdvance
    InfoMessageClose
    // The Machamp carry the player off backwards, the player's feet still, and the Musharna with them, a step behind,
    // down the way the men came, behind the men; the screen and the music fade while they move
    ActorCommandExec 225, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_3
    ActorCommandExec 226, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_3
    ActorCommandExec 227, GauntletAspertiaCity_Movement_RecruitmentScene_Player_9
    ActorCommandExec 228, GauntletAspertiaCity_Movement_RecruitmentScene_Player_9
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_11
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_4
    VMSleep 24
    FadeOutBlackQ
    BGMFadeOut 30
    FadeWait
    ActorCommandWait
    RecruitmentSceneEndState RECRUITMENT_SCENE_TAKEN_BY_FORCE

GauntletAspertiaCity_RecruitmentScene_End:
    RTReserveScript SCRIPT_ID(GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene)
    MapChangeCore ZONE_ASPERTIA_CITY_2, RECRUITMENT_SCENE_BEDROOM_X, 0, RECRUITMENT_SCENE_BEDROOM_Z, RECRUITMENT_SCENE_BEDROOM_DIRECTION
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

    .balign 4, 0
// Hidden behind the door until it opens: the player, and the Musharna with them
GauntletAspertiaCity_Movement_RecruitmentScene_Player_1:
    Move MOVEMENT_SET_HIDDEN_FLAG, 1
    MoveEnd

// Out of the open door and a step aside, to (46, 762), to let the Musharna out
GauntletAspertiaCity_Movement_RecruitmentScene_Player_2:
    Move MOVEMENT_CLEAR_HIDDEN_FLAG, 1
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_LEFT_8F, 1
    MoveEnd

// Out of the door a step after the player, to (47, 762)
GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_1:
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_CLEAR_HIDDEN_FLAG, 1
    Move MOVEMENT_WALK_DOWN_8F, 1
    MoveEnd

// From outside the front door west to the street north, up its middle, x 43, into the middle of the street east, z
// 753, along it to the street north at x 53, up its middle past the crossings to the square at the foot of the
// outlook, and west to the foot of the lower stair, (46, 725), facing it
GauntletAspertiaCity_Movement_RecruitmentScene_Player_3:
    Move MOVEMENT_WALK_LEFT_8F, 3
    Move MOVEMENT_WALK_UP_8F, 9
    Move MOVEMENT_WALK_RIGHT_8F, 10
    Move MOVEMENT_WALK_UP_8F, 28
    Move MOVEMENT_WALK_LEFT_8F, 7
    MoveEnd

// The player's route a step behind, from beside them at (47, 762), to (47, 725)
GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_2:
    Move MOVEMENT_WALK_LEFT_8F, 4
    Move MOVEMENT_WALK_UP_8F, 9
    Move MOVEMENT_WALK_RIGHT_8F, 10
    Move MOVEMENT_WALK_UP_8F, 28
    Move MOVEMENT_WALK_LEFT_8F, 6
    MoveEnd

// West up the lower stair, which is one tile wide, and across the terrace, then north up the upper stairs to the
// rail: the player up their middle, x 37, from the foot of the lower stair, and the Musharna up beside them, x 38, from
// a step behind
GauntletAspertiaCity_Movement_RecruitmentScene_Player_4:
    Move MOVEMENT_WALK_LEFT_8F, 9
    Move MOVEMENT_WALK_UP_8F, 16
    MoveEnd

// From the terrace up the upper stairs to (37, 718) and (38, 718), two tiles below the top of the stairs
GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_1:
    Move MOVEMENT_WALK_UP_8F, 6
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_Player_5:
    Move MOVEMENT_EXCLAMATION_MARK, 1
    MoveEnd

// The player and the Musharna turn and walk back from the rail, side by side, to the top of the upper stairs, (37,
// 716) and (38, 716), the first row out of the camera's wide view, facing the men
GauntletAspertiaCity_Movement_RecruitmentScene_Player_6:
    Move MOVEMENT_FACE_DOWN, 1
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 7
    MoveEnd

// The second man, from (38, 718) a step up to (38, 717), below the Musharna and turned to it
GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_2:
    Move MOVEMENT_WALK_UP_8F, 1
    MoveEnd

// The player looks at the Musharna beside them
GauntletAspertiaCity_Movement_RecruitmentScene_Player_7:
    Move MOVEMENT_FACE_RIGHT, 1
    Move MOVEMENT_WAIT_8F, 1
    MoveEnd

// And back at the men
GauntletAspertiaCity_Movement_RecruitmentScene_Player_8:
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

// Each man turns and goes down the way they came, to the terrace
GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_3:
    Move MOVEMENT_FACE_DOWN, 1
    Move MOVEMENT_WALK_DOWN_8F, 7
    MoveEnd

// Down the way the men came: the player and the Musharna after the men on a yes, each Machamp beside the player on a
// no
GauntletAspertiaCity_Movement_RecruitmentScene_Player_9:
    Move MOVEMENT_WALK_DOWN_8F, 6
    MoveEnd

// The player looks at the Machamp on the left, then at the one on the right, and jumps with fright
GauntletAspertiaCity_Movement_RecruitmentScene_Player_10:
    Move MOVEMENT_FACE_LEFT, 1
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_FACE_RIGHT, 1
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_EXCLAMATION_MARK, 1
    Move MOVEMENT_STAY_JUMP_RIGHT_8F, 1
    MoveEnd

// Carried off backwards, facing the rail, with the walking animation held so that the player's feet don't move. Both
// flags are cleared before the map changes, so the bedroom gets the player as usual
GauntletAspertiaCity_Movement_RecruitmentScene_Player_11:
    Move MOVEMENT_FACE_UP, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_SET_ANIM_PAUSE_FLAG, 1
    Move MOVEMENT_WALK_DOWN_8F, 6
    Move MOVEMENT_CLEAR_ANIM_PAUSE_FLAG, 1
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

// The Musharna flinches back from beside the player, still facing the men, to the tile behind the player, (37, 715),
// by (38, 715)
GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_3:
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_UP_4F, 1
    Move MOVEMENT_WALK_LEFT_4F, 1
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

// Carried off backwards behind the player, from (37, 715) to (37, 721)
GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_4:
    Move MOVEMENT_FACE_UP, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_DOWN_8F, 6
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd
