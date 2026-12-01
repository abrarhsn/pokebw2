// The music that Gauntlet's scenes give a zone in place of its own, which a map change plays as it would the zone's.
// The Recruitment scene's house plays its own theme throughout, and while the scene is to be played Aspertia City's
// music is the scene's quiet track, so the map change out of the house starts the track as the player steps outside.
// The city's part of the scene then plays the men's music over it. The scene writes its outcome before its last map
// change, so the city has its own music again afterwards. Asked by a `// Gauntlet:` hook in GetZoneBGMOverrideID
// (system/sound/sound_field_sound.c), which every choice of a zone's music goes through.

#include "types.h"
#include "constants/gauntlet_recruitment_scene.h"
#include "constants/vars.h"
#include "constants/zones.h"
#include "gauntlet/gauntlet_music.h"
#include "system/game/game_event_work.h"

BOOL GauntletMusic_ZoneBGM(EventWork *eventWork, s32 zoneId, u32 *bgm) {
    if (zoneId == ZONE_ASPERTIA_CITY &&
        *EventWork_GetWorkPtr(eventWork, EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE) == RECRUITMENT_SCENE_TO_BE_PLAYED) {
        *bgm = RECRUITMENT_SCENE_QUIET_BGM;
        return TRUE;
    }
    return FALSE;
}
