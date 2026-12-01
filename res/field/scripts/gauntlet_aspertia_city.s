#include "asm/field_script.inc"
#include "asm/gauntlet_recruitment_scene.inc"
#include "constants/directions.h"
#include "constants/move_codes.h"
#include "constants/obj_codes.h"
#include "text/script/gauntlet_aspertia_city.h"

    ScriptEntry GauntletAspertiaCity_Event_RecruitmentScene
    ScriptEntriesEnd

// The Recruitment scene's second part, in the city, which the house's part reserves: the screen is black, and the
// player stands outside their front door, at (47, 762). The Musharna (224) and the two men (225, who talks, and 226,
// who watches the Musharna) are actors the script creates, so that the zone's events hold none of them and the map
// change at the end leaves none behind; none has a hide flag. The player and the Musharna walk to the outlook's rail,
// the Musharna a step behind, and the men come up the same way and ask the player to come with them. The answer is
// the outcome. The scene's end state, the outcome and whatever else the scene leaves
// (asm/gauntlet_recruitment_scene.inc), is written before the map changes back, so that the house loads without the
// scene, and the bedroom's arrival,
// GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene, gives the player control
GauntletAspertiaCity_Event_RecruitmentScene:
    ActorsPauseAll
    ActorNew 48, 762, DIR_DOWN, 224, OBJ_CODE_MUSHARNA, MOVE_CODE_NONE
    ActorSetGPosition 224, 48, 1, 762, DIR_DOWN
    // The walk's music, one of the spec's quiet candidates
    BGMPlay SEQ_BGM_E_EMOTION
    FadeInBlackQ
    FadeWait
    VMSleep 30
    // Up through the city, the lower stair and the upper stairs to the rail: 80 tiles
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_1
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_1
    ActorCommandWait
    VMSleep 90
    // The men come up the upper stairs from the terrace, out of view, and stop two tiles behind the player
    ActorNew 36, 723, DIR_UP, 225, OBJ_CODE_CLERK_M_67, MOVE_CODE_NONE
    ActorSetGPosition 225, 36, 5, 723, DIR_UP
    ActorNew 37, 723, DIR_UP, 226, OBJ_CODE_CLERK_M_67, MOVE_CODE_NONE
    ActorSetGPosition 226, 37, 5, 723, DIR_UP
    // The men's music, one of the spec's tense candidates
    BGMPlay SEQ_BGM_DARK_TRINITY
    ActorCommandExec 225, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_1
    ActorCommandExec 226, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_1
    ActorCommandWait
    VMSleep 15
    // "Quite a view.{be01}\nHard to enjoy with so much\non your mind, I'd imagine.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_QuiteAView, 225, 0, 0
    MessageWindowCloseAll
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_2
    ActorCommandWait
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_3
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_2
    ActorCommandWait
    WordSetPlayerName 0
    // "{0100:0}, isn't it?\nDon't be alarmed.{be01}\nWe've been hoping to meet you.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_HopingToMeetYou, 225, 0, 0
    MessageWindowCloseAll
    // "That's the one.\nLook at the mist coming off it.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_ThatsTheOne, 226, 0, 0
    MessageWindowCloseAll
    // "Your Musharna is remarkable.{be01}\nIt can do something no other\nMusharna can.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_MusharnaIsRemarkable, 225, 0, 0
    MessageWindowCloseAll
    // "We represent people who need\nexactly that,{be01}\nand who pay for what they need.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_PeopleWhoNeedThat, 225, 0, 0
    MessageWindowCloseAll
    // "We know about the notices.{be01}\nThe end of the month.\nThe house.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_WeKnowAboutTheNotices, 225, 0, 0
    MessageWindowCloseAll
    // "Help us, and your parents'\ndebt disappears.{be01}\nAll of it.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_DebtDisappears, 225, 0, 0
    MessageWindowCloseAll
    // "All we ask is that you and your\nMusharna come with us.{be01}\nWill you?"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_ComeWithUs, 225, 0, 0
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletAspertiaCity_RecruitmentScene_Refuse
    // "A sensible answer.{be01}\nYour parents raised you well.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_SensibleAnswer, 225, 0, 0
    MessageWindowCloseAll
    // "The car is waiting.\nThis way.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_CarIsWaiting, 226, 0, 0
    MessageWindowCloseAll
    // The men turn and lead the way down, and the player and the Musharna follow them two steps behind
    ActorCommandExec 225, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_2
    ActorCommandExec 226, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_2
    VMSleep 16
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_4
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_3
    VMSleep 24
    FadeOutBlackQ
    BGMFadeOut 30
    FadeWait
    ActorCommandWait
    RecruitmentSceneEndState RECRUITMENT_SCENE_WENT_WILLINGLY
    VMJump GauntletAspertiaCity_RecruitmentScene_End

// The refusal: each man sends out a Machamp (227 and 228, created by the script like the scene's other actors), which
// appear on the tiles left and right of the player, (35, 709) and (37, 709). The ball's opening sound is the one the
// field's own Poké Ball effects play (SpecialPokemonEvent_Appear), played by SEPlay as any other sound effect. The
// player looks from one Machamp to the other and jumps, then the Machamp carry the player and the Musharna off
GauntletAspertiaCity_RecruitmentScene_Refuse:
    // "...That's a shame.{be01}\nI wanted this to be pleasant.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_ThatsAShame, 225, 0, 0
    MessageWindowCloseAll
    // "We weren't really asking.{be01}"
    ActorMessage MSGFILE_SCRIPT, GauntletAspertiaCity_Text_NotReallyAsking, 226, 0, 0
    MessageWindowCloseAll
    VMSleep 15
    // The first man's Machamp, at the player's left
    SEPlay SEQ_SE_BOWA2
    ActorNew 35, 709, DIR_RIGHT, 227, OBJ_CODE_POKEMON_MACHAMP, MOVE_CODE_NONE
    PVPlay SPECIES_MACHAMP, 0
    PVWait
    VMSleep 10
    // The second man's, at the player's right
    SEPlay SEQ_SE_BOWA2
    ActorNew 37, 709, DIR_LEFT, 228, OBJ_CODE_POKEMON_MACHAMP, MOVE_CODE_NONE
    PVPlay SPECIES_MACHAMP, 0
    PVWait
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_5
    ActorCommandWait
    VMSleep 15
    // The Machamp carry the player off backwards, the player's feet still, and the Musharna with them, crying, down
    // the way the men came, behind the men; the screen and the music fade while they move
    PVPlay SPECIES_MUSHARNA, 0
    ActorCommandExec 225, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_2
    ActorCommandExec 226, GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_2
    ActorCommandExec 227, GauntletAspertiaCity_Movement_RecruitmentScene_Machamp
    ActorCommandExec 228, GauntletAspertiaCity_Movement_RecruitmentScene_Machamp
    ActorCommandExec 255, GauntletAspertiaCity_Movement_RecruitmentScene_Player_6
    ActorCommandExec 224, GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_4
    VMSleep 24
    FadeOutBlackQ
    BGMFadeOut 30
    FadeWait
    ActorCommandWait
    RecruitmentSceneEndState RECRUITMENT_SCENE_TAKEN_BY_FORCE

GauntletAspertiaCity_RecruitmentScene_End:
    RTReserveScript SCRIPT_ID(GauntletAspertiaCity2_Event_ArriveAfterRecruitmentScene)
    MapChangeCore ZONE_ASPERTIA_CITY_2, 14, 0, 3, DIR_UP
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

    .balign 4, 0
// From the front door west, north past the houses, east and north to the foot of the lower stair, west up it and
// across the terrace, and north up the upper stairs to the rail at (36, 709)
GauntletAspertiaCity_Movement_RecruitmentScene_Player_1:
    Move MOVEMENT_WALK_LEFT_8F, 3
    Move MOVEMENT_WALK_UP_8F, 11
    Move MOVEMENT_WALK_RIGHT_8F, 7
    Move MOVEMENT_WALK_UP_8F, 12
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_WALK_UP_8F, 14
    Move MOVEMENT_WALK_LEFT_8F, 16
    Move MOVEMENT_WALK_UP_8F, 16
    MoveEnd

// The player's route a step behind, from beside them at (48, 762); its last step goes to the player's right, at
// (37, 710), so that the tiles at the player's left and right stay free
GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_1:
    Move MOVEMENT_WALK_LEFT_8F, 4
    Move MOVEMENT_WALK_UP_8F, 11
    Move MOVEMENT_WALK_RIGHT_8F, 7
    Move MOVEMENT_WALK_UP_8F, 12
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_WALK_UP_8F, 14
    Move MOVEMENT_WALK_LEFT_8F, 16
    Move MOVEMENT_WALK_UP_8F, 15
    Move MOVEMENT_WALK_RIGHT_8F, 1
    Move MOVEMENT_FACE_UP, 1
    MoveEnd

// From the terrace up the upper stairs to two tiles behind the player and the Musharna
GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_1:
    Move MOVEMENT_WALK_UP_8F, 11
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_Player_2:
    Move MOVEMENT_EXCLAMATION_MARK, 1
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_Player_3:
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_2:
    Move MOVEMENT_FACE_DOWN, 1
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_ClerkM67_2:
    Move MOVEMENT_FACE_DOWN, 1
    Move MOVEMENT_WALK_DOWN_8F, 8
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_Player_4:
    Move MOVEMENT_WALK_DOWN_8F, 6
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_3:
    Move MOVEMENT_WALK_DOWN_8F, 6
    MoveEnd

// The player looks at the Machamp on the left, then at the one on the right, and jumps with fright
GauntletAspertiaCity_Movement_RecruitmentScene_Player_5:
    Move MOVEMENT_FACE_LEFT, 1
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_FACE_RIGHT, 1
    Move MOVEMENT_WAIT_16F, 1
    Move MOVEMENT_EXCLAMATION_MARK, 1
    Move MOVEMENT_STAY_JUMP_RIGHT_8F, 1
    MoveEnd

// Carried off backwards, facing the rail, with the walking animation held so that the player's feet don't move. Both
// flags are cleared before the map changes, so the bedroom gets the player as usual
GauntletAspertiaCity_Movement_RecruitmentScene_Player_6:
    Move MOVEMENT_FACE_UP, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_SET_ANIM_PAUSE_FLAG, 1
    Move MOVEMENT_WALK_DOWN_8F, 6
    Move MOVEMENT_CLEAR_ANIM_PAUSE_FLAG, 1
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

GauntletAspertiaCity_Movement_RecruitmentScene_Musharna_4:
    Move MOVEMENT_FACE_UP, 1
    Move MOVEMENT_SET_FACE_DIRECTION_LOCK_FLAG, 1
    Move MOVEMENT_WALK_DOWN_8F, 6
    Move MOVEMENT_CLEAR_FACE_DIRECTION_LOCK_FLAG, 1
    MoveEnd

// Each Machamp beside the player, down the way the men came
GauntletAspertiaCity_Movement_RecruitmentScene_Machamp:
    Move MOVEMENT_WALK_DOWN_8F, 6
    MoveEnd
