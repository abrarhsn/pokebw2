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

- [ ] With the console's clock at midday, the city is lit as at night for the whole of the scene's city part.
- [ ] The house is lit as at night during the scene, or the ticket's notes say that its lighting has no night.
- [ ] After the scene the bedroom and every zone entered from it are lit by the real clock.
- [ ] A ROM built with the designer's switch is never forced to night.
- [ ] The season, the console's clock and the save's adventure time are what they would have been.
- [ ] Gauntlet's C is in its own file, each hook in the game's code is one line marked as Gauntlet's, and the changed
      C passes the style check and clang-format.
- [ ] The ticket's notes say what else, if anything, shows the time of day outdoors.
- [ ] The branch builds with no compiler warnings.

**For the user to confirm in the emulator**, with the console's clock set to midday:

- [ ] From a new game, the city is at night during the walk.
- [ ] The house during the scene: night, or acceptable as it is.
- [ ] After the scene, walking outside shows midday.
