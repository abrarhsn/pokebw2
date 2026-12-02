# Pokemon Black 2 Gauntlet: Design Spec

Status: ideation. A stage-based ROM hack of Pokemon Black 2, inspired by Super Mario World and Ultrakill: fixed, hand-built levels with secrets, optional challenges and a reason to replay.

## Core rules

| Rule | Decision |
| --- | --- |
| Structure | Stage-based, not a roguelike. Every town, route and cave is one fixed, hand-built stage, cleared in turn towards the finale |
| Failure | Whiting out restarts the current stage, not the whole game, and rolls everything back to the moment the stage was entered |
| Clearing a stage | Earn the stage's Memory Shard, which opens its exit (see Clearing a stage) |
| Philosophy | Pokemon are the player's tools; upgrading and levelling them is the core fun |

### Clearing a stage

Each stage has one Memory Shard. Earning it clears the stage and opens its exit.

| Stage | How the Memory Shard is earned |
| --- | --- |
| With a boss | Beat the boss. The boss stays locked until 80% of the stage's required trainers are beaten |
| Without a boss | Beat 80% of the stage's required trainers |

- **Required trainers:** the fodder and elite trainers. The boss and the hidden challenge trainers are outside the count.
- **80%:** rounded up, so ten required trainers means eight to beat.
- **Skipped trainers:** stay in place and can be fought on a later visit.
- **The shard is kept, not spent.** The exit checks that the stage's shard has been earned and stays open from then on. The shards collected are the player's progress count.

### Whiting out

A whiteout puts the player back at the stage's entrance with everything as it was on entering: party, items, currencies, trainers beaten and secrets found. Nothing gained during a failed attempt is kept, so losing on purpose to fight trainers again for Heart Scales gains nothing.

## Progression currencies

| Currency | Upgrades | Notes |
| --- | --- | --- |
| Rare Candies | Levels | All EXP gain is disabled (battles and every other source). Candies per stage are controlled, so the designer sets the pace |
| Heart Scales (placeholder name) | Moves | Earned from trainers, stage clears, bosses and secrets; spent with the service NPCs |
| Vitamins and Wings | EVs | The only source of EVs (see IVs and EVs) |

**Level caps:** each stage has a cap in principle; exact numbers to be decided. Goal: try to raise the maximum level from 100 to 150 (needs assembly work).

## Stages

| Stage type | Rule |
| --- | --- |
| Cities | One stage each. Have Pokemon Centers, so team changes are allowed |
| Routes | Their own separate stages, shorter and more combat-heavy than cities |
| Caves and dungeons | Some are required for main progression; many are individual optional stages |

- **Navigation:** walk between stages as normal; a stage's exit is gated until its Memory Shard is earned.
- **Stage select:** opening the map lets players revisit cleared stages to hunt secrets.

### Bosses

| Stage | Final boss |
| --- | --- |
| Gym cities (Aspertia, Virbank, Castelia, Nimbasa, Driftveil, Mistralton, Opelucid, Humilau), then the Pokemon League | The gym leader |
| Towns without gyms (such as Floccesy, Lentimas, Undella, Lacunosa) | A tough rival battle or a story boss |

## Overworld abilities

HMs and field moves become key items, so they take no move slots.

| Ability | Status | Key item | Notes |
| --- | --- | --- | --- |
| Surf | Kept | Surfboard | Rides on water without a Pokemon. Comes before Fly |
| Fly | Reworked | To be decided | Free flight around the tile map within a stage, based on Abrar's existing free-flight ROM hack. Does not travel between stages. Comes later in the game |
| Dive | Kept for now | Diving gear (snorkel or similar) | Vanilla only uses Undella Bay and the Abyssal Ruins. Planned story mission there, rarely revisited; possibly something special and repeatable (to be decided) |
| Strength | Kept, unchanged | Anabolic Steroids | Works as in vanilla |
| Rock Smash | Kept | Sledgehammer | Replaces the TM. Vanilla only uses it in Clay Tunnel (post-game). Custom breakable rocks; story fit to be decided |
| Waterfall | Disabled | None | Not part of Gauntlet |
| Cut | Not used | None | Areas behind cuttable trees are accessible by default |

## Pokemon

### Classes

|  | Typical Pokemon | Reward Pokemon |
| --- | --- | --- |
| Power | Low to medium | High |
| Source | End-of-stage picks and wild catches | Hidden grottoes, secret story encounters, extremely tough secret challenges |
| IVs | Maxed | Maxed |
| EVs | Start at zero | Higher by default |
| Nature | Random | Set to suit the Pokemon's playstyle |
| Ability | Random | Better ability preselected |

### Getting Pokemon

- **End-of-stage pick:** choose from a few typical Pokemon after each stage.
- **Wild catches:** Poke Balls are handed out per stage or route.
- **Secrets:** the only source of reward Pokemon.
- **No permanent loss:** players keep every Pokemon they collect; no Nuzlocke-style rules.

### Team limits

- Normal party of six, plus the full PC.
- Rare Candy scarcity is the real limit: players can only invest in a handful of Pokemon.
- The party is locked during a stage; swapping only at a Pokemon Center, so cities allow team changes and routes do not.

### IVs and EVs

- **IVs:** maxed for every Pokemon.
- **EVs:** start at zero (except reward Pokemon); no EVs from battles.

| EV item | Gain | Role |
| --- | --- | --- |
| Vitamins (Protein, Calcium and so on) | +10 | End-of-stage or secret rewards |
| Wings (Muscle Wing, Health Wing and so on) | +1 | Small hidden collectibles |

## Moves

- **Level-up movesets:** nerfed to tame moves, nothing above roughly 50 to 60 base power.
- **Move Maestro:** an NPC called the Move Maestro at the start of every stage, where Heart Scales buy stronger moves. The Move Maestro teaches the move directly to one Pokemon (no TMs), so each purchase is a build choice for that Pokemon; the variant is chosen when the move is learned. Prices and other details to be decided.
- **Variants:** Ultrakill-style variants, unlocked like weapon variants. Only the high power Heart Scale moves get variants.

### Move Maestro tiers

| Tier | What it offers |
| --- | --- |
| Tier 0 | Locked: nothing on offer |
| Tier 1 | Unlocks the high-end moves |
| Tier 2 | Unlocks move variants |

Tiers unlock only through story progression; there is no way to unlock them sooner. Each move is still paid for with Heart Scales. The exact story points for each tier are still to be decided.

### Attacking move variants (physical and special)

| Variant | Effect | Example |
| --- | --- | --- |
| Power | More damage, lower accuracy |  |
| Effect | Less damage, much higher side-effect chance | Flamethrower burns more often |
| Priority | Less damage, but goes first |  |
| User effect (idea) | Something happens to the user each use: a self-penalty for more power, or a self-benefit for less | Attack drop or 10% HP loss; or heal 10% HP |

### Status move variants

No formal subcategories. Examples of high power status moves: Dragon Dance, Quiver Dance, Swords Dance, Nasty Plot, Shell Smash, Calm Mind, Spore, Toxic, Will-O-Wisp, Thunder Wave.

| Variant | Effect | Example |
| --- | --- | --- |
| Focused | Stronger effect in one area | Dragon Dance gives +2 Speed only; Toxic badly poisons faster |
| Broad | Weaker effect spread wider | Swords Dance gives +1 Attack and +1 Defense; Thunder Wave also lowers Attack |
| Reliable | Weaker effect that never misses | Will-O-Wisp, Hypnosis |
| Priority | Goes first with a smaller effect | A +1 Nasty Plot |
| User effect | Mirrors the attacking variant | Shell Smash costs 10% HP; a weaker Calm Mind heals a little |

## Other mechanics

- **Healing items:** standard healing and status items (Potions, Full Restores, status cures) are not accessible. Healing comes from playing well, in the spirit of Ultrakill and Mario.
  - **Burst healing:** safe havens heal the team a bit; berries found around stages heal the whole team for a percentage of their HP.
  - **Main trickle healing (bench recovery):** when a battle is won, party Pokemon that did not take part heal a percentage of their HP. Lore justification still to be decided.

| Mechanic | Status | Decision |
| --- | --- | --- |
| Evolution | Decided | Purely level-based for every Pokemon, using a patched game that converts trade and friendship evolutions |
| Friendship | Decided | Dropped entirely: no tracking, no Return or Frustration from the Move Maestro |
| PP | Decided | Difficult, not punishing. Full PP at the start of every stage; limited mid-stage refills (Pokemon Centers, safe havens, a few Ethers); out of PP means only Struggle; whiting out restarts the stage with full PP; PP Ups as rewards |
| Natures | Decided | Typical: random. Reward: set to suit the playstyle. Natures can be changed by the Nature Nanny, a very calm, relaxed and comforting NPC who changes a Pokemon's nature through soothing therapy. She is paid in Heart Scales (exact cost and placement to be decided) |
| Abilities | Decided | Typical: random. Reward: better ability preselected. Abilities changed by the Ability Alchemist (below) |
| Held items | Decided | Vanilla: Leftovers, Life Orb, Choice items and similar. Decided: held items are relatively rare. Obtained through a mix of secret rewards and the shop. Consumable held items (Focus Sash, berries) work once per stage and refresh at the end of each stage, matching PP; permanent items (Choice items, Life Orb, Leftovers) are never used up. Only a curated collection of held items, selected beforehand, will be available, not every held item in the game; the exact list is to be decided later |

**Ability Alchemist:** an NPC who changes abilities with potions, in tiers. Like the Move Maestro, tiers unlock only through story progression, with no way to unlock them sooner. He is paid in Heart Scales.

| Tier | Offer | Changes to | Availability |
| --- | --- | --- | --- |
| Tier 0 | Locked | Nothing |  |
| Tier 1 | Ability Potion | One of the Pokemon's own existing abilities |  |
| Tier 2 | Forbidden Ability Potion | Any ability in the game | Very rare and very expensive, to balance abilities like Wonder Guard or Huge Power |

## Service NPCs

The shop is split into themed NPCs. All are paid in Heart Scales. Tiered NPCs unlock their tiers only through story progression, with no way to unlock them sooner.

| NPC | Service | Personality | Tier 0 | Tier 1 | Tier 2 |
| --- | --- | --- | --- | --- | --- |
| Move Maestro | Teaches moves directly to one Pokemon (no TMs); the variant is chosen on learning. Found at the start of every stage |  | Locked | High-end moves | Move variants |
| Ability Alchemist | Changes a Pokemon's ability with potions |  | Locked | Ability Potion: one of the Pokemon's own abilities | Forbidden Ability Potion: any ability; very rare and very expensive |
| Nature Nanny | Changes a Pokemon's nature through soothing therapy | Very calm, relaxed and comforting | Not tiered |  |  |
| Item Investor or Item Importer (undecided) | Sells all items: held items, Rare Candies, EV items (vitamins, Wings) and berries. These can all also be found naturally; this NPC is an alternative source |  |  |  |  |

Still to decide: prices, where the Nature Nanny and Ability Alchemist appear, the story points that unlock each tier, and the item NPC's final name (Item Investor or Item Importer).

## Enemy trainer tiers

Trainers are sorted into explicit tiers, each strictly above the one before it.

| Tier | Trainer type | Description |
| --- | --- | --- |
| 1 | Fodder trainers | Regular route trainers with one to three typical Pokemon and simple teams; they mainly wear down HP and PP |
| 2 | Elite trainers | Tougher trainers in each stage (such as Ace Trainers or Veterans) with full, planned teams, held items and smarter AI |
| 3 | Hidden challenge trainers | Secret battles, harder than anything else in the stage, guarding reward Pokemon |
| 4 | Bosses | Gym leaders, rival battles and story bosses, each built around a theme or gimmick |
| 5 | Mini bosses | The evil service NPCs at the end, scaled by how many Heart Scales the player spent with them |

Tiers 1 and 2 are a stage's required trainers, the ones that count towards its Memory Shard (see Clearing a stage).

### Trainer variants

Alongside tiers, trainers come in variants defined by how they fight, like Ultrakill's enemy types: each has one recognisable behaviour and one way to beat it. Type themes sit on top as flavour (for example, a Fisherman as a Water-flavoured Rusher).

| Variant | Behaviour | What it tests |
| --- | --- | --- |
| Rusher | Fast, frail sweepers that hit first | Speed and priority moves |
| Wall | Bulky stallers using Toxic, Protect and healing to drain PP | Bringing enough moves and PP |
| Setup | Boosts on turn one (Dragon Dance, Calm Mind) | Stopping them early before a sweep |
| Status spreader | Sleep, paralysis and burn on everything | Coping without healing items |
| Weather or terrain crew | Sets rain, sun or sand and builds the team around it | Breaking or exploiting the weather |
| Swarmer | Double or triple battles with many weak Pokemon | Spread moves |
| Sniper | Holds the player's weaknesses with targeted coverage | Avoiding a one-sided party |
| Trapper | Mean Look, Arena Trap or Whirlpool to block switching | Fighting without switching or bench recovery |
| Pivot | U-turn and Volt Switch to keep swapping | Landing hits on a moving target |
| Hazard layer | Spikes and Stealth Rock early on | Switching carefully |
| Kamikaze | Explosion, Destiny Bond and Memento, trading itself to cripple a Pokemon | Reading sacrifice plays |
| Thief | Knock Off, Trick and Thief to strip held items for the battle | Protecting rare held items |
| Mirror | Copies the lead's type or moves (Copycat, Mimic, Transform) | Solving a puzzle fight |
| Ambusher | Hides in tall grass or behind objects and attacks without warning, sometimes in a double battle | Staying ready mid-stage |
| Duo | Two trainers who always tag-team around a combo (such as Rain plus Swift Swim) | Breaking a combo |

#### Suggested variants (not decided)

Battle styles from the official games, suggested as possible variants:

| Suggested variant | Inspired by | Behaviour |
| --- | --- | --- |
| Inverse Battler | X and Y inverse battles | Flips the type chart |
| Sky Trainer | X and Y Sky Battles | Only flying or levitating Pokemon allowed |
| Rotation Trainer | Black and White rotation battles | Rotates between three Pokemon each turn |
| Totem caller | Sun and Moon totems | A boosted Pokemon that calls in allies mid-battle |
| Horde caller | X and Y hordes | Five wild Pokemon attack at once |
| Arena Judge | Emerald Battle Arena | After three turns a judge awards the win on skill, not knockouts |
| Palace Trainer | Emerald Battle Palace | Pokemon choose moves by their nature, not by orders |
| Rental Trainer | Battle Factory | The player fights with a borrowed team |

## End-of-stage upgrades

After clearing a stage, the player can upgrade their Pokemon. Candidates:

- Rare Candies (levels)
- Moves
- EVs (IVs stay intrinsic)
- Abilities, including Hidden Abilities

## Secrets

Goal: reward players for exploring hidden corners, optional battles and secret areas. Types are drawn from how Ultrakill and Super Mario World handle secrets. All eight are confirmed; specific secrets depend on each map and are designed later.

| Secret type | What it is | Decision |
| --- | --- | --- |
| Hidden collectible | Heart Scales or Rare Candies in out-of-the-way spots | Pseudo secrets: scattered around to reward basic exploring, not too hard to get |
| Secret exit | A hidden way out to an optional side stage, hinted at on the map | A detour, not a skip: the side stage loops back onto the main path so no story is missed. Extra rewards and possibly bonus lore |
| Multi-part trigger | Several small switches that together change a stage (such as lighting three lamps to drain a pond and open a cave) | A couple included. Physical switches or optional NPC-initiated tasks (such as finding an NPC's lost puppies; illustrative only) |
| Ability-gated return | A spot seen early but reachable only after gaining Surf or Strength | Players return through the map stage select |
| Safe haven | A hidden room with no enemies, to heal and pick up resources | Uncommon, not in every stage, generally harder to find. One may be made obvious early to teach players. Implementation not yet discussed |
| Hidden challenge battle | A secret trainer or strong wild encounter | Difficult battles guarding reward Pokemon or variant moves |
| Rule challenge | An optional condition that pays out on clearing the stage | Examples: no swapping Pokemon, no items, Bug types only |
| Story fragment | Hidden lore that fills in the backstory | Confirmed |

Other exploration rewards: Hidden Abilities, hidden areas and optional hard battles (wild and trainer). Possible approach (not decided): one or two small secrets per stage, with an occasional big one.

## Story

A completely original story uncovered stage by stage. Direction agreed; details still in ideation.

### Setup

- The champion is Alder, Unova's former champion: retired, and still the one Unova would turn to. He is not in a coma. He is awake and losing his memory in patches, worse by the week, and he goes under in the dream machine each time the player goes in.
- Team Plasma is regrouping for an invasion, and only Alder knows how they were stopped before. That is among what he has already lost.
- Nobody has been told, since Plasma would move at once if Unova learned its champion's mind was failing. Burgh is the only gym leader who knows: an old friend who noticed and would not let it drop.
- Professor Fennel's dream machine, in her old lab in Striaton City, lets someone walk through Alder's memories of Unova and restore them, so he can lead the fight back. The machine needs a Musharna whose Dream Mist opens a dream for a waking person to walk into, where every other Musharna's only shows dreams. The player's own is the only one Fennel has found, which is why the player is needed. The Musharna stays at the machine during a dive and never joins the party.
- The player walks the memories as themselves, a visitor passing through, not as Alder.
- There is no firm. The two men in suits are Alder's, he ordered the player brought whatever it took, and he is behind all of it.
- **The player's motive:** their family has a large debt it cannot pay (for example, medical bills). Alder promises to pay all of it himself if the player helps. Who the debt is owed to is not said. How his men knew of it he does not explain, beyond having had the family looked into.
- **How it starts (the Recruitment scene):** at home in Aspertia, at night, the player overhears their parents talking about the debt and walks out with their Musharna. Two of Alder's men find them and offer to make the debt disappear if the player and the Musharna come with them. Saying no changes nothing but the manner: the player is taken by force. The game remembers which it was.
- **What follows (the Briefing scene):** before dawn the same night, the men bring the player to Fennel's old lab. Alder apologises and owns the order; Burgh, who knew nothing of the men or the debt, takes the player's side; Fennel says what the Musharna can do and how the memories work, and will not start the machine on someone who has not agreed. Alder's memory fails in front of the player, which is what turns them. The player agrees and goes in.

### How the mechanics fit the story

| Mechanic | Story meaning |
| --- | --- |
| Stages | Each stage is one of the champion's memories of a place |
| Beating trainers | Each trainer is a broken memory fragment; beating enough of them restores the memory |
| Memory Shard | The restored memory of a place, one for each stage |
| Whiting out | The memory collapses and resets to how it was on entering |
| Level caps | How much he remembers at that point in life; early memories hazy and weak, later ones sharper |
| Safe havens | His happiest memories, calm and protected |
| Story fragments | Buried memories that contradict the story he told the world |
| Secret exit detours | Locked-away memories showing what really happened |

### The unravelling

- The champion was not as truthful as everyone believed. The main path shows the heroic legend; buried memories slowly reveal twists about who he really is.
- **To discuss:** how the champion wronged the player's family and directly caused the debt. A key thread, not yet decided.
- The Briefing scene plants two small seeds and explains neither: Alder does not say how his men knew of the debt, and he asks the player to bring back whatever they find "as it was", at which Burgh looks at him a moment too long.

### The service NPCs' betrayal

- The service NPCs (Move Maestro, Ability Alchemist, Nature Nanny) are secretly evil. The exception is the Item Investor or Item Importer: the only service NPC who is not evil. He hints at what is really going on and tries to help the player.
- Near the end, they turn on the player and summon a Pokemon as a mini final boss (not the final boss).
- The more Heart Scales the player has spent with them, the stronger they have become, and the harder this mini boss fight is.

## Open questions

- Exact level cap numbers for each stage
- What exactly is offered in end-of-stage upgrades
- How the champion wronged the player's family and caused the debt
- Detailed secret design for each stage
- The exact curated list of held items
- Fly's key item, and how the Sledgehammer fits the story
- Service NPC prices, placement, and the story points that unlock each tier
- The item NPC's final name (Item Investor or Item Importer)
- Lore justification for bench recovery
- Whether Dive gets special repeatable content
- The starting party (the three Unova starters at level 5 are a placeholder)
- What money, the Pokedex, the X-Transceiver and the Pal Pad are for in Gauntlet, if anything
