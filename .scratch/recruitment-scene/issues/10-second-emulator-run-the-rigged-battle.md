# 10: The user's second emulator run: no yes, a rigged battle, the drag to the gate

**What to build:** The spec's section "Amended after the user's second emulator run", in full: two ways of saying no,
three Krookodile walking up into view, a rigged triple battle of the player's Musharna alone against them that is
lost without whiting out, the drag to the gate to Route 19, and the music and box fixes in the house and the city.

Facts found while grilling (from the code; the "inferred" ones need the emulator):

- `OBJ_CODE_POKEMON_KROOKODILE` exists (walking sprite). Sandile and Krokorok have none.
- `CallTrainerBattle trainer, 0, 1`: flag 1 is no blackout and no money lost; the script then runs
  `CallTrainerBattleEnd` and `TrainerBattleIsVictory`. Vanilla's first rival battle (`aspertia_city.s:804-833`) is the
  pattern. The battle style comes from the trainer's data (`BTL_STYLE_TRIPLE`; `team_plasma_shadow_6.json` is a triple
  trainer with moves). Trainers are `res/trainers/data/<name>.json`, numbered by `generated/trainers.txt`; many vanilla
  ids are unused by Gauntlet. A triple battle is against one trainer only.
- The battle copies the player's party in (`BattleSetup_LoadPlayerParty`) and, after a trainer battle, back out
  (`battle_event_battle_return.c:191-193`). `BattleSetup_SetParty` and the capture demo's `PokemonParty_CreateTempPkm`
  show how a temporary party is built. So the Musharna-only party needs Gauntlet C: a thin `// Gauntlet:` hook, its
  logic in `src/gauntlet/`.
- The intro text is "You are challenged by\n{class} {name}!" (`res/text/system/0019.txt:8`); make it read as a
  stranger without the word "Clerk" (a class name of Gauntlet's, or the nearest the text allows).
- Battle music follows the trainer's class; the default is wanted.
- No party-size check stops a scripted triple battle, but whether it starts properly with one Pokémon is unverified:
  build the triple, and make the single-battle fallback a one-line change, noted for the user.
- Whether actors made with `ActorNew` survive a battle is unverified; recreate them after the battle if not.
- The route from the talk (top of the upper stairs, x 36-38) to the gate (warp 0, x 52-54 z 710): down the stairs to
  the terrace row z 725, east through the one-tile lower stair (x 42-45), then to the gate. Check every tile on the
  terrain; the existing test checks that every actor of the city stands on walkable tiles.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

- [ ] The house's theme plays through the whole house part; the quiet track starts outside and plays through line 14;
      the tense track starts when the men come on screen.
- [ ] The through-the-wall lines make the advance sound; the house's Musharna cry is a balloon on the Musharna.
- [ ] The two-item menu replaces yes/no; both items lead to lines 32 and 33; no yes ending remains.
- [ ] Three ball sounds off screen, then three Krookodile walk up into view to the player's left, right, and behind the
      Musharna, which has backed away behind the player; every actor on a walkable tile.
- [ ] The triple battle: the player has only the Musharna (level 20, the four moves), the stranger has three
      Krookodile (level 30, the four moves); losing does not white out or cost money and the script goes on.
- [ ] After the battle the player's real party is exactly as before, checked by a test where the built data allows.
- [ ] Line 34, then the drag to the gate as the spec says, black as they reach its door, then the bedroom.
- [ ] The outcome is always "taken by force", and the designer's switch records the same.
- [ ] The built-data test covers the menu's two ways, the battle's trainer data, the outcome and the new staging's
      tiles; the stage and reachability checks and every `tools/gauntlet` test pass on both builds; no warnings.

**For the user to confirm in the emulator**, from a new game:

- [ ] The house's music, the advance sounds, the balloon cry.
- [ ] The men's music starts as they appear.
- [ ] The menu, the Krookodile walking in, the battle starting as a triple with only the Musharna.
- [ ] Losing goes back to the field with no whiteout; the party afterwards is the placeholder party, unhurt.
- [ ] The drag reads as a drag, and the fade lands at the gate.
