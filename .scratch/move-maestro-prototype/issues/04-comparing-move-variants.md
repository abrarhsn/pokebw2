# 04: Comparing Move variants

**What to build:** The menu's second step, with the buttons. A on a move opens its list of Move variants, each row
named by its kind, with the cursor on the first: Power, Effect, Priority and User effect for Flamethrower, and Power,
Priority and User effect for Surf, which has no Effect variant since it has no side effect to raise. The move's name
stays at the top and the background stays the move's.

The panel now shows the Base move against the highlighted Move variant, and changes as the cursor moves. A row that
the Move variant changes reads as the Base move's value, an arrow and the Move variant's value, the new value green
when the change is better for the player and red when it is worse; a row that did not change shows one value in the
normal colour. More power, more accuracy, more PP, a higher priority and a higher chance of a condition on the
target are better. A Move variant's effect on the user is a line of its own, red for something taken ("User loses
10% HP") and green for something given ("User heals 10% HP"). Each Move variant shows a description of its own and
its price in Heart Scales, with the Heart Scale's item icon if that loads as the other icons do and as text if not.

A on a Move variant plays the confirm sound and changes nothing. B returns to the list of moves with the cursor on
the move it left, from where B closes the menu.

One table of Gauntlet's lists, for each move on offer, its Move variants: the kind, the values it changes, what it
does to the user, its description and its price. A value it does not name is the Base move's. The seven examples and
their prices are the spec's table. Comparing is kept apart from drawing: from a Base move and a Move variant, one
function says for each row whether it is unchanged, better or worse, and the screen only draws what that says. A new
test compiles Gauntlet's C for the host, as Debug mode's tests do, and runs that function on the seven examples with
the two moves' real values.

The spec has the decisions (`.scratch/move-maestro-prototype/spec.md`). The kinds' names and the Move variants'
descriptions are lines of the island's text bank.

**Blocked by:** 03 (choosing a move).

**Status:** ready-for-agent

- [ ] A on Flamethrower lists Power, Effect, Priority and User effect; A on Surf lists Power, Priority and User
      effect.
- [ ] On each of the seven, the changed rows read before, arrow and after with the values of the spec's table, and
      every other row shows one value in the normal colour.
- [ ] Green and red are as the trade deserves: on Flamethrower's Power variant, power is green and accuracy red; on
      its Effect variant, power is red and the burn's chance green; on a Priority variant, power is red and priority
      green.
- [ ] Flamethrower's User effect shows a red line for the HP lost, and Surf's a green line for the HP healed.
- [ ] Each Move variant shows its own description and its price.
- [ ] The move's name stays at the top, and the background does not change while its Move variants are shown.
- [ ] A on a Move variant plays the confirm sound and changes nothing in the party, the bag or the save.
- [ ] B returns to the list of moves with the cursor on the move it left, and B there closes the menu.
- [ ] The screen matches the approved mock-ups of a comparison.
- [ ] The new test passes: for each example, the rows called unchanged, better and worse are the spec's; every Move
      variant changes at least one row; Surf has three Move variants and Flamethrower four.
- [ ] A battle against a Sparring Pokémon after using the menu plays as before: no move's data or behaviour changed.
- [ ] The earlier tests still pass, and the build has no compiler warnings and passes both of its checks.
