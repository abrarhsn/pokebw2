# No EXP: levels only from Rare Candies

Status: ready-for-human

Built on 2026-11-30. Ticket 03 is resolved; the emulator checks of tickets 01 and 02 are left for the user.

Agreed with the user on 2026-11-30, in a grilling session. It carries out a decision `BRAINSTORM.md` already holds:
"All EXP gain is disabled (battles and every other source)" and "no EVs from battles". Terms are those of
`GLOSSARY.md`; EXP, EVs and the Day Care are the engine's words, so the glossary gains nothing.

## Problem Statement

Gauntlet's progression rests on the designer controlling every upgrade: levels come only from Rare Candies, placed
stage by stage, and EVs only from vitamins and Wings. The game still runs vanilla growth. Every battle a Pokémon wins
gives it EXP and EVs, an Exp. Share or a Lucky Egg adds more, a Pokémon left at the Day Care gains EXP with every step,
the Join Avenue's Nursery raises levels for money, and a Funfest battle mission raises the party's levels. Any of them
lets a player grind past the pace the designer set, and makes the Rare Candies and EV items placed in each stage worth
less.

## Solution

Nothing in the game gives EXP any more, so a level can only be gained with a Rare Candy. A Pokémon that knocks out an
opponent, or holds an Exp. Share while another does, gains no EXP and no EVs; the battle shows no EXP message and the
EXP bar never moves, while the rest of the battle (the wild victory music, the next Pokémon sent out, the prize money)
is as before. The Day Care is closed: walking into its door on Route 3 bumps as into a wall, so no Pokémon can be left
there. The Join Avenue's Nursery raises no level, and a Funfest battle mission boosts no level.

## User Stories

1. As the designer, I want Pokémon to gain no EXP from winning a battle, so that levels come only from the Rare
   Candies I place.
2. As the designer, I want Pokémon to gain no EVs from winning a battle, so that EVs come only from vitamins and Wings.
3. As the designer, I want an Exp. Share holder to gain no EXP and no EVs, so that the item cannot grow a Pokémon that
   sat out the fight.
4. As the designer, I want a Lucky Egg to change nothing, so that no held item speeds growth.
5. As the designer, I want a traded Pokémon to gain no boosted EXP, so that no Pokémon grows faster than another.
6. As the designer, I want the EXP Pass Power to change nothing, so that Entralink cannot speed growth.
7. As a player, I want a knocked-out opponent to lead straight to the next Pokémon or the end of the battle, with no
   "gained 0 EXP" message, so that battles do not show a mechanic that no longer exists.
8. As a player, I want a wild battle to still play its victory music when the last opponent faints, so that winning
   feels the same as before.
9. As a player, I want the rest of the battle (prize money, the next trainer Pokémon, fainting) to work as before, so
   that only growth changes.
10. As the designer, I want trainer battles and wild battles treated alike, so that neither is a source of growth.
11. As the designer, I want a double or triple battle to give no EXP or EVs to any Pokémon on the field, so that no
    battle format is a loophole.
12. As a player, I want a Rare Candy to keep raising a level, learning the level's moves and evolving as before, so
    that it is the one way to grow.
13. As the designer, I want the Day Care closed, so that no Pokémon gains EXP by walking.
14. As a player walking into the Day Care's door, I want it to bump like a wall with no door animation, so that it
    reads as closed rather than broken.
15. As the designer, I want the Day Care to stay closed when Route 3 later becomes a stage, so that rebuilding the route
    cannot open it by accident.
16. As the designer, I want the Day Care's door closed without changing Route 3's warps, so that the zones whose warps
    lead back to Route 3 still arrive at the right door.
17. As the designer, I want the Join Avenue's Nursery to raise no level, so that money cannot buy growth.
18. As the designer, I want a Funfest battle mission to boost no level, so that Entralink cannot buy growth.
19. As the designer, I want the Exp. Share and Lucky Egg to stay in the game data for now, so that removing them waits
    for the curated list of held items.
20. As a player, I want the summary screen's EXP and the battle's EXP bar left where they are, so that the screens do
    not change before Gauntlet's own UI work.
21. As the designer, I want the old man outside the Day Care and its sign left until Route 3 becomes a stage, so that
    this change touches only what gives growth.
22. As the designer, I want the C-Gear's defeat beacon after a wild battle to work as before, so that cutting growth
    changes nothing else the game sends.

## Implementation Decisions

- **Every change is an in-place edit marked `// Gauntlet:`**, as the new game opening's edits are. No Gauntlet-only
  source file is added: registering a new C file in an overlay is a separate, larger job, and each change here is a
  few lines (ADR 0001's thin hooks).
- **Battle EXP and EVs are cut where a knockout is turned into growth**, in the battle server's step that runs for each
  fainted opponent on the far side. It still sends the C-Gear's defeat beacon for a wild battle, then reports that no
  EXP was given and returns, before the step that computes each Pokémon's EXP and EVs (the Exp. Share split, the
  traded and Lucky Egg boosts, the Pass Power) and the step that sends the EXP message, the EV award and the EXP bar
  fill. EXP and EVs travel together through those steps, so one cut stops both, as `BRAINSTORM.md` wants.
- **The check that turns EXP on for a battle is left alone.** It also decides whether the wild victory music starts
  when the last opponent faints and whether each fainted Pokémon is marked handled, so turning it off would cost the
  music. Cutting one step lower keeps both.
- **The Day Care is closed by the field's warp lookups, not by Route 3's events.** The three lookups (a warp at a
  position, a warp the player walks into in a direction, a warp on a rail) skip any warp whose destination is the Day
  Care's zone, through one static helper beside them. With no warp found, walking into the door is walking into a
  wall: the bump sound plays and no door animation runs. Route 3's events keep their warps in their order, because
  other zones point at them by number, and the blank-canvas tool keeps warps when it clears a stage, so the closure
  holds through that.
- **The Join Avenue Nursery's level raise always gives its "cannot raise" result** (the result it gives a Pokémon at
  level 100) and changes nothing. The shop's line may read oddly until Join Avenue is taken out of play.
- **A Funfest battle mission's level boost does nothing.**
- **Rare Candy is untouched.** It sets EXP through the party menu's own path, which none of these changes reach.
- **Left as they are:** the Exp. Share and Lucky Egg items, the summary screen's EXP and "To next level", the battle's
  EXP bar, the Day Care's old man and sign, the Day Care's save data, and the EXP Pass Power, which has nothing left to
  multiply.

## Testing Decisions

- A good check watches what the player sees and keeps, not the code: the messages in battle, the levels, EXP and EVs
  on the summary screen afterwards, and what walking into a door does.
- There is no automated test for the battle or field code on this branch. Every change ends with
  `python3 configure.py && ninja` building with no compiler warnings
  (`.venv/bin/python tools/decomp/compile_all.py --version b2_us -j 6 | tail -3`), and with
  `tools/decomp/check_style.py` and `clang-format` clean on the changed C files.
- The user confirms in the emulator. Stage 1 has no battle and Route 3 cannot be reached from a new game, so the checks
  run on the user's vanilla save in Downloads (`./melon-run.sh --black --save ...`):
  - A wild battle: no EXP message, the EXP bar does not move, the victory music plays, and the summary's EXP and EVs
    are unchanged afterwards.
  - A trainer battle with an Exp. Share holder in the party: no EXP for anyone, the holder's EXP and EVs unchanged.
  - A Rare Candy still raises a level.
  - Walking into the Day Care's door on Route 3 bumps, with no door animation. If the save cannot reach Route 3, this
    check waits for a save that can.
- The Nursery and the Funfest mission are checked by reading the code, since reaching them in play takes too much
  setting up.
- Prior art: the blank-canvas and new game opening tickets, whose "for the user to confirm in the emulator" lists are
  the pattern.

## Out of Scope

- Removing the Exp. Share, the Lucky Egg or any other held item: the curated list of held items is still to be decided.
- Hiding the EXP figures on the summary screen or the battle's EXP bar.
- Raising the level cap above 100, and the per-stage level caps.
- Clearing Route 3, the Day Care's old man and its sign, Join Avenue or Entralink as a whole.
- Pokémon already in the Day Care in an existing save, which cannot be taken back once the door is closed. Gauntlet
  always starts from a new game.
- Where Rare Candies come from (stage rewards, secrets, the item NPC).

## Further Notes

- The work splits into three tickets when it is broken down: battle EXP and EVs; the Day Care's door; the Nursery and
  the Funfest mission. None blocks another.
- A merge from `main` that renames a function these edits touch shows up as a conflict in the edited line, or as a
  build failure where the name is used; `config/names.txt` gives the new name.
