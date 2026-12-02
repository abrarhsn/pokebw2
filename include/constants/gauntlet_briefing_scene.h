#ifndef POKEBW2_CONSTANTS_GAUNTLET_BRIEFING_SCENE_H
#define POKEBW2_CONSTANTS_GAUNTLET_BRIEFING_SCENE_H

#include "constants/directions.h"
#include "constants/obj_codes.h"
#include "constants/sound.h"

// The Briefing scene's state, Gauntlet's, the value of EVENT_WORK_GAUNTLET_BRIEFING_SCENE: for its scripts
// (res/field/scripts/gauntlet_striaton_city_4.s, the Recruitment scene's end in gauntlet_aspertia_city.s) and
// Gauntlet's C. A new game leaves it not in play, and so does a save from before the scene existed; the Recruitment
// scene's end sets it to be played on its black screen, and the Briefing scene's end sets it played on its white one.
// The scene is the lab's reserved arrival, which only the Recruitment scene's end reserves, so no state of this work
// starts it
#define BRIEFING_SCENE_NOT_IN_PLAY 0
#define BRIEFING_SCENE_TO_BE_PLAYED 1
#define BRIEFING_SCENE_PLAYED 2

// Where the player arrives in the lab's upper floor (ZONE_STRIATON_CITY_4), beside the stairs at (10, 2) and facing
// into the room. The scene then puts the player out of view on the stairs, on the black screen, to come up them
// behind the first man
#define BRIEFING_SCENE_LAB_X 11
#define BRIEFING_SCENE_LAB_Z 2
#define BRIEFING_SCENE_LAB_DIRECTION DIR_DOWN

// Fennel's sprite: the female scientist's, which vanilla itself shows as Fennel, until one is drawn for her
#define BRIEFING_SCENE_FENNEL_OBJ_CODE OBJ_CODE_SCIENTIST_F_46

// The lab's music while the scene is to be played (gauntlet/gauntlet_music.c), which the map change into the lab plays
// in place of the town's theme: the arrival and the apology are in silence
#define BRIEFING_SCENE_LAB_BGM SEQ_BGM_SILENCE_FIELD

// The scene's music after the apology, each piece a provisional pick for the designer to judge by ear: the
// explanation's from line 18 (vanilla's N in his castle; the alternative is SEQ_BGM_E_CHAMPION, Alder's own theme),
// the silence that cuts it dead at line 41 over a fade of no frames, and the agreement's and the dive's from line 53
// (vanilla's Dreamyard), which fades out with the white over BRIEFING_SCENE_DIVE_BGM_FADE_FRAMES
#define BRIEFING_SCENE_EXPLANATION_BGM SEQ_BGM_E_N_SWAN
#define BRIEFING_SCENE_SLIP_BGM SEQ_BGM_SILENCE_FIELD
#define BRIEFING_SCENE_SLIP_FADE_FRAMES 0
#define BRIEFING_SCENE_DIVE_BGM SEQ_BGM_D_01
#define BRIEFING_SCENE_DIVE_BGM_FADE_FRAMES 150

// The one shake of the camera as the machine starts, after the Musharna's last cry, tuned by eye: the camera moves
// up and down by BRIEFING_SCENE_SHAKE_STRENGTH, the smallest of vanilla's shakes (the wall that slides in the Abyssal
// Ruins), over BRIEFING_SCENE_SHAKE_STEPS swings of BRIEFING_SCENE_SHAKE_PERIOD frames each. The decay is the Abyssal
// Ruins' own: once BRIEFING_SCENE_SHAKE_DECAY_START swings are done, every BRIEFING_SCENE_SHAKE_DECAY_INTERVAL frames
// it takes BRIEFING_SCENE_SHAKE_DECAY_X off the sideways amplitude and nothing off the other
// (field/field_task_manager.c). The sideways amplitude starts at 0, but the engine raises a decayed amplitude to 1,
// so the camera also moves sideways by 1 after the first decay
#define BRIEFING_SCENE_SHAKE_STRENGTH 1
#define BRIEFING_SCENE_SHAKE_PERIOD 3
#define BRIEFING_SCENE_SHAKE_STEPS 6
#define BRIEFING_SCENE_SHAKE_DECAY_X 1
#define BRIEFING_SCENE_SHAKE_DECAY_START 1
#define BRIEFING_SCENE_SHAKE_DECAY_INTERVAL 5

// The screens FadeEx fades, and to which colour: the values of FADE_ENGINE_A_BLACK, FADE_ENGINE_B_BLACK,
// FADE_ENGINE_A_WHITE and FADE_ENGINE_B_WHITE (gfl/graphics/graphics_fade.h), repeated here because that header
// declares C and a script cannot include it. The main screen is engine A, the sub screen engine B
#define BRIEFING_SCENE_FADE_MAIN_BLACK 0x1
#define BRIEFING_SCENE_FADE_SUB_BLACK 0x2
#define BRIEFING_SCENE_FADE_MAIN_WHITE 0x4
#define BRIEFING_SCENE_FADE_SUB_WHITE 0x8
#define BRIEFING_SCENE_FADE_BOTH_WHITE (BRIEFING_SCENE_FADE_MAIN_WHITE | BRIEFING_SCENE_FADE_SUB_WHITE)

// The slow fade to white that ends the scene, on both screens, waiting this many frames between its 16 steps, where
// the field's own fade to white waits 4
#define BRIEFING_SCENE_DIVE_FADE_SLOWNESS 10

#endif // POKEBW2_CONSTANTS_GAUNTLET_BRIEFING_SCENE_H
