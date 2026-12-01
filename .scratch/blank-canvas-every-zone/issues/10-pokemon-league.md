# 10: The Pokémon League can be entered, crossed and left

**What to build:** The player can walk every room of the Pokémon League and come back out, with nobody in it and no
battle.

- **The way in.** Vanilla's last step from Victory Road into the League is a trigger script, with a camera move and
  an arrival script in the League. Gauntlet's does the same walk.
- **The statue lift.** The statue in the plaza takes the player down to the champion's side, and vanilla needs all
  four Elite Four members beaten first. Gauntlet's needs nothing. The way back up works too.
- **The four rooms.** Each Elite Four room has a pad back to the plaza, which vanilla arms only after the battle, and
  a second trigger that changes the room as the player walks in. Gauntlet's pads always work. What each second
  trigger must do for the room to be crossed is found here and kept, without the member and without a battle.
- **The champion's room** can be entered and left. The Hall of Fame beyond it is an activity room and stays out of
  reach.
- **Caitlin's room.** Its gimmick hides an NPC when the room loads, and that NPC no longer exists, so it writes
  through a null pointer. The gimmick is guarded so that a missing actor is skipped.

- **Victory Road's boulders.** Decided by the user on 2026-12-01 (ticket 04's comments have the finding): match
  vanilla Black 2. A Gauntlet map script of `victory_road_20` sets only
  `EVENT_FLAG_VICTORY_ROAD_HIDE_BOULDER_AND_ACE_TRAINERS_A` when the zone loads, so boulders 0 and 1 are hidden and 2
  and 3 show, as vanilla's map script did on Black 2.

The League's Pokémon Center already has its nurse from ticket 04. `travel-inventory.md` has the vanilla scripts, the
events and what is not yet traced.

**Blocked by:** 07.

**Status:** ready-for-agent

- [ ] Walking up Victory Road's last stretch takes the player into the League, in control, on a new save.
- [ ] The statue takes the player down with no condition, and the player can come back up.
- [ ] Each of the four rooms can be entered, walked to its far end and left by its pad to the plaza.
- [ ] The champion's room can be entered and left, and the Hall of Fame cannot be reached.
- [ ] Entering Caitlin's room writes through no missing actor, and its guard is a Gauntlet change marked as one.
- [ ] No battle starts anywhere in the League.
- [ ] On a new save, `victory_road_20`'s boulders 0 and 1 are hidden and 2 and 3 show, by a Gauntlet map script.
- [ ] What each room's second trigger does, and what Gauntlet's keeps of it, is written in this ticket's comments.
- [ ] Every script and message is Gauntlet's, and the stage check passes.
- [ ] The reachability tool no longer lists any League zone but the Hall of Fame.
- [ ] The style check and clang-format pass on the C files changed, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator:**

- [ ] Fly to the Pokémon League, take the statue down and come back up.
- [ ] Enter one Elite Four room, cross it and leave by its pad.
