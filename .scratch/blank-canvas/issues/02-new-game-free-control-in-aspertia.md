# 02: A new game starts with free control in Aspertia

**What to build:** After the title, Juniper's speech, the name entries, the season banner and the fly-over, which all
stay vanilla, the player stands outdoors in Aspertia and can move at once. No phone call, no mother, no warp into the
house. The player starts with the placeholder starting state: Snivy, Tepig and Oshawott at level 5, the Running Shoes,
and the menu's Pokémon entry. The town itself is still vanilla after this ticket, so its NPCs and triggers are still
there; they go in tickets 06 to 08.

The new game's first-field event stops starting Aspertia's two opening scripts, and the starting state is written in
the new-game setup script that already runs before the first map load. The spawn point does not change.

**Blocked by:** 01.

**Status:** resolved

- [x] The new game's first-field event no longer starts the two opening scripts of Aspertia.
- [x] The new-game setup script gives the three starters at level 5 and the Running Shoes, and turns on the menu's
      Pokémon entry.
- [x] The starting state is marked as a placeholder where it is written.
- [x] The menu's Pokédex entry stays off, and the vanilla 3,000 money, X-Transceiver and Pal Pad are unchanged.
- [x] The spawn point is unchanged: outdoors in Aspertia, at the zone's fly position.
- [x] What clears the actor flag that the first-field event sets on the player just before the removed calls is
      traced, and the player is not left unable to move.
- [x] The branch builds.

**For the user to confirm in the emulator:**

- [x] After the fly-over, the player stands in Aspertia and can walk, with no cutscene.
- [x] The party holds Snivy, Tepig and Oshawott at level 5.
- [x] The player can run.
- [x] The menu shows the Pokémon entry and no Pokédex entry.
- [x] Saving, resetting and continuing returns to the same place.

## Comments

**2026-11-30, agent.** Built on `gauntlet`, except that the ROM does not pack yet: the build needs the user's ARM7
BIOS (below).

- `src/field/event/event_map_change.c`: `EventFieldFirst_Callback` no longer starts scripts 0x1d and 0x1e of the
  zone's script file. Those are `AspertiaCity_Event_NewActor`, which adds the mother, and
  `AspertiaCity_Event_AureaSeasons`, which plays Juniper's call and warps into the house. Their two states are gone,
  so the event loads the zone, changes the BGM, opens the field and fades in.
- **The actor flag.** The removed state set actor flag 4 on the player, which is the hidden flag (`SetActorHidden`).
  So the player was left invisible, not unable to move. Nothing in either script clears it. `FieldPlayerCore_Create`
  reuses the existing player actor whenever the field reopens, so the flag survives menus, battles and saves. Only
  deleting all actors clears it, which `MapChangeCore` into the house did at the end of 0x1e. The flag went with the
  calls, so the player is never hidden.
- `res/field/scripts/global_new_game.s`: `NewGame_Global_Start` (global script 9600, which the first-field event runs
  before loading the zone) calls a new `NewGame_Global_GauntletStartingState` after the vanilla money. It adds Snivy,
  Tepig and Oshawott at level 5 with `PokemonPartyAdd` and gives the Running Shoes with `GiveRunningShoes` (flag
  0x963). It also sets `EVENT_FLAG_FIELD_MENU_HAS_POKEMON`, and a comment marks it as a placeholder. The Pokédex flag
  is not set. The money, `InitItemBag` (X-Transceiver, Pal Pad) and `LoadAspertiaCitySpawnInfo` are untouched.
- `EVENT_FLAG_RECEIVED_RUNNING_SHOES` was deliberately left unset. Despite its name, vanilla sets it at the end of
  Bianca's C-Gear scene, and the Pokémon Center's Wireless Club clerk, the Geonet and the Wi-Fi Club test it. The
  Running Shoes themselves are flag 0x963, which `GiveRunningShoes` sets. The name belongs to `main` to fix.
- **The build.** The compiled code and the script build with no warnings (`compile_all.py --version b2_us`:
  1792 of 1792), and the style checker and clang-format pass. But `dsd rom build` stops: shrinking the callback moves
  the field overlay's later functions, ARM9 main calls them, and main's compressed size changes. That size sits in
  the module parameters inside the secure area, whose DSi digests dsd can only recompute with the ARM7 BIOS. Every
  Gauntlet code change will hit this. The user chose to supply their own `bios7.bin`: `configure.py` passes
  `orig/bios7.bin` to dsd when it exists, `.gitignore` covers `orig/*.bin`, and `AGENTS.md` says so.
- Left: the user puts `bios7.bin` in `orig/`, the build is run again and pushed, then the emulator checks below.

**2026-11-30, agent.** The user supplied `bios7.bin`. It is copied to the main checkout's `orig/`, which the
worktree links to, and is ignored there through `.git/info/exclude`, since `main`'s `.gitignore` lacks the new
line. The ROM builds, and every file compiles with no warnings. After review, the comment moved to
`EventFieldFirst_Callback` and the duplicated `n.build` call in `configure.py` became one. Two side effects showed
up in review and were left as they are:

- The starters' met place comes from the player state's zone, which `FieldMapControl_LoadZone` sets just after
  the setup script runs. So their summary may show a met place other than Aspertia City. It's cosmetic, for a
  placeholder party.
- `PokemonPartyAdd` registers each species in the Pokédex as seen and caught. The menu's Pokédex entry stays off.

Left for the user: the emulator checks below.

**2026-11-30, user.** Confirmed in the emulator: free control in Aspertia after the fly-over, the three
starters at level 5, running, the menu's Pokémon entry with no Pokédex, and saving, resetting and continuing.
