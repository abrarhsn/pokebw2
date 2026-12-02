#ifndef POKEBW2_GAUNTLET_GAUNTLET_MUSIC_H
#define POKEBW2_GAUNTLET_GAUNTLET_MUSIC_H

#include "types.h"
#include "system/game/game_event_work.h"

// The music that Gauntlet's scenes give a zone in place of its own (gauntlet_music.c)

// Whether a scene gives the zone its music, and which, in bgm: Aspertia City has the Recruitment scene's quiet track
// while the scene is to be played, and the lab of the Briefing scene silence while that scene is to be played
BOOL GauntletMusic_ZoneBGM(EventWork *eventWork, s32 zoneId, u32 *bgm);

#endif // POKEBW2_GAUNTLET_GAUNTLET_MUSIC_H
