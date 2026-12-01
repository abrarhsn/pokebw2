# 13: Icirrus's, Opelucid's and Mistralton's gym mechanisms work

**What to build:** Three more gyms whose mechanisms scripts drive can be crossed to their far end and back, with
nobody in them and no battle.

- **Icirrus.** Three switch triggers flip the gym's paths. Vanilla's also move two NPCs out of the way; Gauntlet's
  flip the switch alone.
- **Opelucid.** Triggers on the dragon statues' steps move a statue with the player on it: three sets that only
  move it, and a fourth that vanilla ties to a trainer battle, which Gauntlet's does without. A button trigger and a
  map script that resets the gimmick are kept. Without the reset the statue starts in the wrong pose.
- **Mistralton.** The first cannon is fired by a trigger, which vanilla also uses for a guide's speech and a gift.
  Gauntlet's fires the cannon alone. Whether the later cannons fire without a script, as the inventory infers, is
  checked here.

Nimbasa's catwalk gym is checked here too: whether its walkway can be crossed with its triggers gone. If not, what
it needs is added to this ticket.

Humilau's, Virbank's and Aspertia's gyms need nothing, by the inventory. `travel-inventory.md` has the vanilla
scripts, the events and the commands.

**Blocked by:** 07.

**Status:** resolved

- [x] In Icirrus's gym each of the three switches flips, and the player can reach the far end.
- [x] In Opelucid's gym every statue step moves the statue, the button works, the statue starts in the right pose,
      and the player can reach the far end and come back.
- [x] In Mistralton's gym every cannon fires, and the player can reach the far end.
- [x] Whether Mistralton's later cannons need a script, and whether Nimbasa's walkway needs its triggers, is written
      in this ticket's comments with what was done about each.
- [x] No NPC appears and no battle starts in any of the four gyms.
- [x] Every script and message is Gauntlet's, and the stage check passes.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] Cross one of the three gyms to its far end and come back to the door.

## Comments

### 2026-12-01, the implementer of ticket 13

**No gimmick of these four gyms starts a script by number.** `gimmick_gym_icirrus.c`, `gimmick_gym_opelucid.c`,
`gimmick_gym_mistralton.c` and `gimmick_gym_nimbasa.c` call no `EventScriptCall_Start` and nothing else that runs a zone
script, and the only engine hooks into them (`map_event.c`'s step check for Mistralton, `player_grid.c`'s for
Castelia) start events, not scripts. The scripts run only from their triggers and map scripts, as script commands
(`IcirrusGymCall*`, `OpelucidGymCall*`, `MistraltonGymFireCannon`). So no entry has a fixed number, and the stage
check's table of fixed numbers (ticket 11) gets no zone from this ticket.

**Icirrus (icirrus_city_2): eleven triggers, not three.** Besides the three switches, vanilla has eight triggers at
the ends of the ice slides (`IcirrusCity2_Trigger_Ice1` to `Ice8`, directional, types 1 to 4), which the inventory
missed. Each turns the player to the trigger's direction and runs `IcirrusGymToggleMovementAtPlace N`, which switches
the player between walking and sliding on the ice's rails when that place's switch is in the state the place needs
(`sPlacePreconditions`). They are the gym's way of moving and are kept, at vanilla's tiles, directions and place
numbers (vanilla pairs triggers 5 and 6, and 7 and 8, crosswise; kept). The three switch triggers play vanilla's
sound and the switch's two animations and flip it, and do nothing else. Vanilla's also moved two "NPCs": they are
`OBJ_CODE_0` objects with `System_Global_Passerby`, invisible, three per switch (ids 1 to 9), standing on the ice at
the switch's first model, `sFirstPositions` (switch 0's at tile 18, 54, with objects at 18,54, 18,55 and 17,54). They
look like the collision of the turning barrier that the switch draws. Following this ticket, Gauntlet's switches
don't move them, and the objects are gone. **Open for the emulator:** whether a slide now passes through a closed
barrier, or stops where vanilla's didn't. If it does, the fix is to bring back the nine invisible objects with a
Gauntlet label and move them in the switch scripts as vanilla did; no NPC would appear.

**Opelucid: the statues need the Veterans' state, which the map script now sets.** The gimmick lets the statues climb
a tier only once that tier is cleared (`GymOpelucid_IsTier0Cleared` to `2`): its Veterans' trainer flags
(`TRAINER_VETERAN_LUCIUS`; `JERRY` or `RHONA`; `RON` or `DENAE`) and its button pressed (works
`OPELUCID_CITY_GYM_BUTTON_STATE`, `..._VETERAN_DEFENSE_OFFENSE_TALK`, `..._VETERAN_TRIPLE_ROTATION_TALK` at 2). The
stage that this picks (`sStages`) sets works 0x4000 to 0x4003, which arm the four trigger sets. Uncleared, the
entrance tier arms no trigger at all, and the button's trigger only runs once its work is 1, which vanilla's first
Veteran set after his battle. With nobody in the gym, the triggers alone leave the player at the door. So
`GauntletOpelucidCityGym_Init_Setup`, the zone's one map script (ZONE_INIT, in `init_scripts` and
`init_gauntlet_opelucid_city_gym.s`), does vanilla's reset (`GimmickResetOpelucid`, the statue back at the entrance in
its pose) and sets the state vanilla's Veterans left behind: the five Veterans' trainer flags, the two upper tiers'
works at 2 (pressed), and the first tier's at 1 unless already 2, so the button is the player's to press. It then arms
the first set if that button has been pressed, as vanilla's reset did. This is the spec's "a Gauntlet map script sets
the state a kept mechanism needs when the zone loads"; the trainer flags are global, but these five trainers exist only
here. The 32 statue triggers and the button trigger are vanilla's, at vanilla's tiles, under Gauntlet labels named by
the way the statues move (`OpelucidGymCallMove` 0 up, 1 down, 2 left, 3 right), with vanilla's step-off movements.
**The fourth set starts no battle in vanilla either:** `OpelucidCityGym_Trigger_MoveDBattle` is the same as the other
three. The battle after it in vanilla's file is a subroutine the Veterans call (`L_0133`), which the decompiled name
took for part of the trigger. The guide's welcome trigger is dropped. The statues carry the Veterans' actors when they
are there; the gimmick checks for a missing actor (`GymOpelucid_UpdateActorMover`), so moving with none is safe.

**Mistralton: no script at all.** The trigger at 10, 48 is not the first cannon. `MistraltonGymFireCannon 5` blows
actor 5, the gym guide, down the hall into the player: the guide's intro, after which he gives Fresh Water and explains
the wind. The event waits on that actor (`Mistralton_CreateTriggerEvent`, `FindFieldActor(5)`), so without the guide it
would read a missing actor. The trigger and its script are dropped. The gym's grid (`sMistraltonGrid`) has one cannon,
at 11, 8 below the leader's platform, and `GymMistralton_CheckStep` fires it whenever the player steps on it, once
the player has stepped on the start row (z 42). The wind stages also run from the step check. **So there are no
"later cannons" needing a script: the one cannon fires without one.** Vanilla's map scripts only set a story flag, put
the guide back and start the fans' sound; none is kept, so the fans are silent (sound only).

**Nimbasa's catwalk gym: needs nothing.** The walkway is open ground: x 14 to 16 is walkable in the terrain from the
door's rows (z 56 to 60) to the stage (z 2 to 7). The three trainer triggers are battles, the fourth walks the player to
the stage with the trainers, and the fifth is the guide's gift. The gym's gimmick (`gimmick_gym_nimbasa.c`) only
draws: fog, music and objects by a saved progress, which the map scripts set. With the triggers and map scripts gone,
the progress stays where the gimmick state leaves it (0 on a new save), so the gym is drawn foggy, as vanilla's is
before the first trainer. That is how it looks, and nothing blocks the walk. Nothing was added.

**Checked by tools.** The build passes with no warnings (no C changed), with the stage check in it, and the Gauntlet
tools' tests pass (91, 4 skipped). The events census of the built archive lists icirrus_city_2's eleven triggers and
opelucid_city_gym's 33 (eight each of `..._Trigger_MoveUp`, `MoveDown`, `MoveLeft`, `MoveRight`, and the button) and
its map script (`init_scripts[0] (type 2): GauntletOpelucidCityGym_Init_Setup`), all under Gauntlet labels. It lists no
NPC in any of the four gyms; Mistralton's and Nimbasa's gyms have no event but their warp. The built binaries read
back: `init_gauntlet_opelucid_city_gym.bin` is map script type 2 → entry 1, and entry 1 starts `GimmickResetOpelucid`
(0x2a4) and five `TrainerFlagSet`s of 381 to 385, the Veterans. Every constant in the two files resolves in the built
headers (an unknown name would assemble to 0): the three works are 0x40cf, 0x40d0 and 0x40d1, which the gimmick's C
reads. Seeing the switches flip, the slides, the statues move and the cannon fire is for the emulator.

### 2026-12-01, the user's two decisions, and what changed

**Icirrus: the barriers' invisible objects are back.** The user chose to bring back the nine objects and move them in
the switch scripts as vanilla did. They are vanilla's npcs 1 to 9 of icirrus_city_2 (`OBJ_CODE_0`, invisible, at
vanilla's tiles and ids, flag 0), now run by `GauntletIcirrusCity2_Npc_Barrier`, entry 12, which does what vanilla's
`System_Global_Passerby` did: nothing. Each switch script, after flipping its switch, moves two of its three objects
by vanilla's positions and keeps vanilla's work for which way they stand (0x4001 to 0x4003). The works and the
gimmick's switch state both reset on every zone change (`GameData_SetGimmickByZone`), so they stay in step, as in
vanilla. No NPC is seen. The stage check passes them, since their script is the zone's own Gauntlet one, and the
census lists all nine under that label.

**Opelucid: the tiers no longer read the Veterans' trainer flags; the map script sets none.** The user chose a thin
Gauntlet change in the gimmick's C over setting vanilla trainers' flags. `GymOpelucid_IsTier0Cleared` to `2` in
`src/field/gimmick/gimmick_gym_opelucid.c` now test only their button's work for 2, marked `// Gauntlet:`, with the
original's conditions in the comment (its includes are left in place to keep merges from `main` small). The map
script no longer sets any trainer flag. It still does `GimmickResetOpelucid` (the statues back at the entrance and in
their pose) and still sets the two upper buttons' works to 2: **the C still needs them**, because a tier is cleared
only once its button work is 2, and vanilla's statues pressed those two buttons only when a Veteran's battle had set
the work to 1. The first button's work is still set to 1 unless it is 2, so its trigger runs and the player presses
it, and the first trigger set is armed once it has been. Built, the reset entry starts `GimmickResetOpelucid` and then
the work sets, with no `TrainerFlagSet`. compile_all builds all 1,793 files of b2_us with no warning, the style check
and clang-format pass on the C file, the stage check passes, and the tests pass.

**2026-12-01, user.** Confirmed in the emulator: every check above holds.
