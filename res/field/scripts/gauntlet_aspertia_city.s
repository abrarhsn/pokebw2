#include "asm/field_script.inc"
#include "asm/gauntlet_recruitment_scene.inc"
#include "constants/directions.h"
#include "constants/move_codes.h"
#include "constants/obj_codes.h"
#include "text/script/gauntlet_aspertia_city.h"

    ScriptEntry GauntletAspertiaCity_Event_RecruitmentScene
    ScriptEntriesEnd

// The Recruitment scene's second part, in the city, which the house's part reserves: the screen is black, the quiet
// track starts with the city (Aspertia's own music while the scene is to be played, gauntlet/gauntlet_music.c), and
// the player stands on the tile of their front door, at (47, 761), hidden until the door opens. The Musharna (224),
// the two men (225, who talks, and 226, who watches the Musharna) and the men's three Krookodile (227 left, 228 right,
// 229 behind) are actors the script creates, so that the zone's events hold none of them and the map change at the
// end leaves none behind; none has a hide flag. The player and the Musharna walk down the middle of the streets to the
// foot of the outlook's lower stair, where the player thinks aloud, and climb side by side to the rail. The men come
// up behind; at the first man's call the player walks back to them, out of the wide view that Aspertia's camera gives
// the rail's top (res/field/cameras/areas/001.json, tiles 32 to 38 by 709 to 715), and the talk happens on the top of
// the upper stairs, with the field's usual camera. The player says no, one of two ways; the Krookodile come up, win a
// rigged battle against the Musharna alone and drag the player and the Musharna to the gate to Route 19. The scene's
// end state, taken by force, and whatever else the scene leaves (asm/gauntlet_recruitment_scene.inc), is written
// before the map changes back, so that the house loads without the scene, and the bedroom's arrival,
// GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene, gives the player control. Every balloon of the talk is at
// the top of the screen (the position 1), clear of the player, the Musharna and the men below them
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
    // The men come up the upper stairs from the terrace, out of view, and stop on them below the top; the quiet track
    // plays on
    ActorNew 37, 724, DIR_UP, 225, OBJ_CODE_CLERK_M_67, MOVE_CODE_NONE
    ActorSetGPosition 225, 37, 5, 724, DIR_UP
    ActorNew 38, 724, DIR_UP, 226, OBJ_CODE_CLERK_M_67, MOVE_CODE_NONE
    ActorSetGPosition 226, 38, 5, 724, DIR_UP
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
    // The player turns and walks back towards the men with the Musharna, out of the wide view, and the men come on
    // screen with the tense track
    BGMPlay RECRUITMENT_SCENE_TENSE_BGM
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
    // "All we ask is that you and your\nMusharna come with us.{be01}\nWill you?", which stays open over the menu
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_ComeWithUs, 225, 1, 0
    // Two ways of saying no, and no yes; B doesn't close the menu (its flags are 0), and both ways go on alike
    ListMenuAnchorTopRight 31, 13, 0, 0, 0x8010
    ListMenuAdd GauntletAspertiaCity_Text_NotGoingAnywhere, 65535, 0
    ListMenuAdd GauntletAspertiaCity_Text_StayAway, 65535, 1
    ListMenuShow
    MessageWindowCloseAll
    // "...That's a shame.{be01}\nI wanted this to be pleasant.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_ThatsAShame, 225, 1, 0
    MessageWindowCloseAll
    // "We weren't really asking.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_NotReallyAsking, 226, 1, 0
    MessageWindowCloseAll
    // The Musharna backs away behind the player, and the men step aside to the stairs' east lane, side by side and
    // facing west, so that the Krookodile have the other two lanes to come up (walls close the stairs' sides)
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_3
    ActorCommandExec 225, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_5
    ActorCommandExec 226, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_4
    ActorCommandWait
    VMSleep 15
    // One Poké Ball sound down the stairs, out of view, and the three Krookodile are out, with one cry
    SEPlay SEQ_SE_BOWA2
    ActorNew 36, 725, DIR_UP, 227, OBJ_CODE_POKEMON_KROOKODILE, MOVE_CODE_NONE
    ActorSetGPosition 227, 36, 5, 725, DIR_UP
    ActorNew 38, 725, DIR_UP, 228, OBJ_CODE_POKEMON_KROOKODILE, MOVE_CODE_NONE
    ActorSetGPosition 228, 38, 5, 725, DIR_UP
    ActorNew 36, 724, DIR_UP, 229, OBJ_CODE_POKEMON_KROOKODILE, MOVE_CODE_NONE
    ActorSetGPosition 229, 36, 5, 724, DIR_UP
    PVPlay SPECIES_KROOKODILE, 0
    PVWait
    // They walk up into view together, past the men, to the player's left and right and behind the Musharna
    ActorCommandExec 227, GauntletAspertiaCity_Movement_RecruitmentScene_Krookodile_Left
    ActorCommandExec 228, GauntletAspertiaCity_Movement_RecruitmentScene_Krookodile_Right
    ActorCommandExec 229, GauntletAspertiaCity_Movement_RecruitmentScene_Krookodile_Back
    ActorCommandWait
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_10
    ActorCommandWait
    VMSleep 15
    // The rigged battle: the Musharna alone (Gauntlet's C gives this trainer's battle a party of just the Musharna and
    // keeps it from being copied back, gauntlet/gauntlet_battle.c) against the stranger's three Krookodile in turn:
    // a single battle (the trainer's data's battle_style), since the battle's triple screens assume three Pokémon on
    // the player's side. The flag 1 loses without whiting out or losing money, and the script goes on whatever the
    // result
    CallTrainerBattle TRAINER_GAUNTLET_RECRUITMENT_SCENE_STRANGER, 0, 1
    CallTrainerBattleEnd
    // "H-hey! Let go!{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_LetGo, 255, 1, 0
    MessageWindowCloseAll
    VMSleep 15
    // The Musharna cries as the Krookodile take hold, shown in the box of a cry
    PVPlay SPECIES_MUSHARNA, 0
    // "Musharna: Munnaa..."
    ScreamMessage GauntletAspertiaCity_Text_MusharnaCry, 2
    PVWait
    MessageWaitAdvance
    InfoMessageClose
    // The drag to the gate to Route 19, the men leading: down the stairs with a Krookodile at each side of the
    // player, single file along the one-tile row of the terrace and the lower stair, the left Krookodile behind the
    // player and the back one pushing the Musharna, and up to the gate's door with a Krookodile at each side again.
    // The player and the Musharna are dragged, facing back the way they came. Every actor moves a tile each 8 frames,
    // so the file keeps its spacing; the screen is black as the first man reaches the door, 37 tiles on
    ActorCommandExec 225, GauntletAspertiaCity_Movement_RecruitmentScene_DragClerkM67_First
    ActorCommandExec 226, GauntletAspertiaCity_Movement_RecruitmentScene_DragClerkM67_Second
    ActorCommandExec 228, GauntletAspertiaCity_Movement_RecruitmentScene_DragKrookodile_Right
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_DragPlayer
    ActorCommandExec 227, GauntletAspertiaCity_Movement_RecruitmentScene_DragKrookodile_Left
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_DragMusharna
    ActorCommandExec 229, GauntletAspertiaCity_Movement_RecruitmentScene_DragKrookodile_Back
    VMSleep 270
    FadeOutBlackQ
    BGMFadeOut 30
    FadeWait
    ActorCommandWait
    RecruitmentSceneEndState RECRUITMENT_SCENE_TAKEN_BY_FORCE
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

// The men step aside, side by side on the stairs' east lane, facing west: the second man from (38, 717) down to
// (38, 718), once the first has stepped from (37, 718) down and right to (38, 719)
GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_4:
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_FACE_LEFT, 1
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_5:
    Move MOVEMENT_WALK_DOWN_8F, 1
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_FACE_LEFT, 1
    MoveEnd

// The player looks at the Krookodile on the left, then at the one on the right, and jumps with fright
GauntletAspertiaCity_Movement_RecruitmentScene_Player_10:
    Move MOVEMENT_FACE_LEFT, 1
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_FACE_RIGHT, 1
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_EXCLAMATION_MARK, 1
    Move MOVEMENT_STAY_JUMP_RIGHT_8F, 1
    MoveEnd

// The Musharna flinches back from beside the player, still facing the men, to the tile behind the player, (37, 715),
// by (38, 715)
GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_3:
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_UP_4F, 1
    Move MOVEMENT_WALK_LEFT_4F, 1
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

// The Krookodile come up the stairs from the terrace: the left one up x 36 from (36, 725) to the player's left,
// (36, 716); the right one from (38, 725) up x 37, past the men on x 38, and round to the player's right, (38, 716);
// the back one up x 36 from (36, 724), a tile ahead of the left one, and round behind the Musharna to (37, 714). Each
// turns to the player
GauntletAspertiaCity_Movement_RecruitmentScene_Krookodile_Left:
    Move MOVEMENT_WALK_UP_8F, 9
    Move MOVEMENT_FACE_RIGHT, 1
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_Krookodile_Right:
    Move MOVEMENT_WALK_LEFT_8F, 1
    Move MOVEMENT_WALK_UP_8F, 8
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_WALK_UP_8F, 1
    Move MOVEMENT_FACE_LEFT, 1
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_Krookodile_Back:
    Move MOVEMENT_WALK_UP_8F, 10
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

// The drag, each actor's path along the same route: the first man from (38, 719) and the second from (38, 718) down
// the stairs, east along z 725 and up x 53, to the gate's door at (53, 711) and behind him
GauntletAspertiaCity_Movement_RecruitmentScene_DragClerkM67_First:
    Move MOVEMENT_WALK_DOWN_8F, 6
    Move MOVEMENT_WALK_RIGHT_8F, 15
    Move MOVEMENT_WALK_UP_8F, 14
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_DragClerkM67_Second:
    Move MOVEMENT_WALK_DOWN_8F, 7
    Move MOVEMENT_WALK_RIGHT_8F, 15
    Move MOVEMENT_WALK_UP_8F, 13
    MoveEnd

// The right Krookodile down x 38 beside the player, into the file ahead of them along z 725, and up x 54 beside them,
// from (38, 716) to (54, 714)
GauntletAspertiaCity_Movement_RecruitmentScene_DragKrookodile_Right:
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 9
    Move MOVEMENT_WALK_RIGHT_8F, 16
    Move MOVEMENT_WALK_UP_8F, 11
    MoveEnd

// The player, dragged without stepping and facing back the way they came, from (37, 716) to (53, 714). Both flags are
// cleared before the map changes, so the bedroom gets the player as usual
GauntletAspertiaCity_Movement_RecruitmentScene_DragPlayer:
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_SET_ANIM_PAUSE_FLAG, 1
    Move MOVEMENT_FACE_UP, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_DOWN_8F, 9
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_FACE_LEFT, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_RIGHT_8F, 16
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_FACE_DOWN, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_UP_8F, 11
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_CLEAR_ANIM_PAUSE_FLAG, 1
    MoveEnd

// The left Krookodile down x 36 beside the player, into the file behind them along z 725, and up x 52 beside them,
// from (36, 716) to (52, 714)
GauntletAspertiaCity_Movement_RecruitmentScene_DragKrookodile_Left:
    Move MOVEMENT_WAIT_8F, 1
    Move MOVEMENT_WALK_DOWN_8F, 9
    Move MOVEMENT_WALK_RIGHT_8F, 16
    Move MOVEMENT_WALK_UP_8F, 11
    MoveEnd

// The Musharna, dragged as the player is, from (37, 715) to (53, 716)
GauntletAspertiaCity_Movement_RecruitmentScene_DragMusharna:
    Move MOVEMENT_WAIT_8F, 2
    Move MOVEMENT_SET_ANIM_PAUSE_FLAG, 1
    Move MOVEMENT_FACE_UP, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_DOWN_8F, 10
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_FACE_LEFT, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_RIGHT_8F, 16
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_FACE_DOWN, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_UP_8F, 9
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_CLEAR_ANIM_PAUSE_FLAG, 1
    MoveEnd

// The back Krookodile pushing the Musharna, a tile behind it, from (37, 714) to (53, 717)
GauntletAspertiaCity_Movement_RecruitmentScene_DragKrookodile_Back:
    Move MOVEMENT_WAIT_8F, 2
    Move MOVEMENT_WALK_DOWN_8F, 11
    Move MOVEMENT_WALK_RIGHT_8F, 16
    Move MOVEMENT_WALK_UP_8F, 8
    MoveEnd
