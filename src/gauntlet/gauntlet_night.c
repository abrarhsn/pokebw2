// The Recruitment scene and the Briefing scene play at night whatever the console's clock says. While either scene's
// saved work says it is to be played, from the new game's first field to the lab's last fade to white, the field shows
// a fixed hour instead of the clock's: its lighting (the lights, the fog and the background color), the lens flare and
// the props that change with the time of day, such as Aspertia City's sky. The Recruitment scene sets the Briefing
// scene to be played as it writes its outcome, on its black screen, and the Briefing scene sets itself played on its
// white one, before its map change, so the bedroom it ends in loads on the clock. The clock, the save's adventure time
// and the season are untouched, and everything else that reads the time of day (encounters, evolutions, scripts) still
// reads the clock.

#include "types.h"
#include "constants/gauntlet_briefing_scene.h"
#include "constants/gauntlet_recruitment_scene.h"
#include "constants/vars.h"
#include "gauntlet/gauntlet_night.h"
#include "system/game/game_event_work.h"
#include "system/game/game_rtc.h"
#include "system/save_data/save_data_save_control.h"

// 23:00, which is night in every season, and which lights the house, the city and the lab as at midnight in every
// season
// (tools/gauntlet/test_recruitment_night.py checks both)
#define NIGHT_HOUR 23
#define SECONDS_PER_HOUR 3600

static BOOL GauntletNight_IsForced(void) {
    EventWork *eventWork = getConstDataBlock(SaveControl_GetInstance());

    return *EventWork_GetWorkPtr(eventWork, EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE) == RECRUITMENT_SCENE_TO_BE_PLAYED ||
           *EventWork_GetWorkPtr(eventWork, EVENT_WORK_GAUNTLET_BRIEFING_SCENE) == BRIEFING_SCENE_TO_BE_PLAYED;
}

int GauntletNight_DaySeconds(int clockSeconds) {
    if (GauntletNight_IsForced()) {
        return NIGHT_HOUR * SECONDS_PER_HOUR;
    }
    return clockSeconds;
}

u16 GauntletNight_DayPeriod(int season, u16 clockPeriod) {
    if (GauntletNight_IsForced()) {
        return GetDayPeriod(season, NIGHT_HOUR);
    }
    return clockPeriod;
}
