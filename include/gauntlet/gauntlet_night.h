#ifndef POKEBW2_GAUNTLET_GAUNTLET_NIGHT_H
#define POKEBW2_GAUNTLET_GAUNTLET_NIGHT_H

#include "types.h"

// The time of day that the field shows (gauntlet_night.c): night while the Recruitment scene or the Briefing scene is
// to be played, and the console's clock otherwise. Each takes what the field read from the clock and gives what it
// shows instead

// The seconds into the day that the field's lighting follows, when a zone loads and on every frame
int GauntletNight_DaySeconds(int clockSeconds);

// The period of the day that the lens flare and the props' time-of-day animations follow, in the season
u16 GauntletNight_DayPeriod(int season, u16 clockPeriod);

#endif // POKEBW2_GAUNTLET_GAUNTLET_NIGHT_H
