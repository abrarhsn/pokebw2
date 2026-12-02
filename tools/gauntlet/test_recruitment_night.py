"""The Recruitment scene's night: the hour that Gauntlet's C (src/gauntlet/gauntlet_night.c) gives the field while the
scene is to be played is night in every season, by the game's own table of the periods of the day, and lights the
scene's zones, the player's house and Aspertia City, as they are lit at midnight, by the built light files. The light
part needs a build (`ninja`) and skips without one.

    .venv/bin/python -m unittest tools.gauntlet.test_recruitment_night

When the night is forced is the C's to decide, from the scene's saved work, which the Recruitment scene's own test
(test_recruitment_scene) follows from the new game's setup to the outcome that the city's part writes.
"""
import json
import re
import shutil
import struct
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.data.narc import read_narc

ROOT = Path(__file__).resolve().parents[2]
NIGHT_C = ROOT / "src/gauntlet/gauntlet_night.c"
GAME_RTC = ROOT / "src/system/game/game_rtc.c"
AREAS = ROOT / "res/field/areas"
LIGHTS = ROOT / "build/b2_us/files/a/0/6/0"

SEASONS = ("spring", "summer", "autumn", "winter")
PERIODS = ("DAY_PERIOD_MORNING", "DAY_PERIOD_DAY", "DAY_PERIOD_EVENING", "DAY_PERIOD_NIGHT", "DAY_PERIOD_MIDNIGHT")
NIGHT = PERIODS.index("DAY_PERIOD_NIGHT")
MIDNIGHT = PERIODS.index("DAY_PERIOD_MIDNIGHT")
# The area files of the scene's zones in each season: the house has no seasons, the city one area for each
HOUSE_AREAS = {season: "aspertia_city_2" for season in SEASONS}
# The Briefing scene's zone, the old lab's upper floor in Striaton City, which has no seasons either
LAB_AREAS = {season: "striaton_city_4" for season in SEASONS}
CITY_AREAS = {"spring": "aspertia_city", "summer": "aspertia_city_summer", "autumn": "aspertia_city_autumn",
              "winter": "aspertia_city_winter"}
# A light file's setting (FieldLightEntry, field/weather/weather_light.c): the period and minutes that it ends at,
# then the lights and materials that it sets
ENTRY_SIZE = 0x34
ENTRY_SETUP = 4


def night_hour() -> int:
    match = re.search(r"^#define NIGHT_HOUR (\d+)$", NIGHT_C.read_text(), re.MULTILINE)
    if match is None:
        raise AssertionError(f"{NIGHT_C.relative_to(ROOT)} defines no NIGHT_HOUR")
    return int(match.group(1))


def table(name: str) -> str:
    match = re.search(rf"{name}\[SEASON_COUNT\]\[\w+\] = \{{(.*?)\n\}};", GAME_RTC.read_text(), re.DOTALL)
    if match is None:
        raise AssertionError(f"game_rtc.c has no table {name}")
    return match.group(1)


def day_periods() -> list[list[int]]:
    """game_rtc.c's period of each hour, by season"""
    periods = [PERIODS.index(token) for token in re.findall(r"DAY_PERIOD_\w+", table("sDayPart"))]
    return [periods[season * 24:(season + 1) * 24] for season in range(len(SEASONS))]


def light_change_hours() -> list[list[int]]:
    """game_rtc.c's hour each period starts at, by season"""
    hours = [int(number) for number in re.findall(r"\d+", table("LIGHT_CHANGE_HOURS"))]
    return [hours[season * len(PERIODS):(season + 1) * len(PERIODS)] for season in range(len(SEASONS))]


def setup_at(lights: bytes, season: int, seconds: int) -> bytes:
    """The setting that a light file holds at the seconds into the day, as the field picks it when a zone loads"""
    entries = [lights[i:i + ENTRY_SIZE] for i in range(0, len(lights), ENTRY_SIZE)]
    previous = 0
    for entry in entries:
        period, minute = struct.unpack_from("<Hh", entry)
        end = light_change_hours()[season][period] * 3600 + minute * 60
        if previous <= seconds < end:
            return entry[ENTRY_SETUP:]
        previous = end
    return entries[0][ENTRY_SETUP:]


class NightHour(unittest.TestCase):
    def test_the_hour_is_night_in_every_season(self):
        hour = night_hour()
        for season, periods in zip(SEASONS, day_periods()):
            with self.subTest(season=season):
                self.assertEqual(periods[hour], NIGHT)


@unittest.skipUnless(LIGHTS.exists(), "needs a build of the Black 2 ROM")
class NightLights(unittest.TestCase):
    def test_the_scene_is_lit_as_at_midnight(self):
        archive = read_narc(LIGHTS.read_bytes())
        seconds = night_hour() * 3600
        for zone, areas in (("house", HOUSE_AREAS), ("city", CITY_AREAS), ("lab", LAB_AREAS)):
            for index, season in enumerate(SEASONS):
                with self.subTest(zone=zone, season=season):
                    area = json.loads((AREAS / f"{areas[season]}.json").read_text())
                    lights = archive[area["lights"]]
                    midnight = next(lights[i + ENTRY_SETUP:i + ENTRY_SIZE] for i in range(0, len(lights), ENTRY_SIZE)
                                    if struct.unpack_from("<H", lights, i)[0] == MIDNIGHT)
                    self.assertEqual(setup_at(lights, index, seconds), midnight)


# Prints, for each line of input `recruitment briefing`, the seconds into the day that the field shows at noon with the
# two scenes' works so
NIGHT_DRIVER = r"""
#include <stdio.h>
#include "constants/vars.h"
#include "gauntlet/gauntlet_night.h"
#include "system/game/game_event_work.h"
#include "system/game/game_rtc.h"
#include "system/save_data/save_data_save_control.h"

static u16 works[0x10000];

u16 *EventWork_GetWorkPtr(EventWork *eventWork, u16 work) {
    (void)eventWork;
    return &works[work];
}

SaveControl *SaveControl_GetInstance(void) {
    return NULL;
}

EventWork *getConstDataBlock(SaveControl *save) {
    (void)save;
    return NULL;
}

u16 GetDayPeriod(int season, u32 hour) {
    (void)season;
    return (u16)hour;
}

int main(void) {
    int recruitment, briefing;

    while (scanf("%d %d", &recruitment, &briefing) == 2) {
        works[EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE] = recruitment;
        works[EVENT_WORK_GAUNTLET_BRIEFING_SCENE] = briefing;
        printf("%d\n", GauntletNight_DaySeconds(12 * 3600));
    }
    return 0;
}
"""
GENERATED = ROOT / "build/include/generated"
SCENE_HEADERS = {"recruitment": ROOT / "include/constants/gauntlet_recruitment_scene.h",
                 "briefing": ROOT / "include/constants/gauntlet_briefing_scene.h"}


def scene_states(scene: str) -> dict[str, int]:
    prefix = f"{scene.upper()}_SCENE_"
    return {name: int(number) for name, number in
            re.findall(rf"^#define {prefix}(\w+) (\d+)$", SCENE_HEADERS[scene].read_text(), re.MULTILINE)}


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "constants/vars.h").exists(), "needs the generated headers of a build")
class WhenTheNightIsForced(unittest.TestCase):
    """Gauntlet's C, compiled for this computer with clang and asked with the saved works stubbed: the night holds
    while either scene is to be played, and the clock rules otherwise"""

    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory()
        build = Path(cls.directory.name)
        (build / "driver.c").write_text(NIGHT_DRIVER)
        cls.program = build / "driver"
        includes = [arg for d in ("include", "lib/nitro/include", "lib/nnsys/include", GENERATED)
                    for arg in ("-iquote", ROOT / d)]
        result = subprocess.run(["clang", "-std=c99", "-Wno-macro-redefined", *includes, "-o", cls.program,
                                 build / "driver.c", NIGHT_C], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"compiling the night failed:\n{result.stderr}")

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def test_the_night_holds_while_either_scene_is_to_be_played(self):
        recruitment, briefing = scene_states("recruitment"), scene_states("briefing")
        cases = [(r, b) for r in recruitment.values() for b in briefing.values()]
        lines = "".join(f"{r} {b}\n" for r, b in cases)
        result = subprocess.run([str(self.program)], input=lines, capture_output=True, text=True, check=True)
        for (r, b), seconds in zip(cases, map(int, result.stdout.split())):
            with self.subTest(recruitment=r, briefing=b):
                forced = r == recruitment["TO_BE_PLAYED"] or b == briefing["TO_BE_PLAYED"]
                self.assertEqual(seconds, night_hour() * 3600 if forced else 12 * 3600)


if __name__ == "__main__":
    unittest.main()
