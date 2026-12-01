# 07: Night while the scene plays

**What to build:** The Recruitment scene plays at night whatever the console's clock says. From the first fade-in on
the bedroom to the fade to black at the outlook, the field is lit as at night, in the house as far as its lighting
shows the time of day and in the city. When the player fades back in to the bedroom afterwards, the time of day
follows the clock again, as it does everywhere else in the game.

Night is forced only while the scene's state is "to be played". The field reads the time of day for its lighting
when a zone loads and on every frame, and for the lens flare when a zone loads; at each, a thin hook marked as
Gauntlet's asks a function in Gauntlet's own C, which answers with a fixed hour that is night in every season. The
console's clock, the save's adventure time and the season are untouched, and nothing else that reads the period of
the day changes. Because the scene's state is written before the last map change, the bedroom loads on the real
clock.

The spec has the decision (`.scratch/recruitment-scene/spec.md`, Night). Its notes list two things nobody has
checked, which this ticket finds out and reports to the user, who decides what to do about either: whether the
house's interior lighting changes with the time of day at all, and whether anything outdoors other than the lighting
and the lens flare shows the time of day (the sky, lit windows).

**Blocked by:** 02.

**Status:** ready-for-agent

- [x] With the console's clock at midday, the city is lit as at night for the whole of the scene's city part.
- [x] The house is lit as at night during the scene, or the ticket's notes say that its lighting has no night.
- [x] After the scene the bedroom and every zone entered from it are lit by the real clock.
- [x] A ROM built with the designer's switch is never forced to night.
- [x] The season, the console's clock and the save's adventure time are what they would have been.
- [x] Gauntlet's C is in its own file, each hook in the game's code is one line marked as Gauntlet's, and the changed
      C passes the style check and clang-format.
- [x] The ticket's notes say what else, if anything, shows the time of day outdoors.
- [x] The branch builds with no compiler warnings.

**For the user to confirm in the emulator**, with the console's clock set to midday:

- [ ] From a new game, the city is at night during the walk.
- [ ] The house during the scene: night, or acceptable as it is.
- [ ] After the scene, walking outside shows midday.

## Comments

### 2026-12-01, the implementer of ticket 07

Built on branch `rs-07`:

- **Gauntlet's night**, `src/gauntlet/gauntlet_night.c` (header `include/gauntlet/gauntlet_night.h`, linked in ov036
  beside the field's map code). It reads the scene's work from the save (`getConstDataBlock(SaveControl_GetInstance())`,
  the same event work as the game data's) and, while it is `RECRUITMENT_SCENE_TO_BE_PLAYED`, answers 23:00 for what the
  field read from the clock; otherwise it gives back the clock's value. It writes nothing, so the clock, the adventure
  time and the season are what they would have been.
- **The hour, 23:00:** it is `DAY_PERIOD_NIGHT` in all four seasons of `game_rtc.c`'s table, and in every light file of
  the house and the city it picks the setting that holds at midnight, the full night. An earlier hour misses: 20:00 is
  still evening in summer.
- **The hooks**, each a `// Gauntlet:` line that wraps the original read, so it stays visible: `field/map/map.c`,
  `FieldRoutine_MapLoad`'s `MAP_LOAD_ACTORS` step (the lights when a zone loads, and the lens flare's period;
  clang-format puts that call over three lines, but the change is one argument) and `FieldG3D_Update` (the lights on
  every frame); `field/map/map_build_model.c`, `FieldPropRTCState_Update` (the props' time-of-day animations, at a
  zone's load and every frame). `Field_GetDayPeriod` itself is untouched, so Castelia's rush, encounters, evolutions and
  the scripts' day-period command still read the clock.
- **Why the props too:** Aspertia's prop bundle has one prop with time-of-day animations, `c12_sky` (resource 443),
  Aspertia's sky, which has a morning, day, evening and night animation picked by `GetRealTimeDayPeriod`. Unhooked, the
  city would be lit at night under a midday sky. It is the same kind of read and its hook is one line, as the ticket's
  coordinator allowed.
- **The test**, `tools/gauntlet/test_recruitment_night.py`: the hour, read from the C, is night in every season by
  `game_rtc.c`'s table, and on the built light archive it lights the house (lights 132) and the city in each season (140
  to 143) as the file's midnight setting does. Setting the hour to 20 fails it in five places. When night is forced
  can't be run on the host; it is the comparison above, and `test_recruitment_scene` already follows the work from "to
  be played" at the new game's setup to the end state that the city's part expands.
- **Checked:** `ninja` builds with the stage and reachability checks passing; `compile_all.py --version b2_us` compiles
  1795 of 1795 with no warnings; the style check and clang-format pass on the four changed C files; all 119 tests of
  `tools/gauntlet` pass, 4 skipped (the designer's switch's, which run only on its build). Merged `gauntlet` at
  66a8dc91ef (ticket 03); the conflict was in `docs/scripts.md`, both paragraphs kept.

What night looks like, from the code and data:

- **The house** has a night, but only a slight one. Of the three lights its file (132) turns on, two and every material
  color stay the same all day; the third goes from pale sky blue by day (17/29/31) and warm orange in the evening
  (31/24/15) to dark blue at night (8/9/19). The background stays black and there is no fog. How much it shows depends
  on which of the house's surfaces take that light, which only the emulator shows. The house's props have no time-of-day
  animation. If it is too faint, the dialogue carries the night, or a light file of Gauntlet's own for the house could
  be added later (the user's decision).
- **The city** is fully night: all four lights, the fog's color and the background color (8/3/18, dark blue) change, the
  sky prop plays its night animation, and the lens flare takes the night's set (for Aspertia it likely has none at
  night).
- **Nothing else outdoors reads the clock** for what it shows. The terrain's texture and SRT animations
  (`map_ground_anim.c`) step by frames and don't read it, and Aspertia's houses have no lit windows (no other prop of
  its bundle changes with the time of day). Other readers of the time of day are gameplay or other places (encounters,
  evolutions, Castelia's rush, Nuvema's gimmick, the scripts' day-period command, the battle's lighting) and are
  untouched; the scene has no battle.
- **For tickets 05 and 06:** the lighting and the sky follow the work every frame, so the city's part must expand
  `RecruitmentSceneEndState` only after the fade to black, as the skeleton does. Written while the city can be seen, the
  city would turn to day in front of the player. `docs/scripts.md` says so.

For the user to look at in the emulator, with the console's clock at midday: the city at night during the walk, with the
sky at night too; whether the house's night is enough; and walking outside after the scene shows midday.
