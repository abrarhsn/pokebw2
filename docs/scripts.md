# Scripts

The script VM in `src/system/game/game_vm.c` runs four sets of commands: field events, the trainer AI, battle animations and
musicals. Scripts are files in the ROM's NARC archives. Each command is a 16-bit ID followed by its arguments.

The trainer AI scripts are built from source. Archive `a/1/6/9` holds 14 scripts, one per AI flag, which run in turn
for each flag the trainer has: flag bit N runs script N (`AI_FLAG_*` in `include/constants/tr_ai.h`). They are
written in `res/trainers/ai/NN_name.s`, numbered by their flag bit, with the macros in
`include/asm/tr_ai.inc`, in the style of [pokeplatinum](https://github.com/pret/pokeplatinum)'s trainer AI. This
game's scripts grew out of Gen 4's, so most commands, routines and labels are the same as pokeplatinum's, and share
their names. Gen 5's additions, such as the handlers of the new move effects, are named in the same style. Each
script starts with a comment on what it does, and bugs are marked where the code shows them.

```
Basic_CheckForImmunity:
    IfMoveEffectivenessEquals TYPE_EFFECTIVENESS_IMMUNE, ScoreMinus10
    LoadBattlerAbility AI_BATTLER_ATTACKER
    IfLoadedEqualTo ABILITY_MOLD_BREAKER, Basic_CheckSoundproof
    LoadBattlerAbility AI_BATTLER_DEFENDER
    IfLoadedEqualTo ABILITY_VOLT_ABSORB, Basic_CheckElectricAbsorption
```

Each macro is one command of `battle/ai/ai_trainer_ai.c`. Its arguments are 32-bit. Jump and table arguments are labels,
which the macros encode relative to the end of the argument. The Load commands set a value that `IfLoadedEqualTo`
and the other comparisons test. Commands that behave differently from Gen 4's have a comment in the macros, and the
commands that do nothing here are named `DummyNN` after their ID, as pokeplatinum does.

Scripts go through the C preprocessor, so they use the same constants as the C code. The constant headers hold
only `#define`s for this reason. The constants come from:

- The lists in `generated/`, for moves, abilities, items, species, types, sounds, trainers and zones, which the
  build turns into headers (see [Constant lists](data.md#constant-lists)). They were written from the game's text by
  `tools/data/make_constants.py`, which reads it with `tools/text/msgdata.py`.
- pokeplatinum, for the move effects and held item effects that Gen 4 has, whose IDs this game keeps. Gen 5's move
  effects are named after their first move.
- The move data, for move categories and the conditions that moves inflict.
- The scripts themselves, for stat stages, weather, side and field conditions and genders: where a routine is the same
  as pokeplatinum's, its values show which constant is which.

```sh
python3 tools/data/make_constants.py extract/b2_us/files/a/0/0/2 generated
```

`ninja` assembles each script with `clang`, converts it to a binary with `llvm-objcopy`, packs the binaries with
`tools/data/narc.py` into `build/<version>/files/a/1/6/9`, and checks the archive against the extracted one. The
ROM is built from `build/<version>/files`, which `tools/build/files_tree.py` fills with links to the extracted files,
except for the files built from source. `ARCHIVES` in `configure.py` lists them.

The scripts are source, edited by hand. `tools/script/tr_ai_script.py` disassembled them, and writes the macros:

```sh
python3 tools/script/tr_ai_script.py inc include/asm/tr_ai.inc
python3 tools/script/tr_ai_script.py disasm extract/b2_us/files/a/1/6/9 OUTPUT_DIR [--labels NAMES.json]
```

The disassembler follows the jumps from the start of each script. Bytes it does not reach are decoded as commands
where they are valid, then as tables, and otherwise kept as `.byte`. A value compared with the loaded value is written
as a constant when every way to the comparison loads the same kind of value. Labels are named after their offset,
unless `--labels` gives names.

## Battle animation scripts

The battle effect VM, `move_effect/move_effect_battle_view_effect_vm.c`, plays the animations of the moves and of the battle's other effects,
which the encounters' openings and the sending in of Pokémon (`battle/view/view_upper_screen.c`), the server's effect commands
(`battle/view/view_core.c`) and Pokéstar Studios' battles (`battle/client/client.c`) start. Its scripts are built from source in `res/battle/animations/`, with the macros in `include/asm/btlv_effvm.inc`. An effect number below
`BATTLE_VIEW_EFFECT_FIRST` (0x231) is a move, whose script is the member of archive `a/0/6/5` with the move's number, written
in `moves/<move>.s` after `generated/moves.txt`; the 41 members past the last move are copies of Pound's, numbered
`560.s` to `600.s`, which nothing plays. The other effects are the 115 members of `a/0/6/6`, from `BATTLE_VIEW_EFFECT_FIRST`
up, each written in `effects/<name>.s` after its constant in `generated/battle_view_effects.txt`
(`BATTLE_VIEW_EFFECT_STAT_RAISE`, `effects/stat_raise.s`), which the C code that starts them uses too. They are named
after what starts them: the battle view's sequences, the server's effect commands, the move and item handlers and
Pokéstar Studios' battles; the few that nothing starts, after their scripts. Both versions have the same archives, and members with the same bytes keep a file
each.

A script file starts with the number of its variants and their code, in `ScriptHeader` and `ScriptVariant`. A variant
is the turn of a two-turn move, or a case of a move that looks different, which `BattleViewEffectVMParam`'s `variant` picks.

```
Pound:
    CameraMovePreset 1, 11, 16, 0, 8
    Wait EFFECT_VM_WAIT_ALL
    ParticleLoad 165
    EmitterAdd 165, 0, EFFECT_VM_EMIT_DEFENDER, 8, 0x2000, 0, 0, 0x1000, 0x1000, 0x1000, 0x1000
    PlaySE SEQ_SE_W001_01, 1, EFFECT_VM_DEFENDER, 0, 0, 115, 0, 0, 0
    McssScale EFFECT_VM_DEFENDER, 2, 0x19a, -0x19a, 2, 0, 1
    Wait EFFECT_VM_WAIT_ALL
    End
```

Each macro is one command of `move_effect/move_effect_battle_view_effect_vm.c`'s `MOVE_SCRIPT_COMMAND`, named after its handler as the field's are:
`BattleViewEffectVM_CommandCameraMove` is `CameraMove`. Its arguments are 32-bit, in the order the handler reads them. Particles are
the resources of `ARCID_BTLV_EFFVM_PARTICLES` (`res/particles/btlv_effvm_particles/`) and their emitters, by number;
sounds are `SEQ_*` constants, and `Call` and `ChangeScript` take a move or an effect, `BATTLE_VIEW_EFFECT_*`. fx32 values are written in hex, 0x1000 for 1. Jumps are labels, relative to the end of the command.
The macros define the VM's own codes, where the handlers show what they are: the attacker, the defender and the other
targets besides the positions 0 to 13 (`EFFECT_VM_ATTACKER`), the emitters' positions (`EFFVM_EMIT_*`), what `Wait` waits
for (`EFFVM_WAIT_*`), the comparisons of `IfVarConst` (`EFFVM_CMP_*`), and the variables that the scripts test and set
(`EFFVM_VAR_*`, with a position added for those of each position, as in `EFFECT_VM_VAR_WEIGHT + 3`); a value compared with
a flag is `TRUE` or `FALSE`.

The scripts are source, edited by hand. `tools/script/btlv_effvm_script.py` disassembled them, and writes the macros
from `MOVE_SCRIPT_COMMAND`. After handlers are renamed, its `sync`, which `sync_handler_names.py` runs too, writes the macros
again and renames the commands in the scripts:

```sh
python3 tools/script/btlv_effvm_script.py inc include/asm/btlv_effvm.inc
python3 tools/script/btlv_effvm_script.py disasm extract/b2_us/files/a/0/6/5 OUTPUT_DIR moves
python3 tools/script/btlv_effvm_script.py disasm extract/b2_us/files/a/0/6/6 OUTPUT_DIR effects
python3 tools/script/btlv_effvm_script.py sync
```

The disassembler follows the code from each variant. Bytes it does not reach are decoded as commands where they trace
cleanly, and otherwise kept as `.byte`; every byte of both archives decodes as commands. `ninja` builds the archives
as it builds the trainer AI's. `configure.py`'s `ARCHIVE_LISTS` orders the move scripts by `generated/moves.txt`, and
the numbered files follow, and the effects by `generated/battle_view_effects.txt`, which numbers them from
`BATTLE_VIEW_EFFECT_FIRST`.

## Musical stage scripts

Overlay 209's stage VM (`musical/musical_stage_script.c`) plays the musical's performances. Each program's stage scripts are member 2
of its archive (see [Musical programs](data.md#musical-programs)), built from `res/musicals/programs/<n>/script.s`
with the macros in `include/asm/sta_script.inc`. A script file starts with the offsets of its scripts, in
`ScriptHeader` and a `ScriptEntry` each; a program's has 14, of which the game reads the first, `Main`, and the third
to sixth, `Position0` to `Position3`, the scripts of the four positions on the stage, which `StageActing_StartScripts`
runs beside `Main` where they differ from it. Each script runs from its label to its `End`; there are no jumps.

```
    SetPokeMask TRUE, TRUE, TRUE, TRUE
    PokeScript STAGE_SCRIPT_OWN_POKEMON, 1
    Wait 700
    StopBgm
    SyncWait 2
    PlayBgm SEQ_BGM_MSL_01
    AudienceFocus 0
    LightAdd 0, 0
    LightFollow 0, 0, 2175, 0, -0x28000, 0
```

Each macro is one command of `script_command.c`'s `STAGE_SCRIPT_COMMANDS`, named after its handler as the field's are:
`StageScriptCommand_PokemonMove` is `PokeMove`. Its arguments are 32-bit, in the order the handler reads them, named after the
handler's variables. Pokémon are positions, 0 to 3, or `STAGE_SCRIPT_OWN_POKEMON`, those the script was started for or
that `SetPokeMask` set; a flag the handler compares with `TRUE` or tests is `TRUE` or `FALSE`, as a move's `wait`,
which makes the script wait for it; sequences are `SEQ_*` constants; and fx32 values are written in hex, 0x1000 for 1.
`SyncWait` makes a synced script wait until every synced script waits, so that `Main` and the positions' scripts keep
in step; `PrintMessage` prints a message of the program's `messages.txt` by its line.

The scripts are source, edited by hand. `tools/script/sta_script.py` disassembled them, and writes the macros from
`STAGE_SCRIPT_COMMANDS`; after handlers are renamed, its `sync`, which `sync_handler_names.py` runs too, writes the
macros again and renames the commands in the scripts:

```sh
python3 tools/script/sta_script.py inc include/asm/sta_script.inc
python3 tools/script/sta_script.py disasm SCRIPT OUTPUT.s --program N
python3 tools/script/sta_script.py sync
```

The build assembles each `script.s` as it does the other scripts and gives the binaries to the programs' packer,
which puts each in its archive among the members of other kinds: `configure.py`'s `PACK_SCRIPTS` names, for a
`DATA_PACKS` packer, the scripts of its data directory that it takes with `--scripts`.

## Field scripts

The field scripts, archive `a/0/5/6`, are built from source in `res/field/scripts/<file>.s`, with the macros in
`include/asm/field_script.inc`. Both versions have the same archive. It holds a script file and a map script table for
each zone, and the global scripts, which zones start by their IDs (from 2000 up). A script file starts with the offsets
of its scripts, followed by the scripts and their movement data. A map script table lists the scripts that the zone runs
at points such as its loading. A script names the messages it shows by their IDs (see [Text](data.md#text)),
`MsgPlaceSign 0x8021, BlackCity_Text_...`, and includes the header of their bank, `text/script/<bank>.h`; the comment
above a command still gives the message.

```
L_015C:
    ItemSub ITEM_POKE_BALL, 1, 0x8010
    ItemAdd ITEM_GREAT_BALL, 1, 0x8010
    WorkSetConst 0x8020, 2
    VMReturn
```

A command's handler is `ScriptCommand_<Group>_<Name>`, where `<Group>` is its file, `script_command_<group>.c` (or the file's name
without `event_` for the few outside those), and the command is `<Name>`: `ScriptCommand_Vm_FlagReset` is `FlagReset`, and
`ScriptCommand_Message_InfoMessageClose` `InfoMsgClose`. swan's handlers (`s0024_FlagReset`) take this form too. Handlers that are
still address-named and whose calls only tell the save data they use get its area, such as `AreaNPCCmd_0218`, and the
rest are `Cmd_NNNN`.

Commands from ID 1000 up come from the script plugin, overlays that the zone loads. They take their handler's `<Name>`
once it has one, as the base commands do (`ScriptCommand_BadgeGate_PlayCheck` is `PlayCheck`), with the group in front where
another command has the name already (`BlackTower_GetInfo`, beside other plugins' `GetInfo`), and are `PluginN_CmdNNNN`
until then. A handler that serves commands of two numbers names each with its number, such as `ResetPicks_1023` and
`ResetPicks_1031`. Overlay 12's `SCRIPT_PLUGIN_TABLE` lists the plugins:

| Plugin | Overlays | For | Files named in the overlays |
|---|---|---|---|
| 1 | 50 | Battle Subway: Gear Station and the trains | |
| 2 | 51 | The Royal Unova, the "pleasure boat" of overlay 36's `pleasure_boat.c` | |
| 3 | 52 | Pokémon League: the Elite Four's rooms, whose gimmicks are overlays 122 (Shauntal), 123 (Grimsley), 124 (Marshal), 125 (Caitlin) and 120 (the Champion) | |
| 4 | 53 | Poké Transfer Lab | `field/script_facility/script_facility_script_command_palpark.c` |
| 5 | 54 | Abyssal Ruins | |
| 6, 7 | 55, and 56 or 57 | Pokémon World Tournament | `wbt_*.c` |
| 8 | 58 and 59, with 60 swapped in for the shops | Join Avenue | `field/script_facility/script_facility_script_command_join_avenue.c`, `field/script_facility/script_facility_script_command_medal_info.c`, `field/script_facility/script_facility_script_command_join_avenue_shop.c` |
| 9 | 61 | Black Tower and White Treehollow | |
| 10 | 62 | Pokéstar Studios | `pokewood_*.c` |
| 11 | 63 | Victory Road's badge gates | |
| 12 | 64 | The Plasma Frigate, with its password device | |
| 13 | 65 | Pokémon Centers: Mr. Medal's Medal Rally, and records of link battles | |
| 14 to 16 | 66 to 68 | Not identified yet: 15 has the DNA Splicers and Terrakion, 16 Meloetta's Relic Song and the Swords of Justice | |

Our files take those names where the overlay has them, and otherwise follow them, as `field/script_facility/script_facility_script_command_badge_gate.c`.

Conditions are computed on a stack: `VMStackPush 0x8010`, `VMStackPushConst 0`, `VMStackCmp CMP_EQ`, and then
`VMJumpIf CMP_STACK` jumps if the result is FALSE, past the code that runs when it is TRUE. `VMJumpIf` can also test the
comparison register that `WorkCmpConst` and the other Cmp commands set (`cmpResult` in `system/game/game_vm.h`). The
comparisons are in `include/constants/field_script.h`. Arguments that take a value can take a variable instead: IDs from
`0x4000` are saved event work and from `0x8000` the script's own work, and the scripts write them in hex.

Arguments are written as constants where the handler shows what they are: items, moves, species, abilities and types,
and `MSGFILE_SCRIPT` for the script's own text file. Each command that shows a message has its text as a comment,
from the zone's or the global script's text file in the script message archive (`a/0/0/3`).

The arguments of every command come from its handler. `tools/script/field_command_table.py` follows the reads of the
script in each handler's disassembly: `VM_Read16`, `VM_Read32`, `ScriptReadAny` (a value or a variable),
`ScriptReadVar`, loads through the VM's pc, and the same in the functions the handler calls with the VM. It follows
each value read to the functions it is passed to, and a known function such as `BagSave_AddItem` or
`LoadFieldScriptMessage` tells what the argument is. It writes `tools/script/field_commands.json`, and needs
`dsd dis` output in `build/asm`. Every script file decodes with these arguments.

A script file has the plugin of the zones that use it, or else of the zones that start its scripts. A few global
files get the only plugin whose commands they decode with, and files whose plugin is not known keep plugin commands
as bytes. The Join Avenue shop commands swap one of the plugin's overlays, which changes the arguments of its
commands, and the disassembler follows that.

```sh
python3 tools/script/field_command_table.py tools/script/field_commands.json
python3 tools/script/field_script.py inc include/asm/field_script.inc
python3 tools/script/field_script.py disasm extract/b2_us OUTPUT_DIR
```

The disassembler follows the code from each script. Bytes it does not reach are decoded as code where it ends
cleanly, then as movement data, and otherwise kept as `.byte`: about 2,500 bytes, mostly in global files whose plugin
is not known.

The scripts are source now, edited by hand: their entries are named, so running the disassembler again would lose the
names. An entry is `<Zone>_<Kind>_<What>`: the zone is the file's name (`route_4.s` gives `Route4`, `route_4_16.s`
`Route4_16`), the kind is what starts it (`Npc`, `Sign`, `Bg` for another background event, `Trigger`, `Init` for the
zone's map scripts, `Event` for one that code or another script starts), and the rest says what it does:
`Route4_Trigger_ColressBattle`. A global file, `global_<subject>.s` (`SCRIPTS_GLOBAL_<SUBJECT>`), gives its entries its subject and `Global`
(`Trainer_Global_Talk`), except two that data names: each hidden item, `HiddenItem_<Zone>_<Item>` in `global_hidden_item.s`,
and each item ball, `ItemBall_<Zone>_<Item>` in `global_item_ball.s`, whose flags are named the same way
(`EVENT_FLAG_HIDDEN_ITEM_<ZONE>_<ITEM>`, `EVENT_FLAG_ITEM_BALL_<ZONE>_<ITEM>`). The names came from what runs each
entry in the zones' events and from the messages it shows; where a name is weak, rename it when the script shows more.
Branch labels inside a script keep their offsets (`L_015C`). A script ID is written by its entry's label wherever one names it:
`RTCallGlobal SCRIPT_ID(ItemGet_Global_AddItem)` and the map scripts' `MapScript MAP_SCRIPT_ON_ZONE_INIT, SCRIPT_ID(Route4_Init_WeekdayFlags)`
take `SCRIPT_ID(label)` from `constants/script_ids.h`, which `tools/script/script_ids.py` writes from the files' entry
lists, and the zones' events name them in `"script"` (`"Route4_Trigger_ColressBattle"`), which `event_data.py`
resolves. A label that is the entry of several IDs, as the trainers' shared `Trainer_Global_Start` (3000 + the
trainer), names none. A `RTReserveScript` reserves a script of the zone that the warp after it leads to, so its label
is that zone's, and the few that no warp follows keep their numbers. The map scripts' kinds are `MAP_SCRIPT_*`
(`constants/field_script.h`), after when the code runs them. A movement's actions are `MOVEMENT_*` (`include/constants/movements.h`), named after
the actor action tables of `field/actor/actor_move_data.c`, each with its table's index (`tools/script/test_movements.py` checks them): `Move MOVEMENT_WALK_UP_8F, 2` walks two tiles up. A movement is `<Zone>_Movement_<What>_<Actor>`, after the entry that
first runs it and the actor it moves (`Player`, `Follower`, the NPC's model, or `Npc<id>` for a model without a
name), numbered when there are several: `Route4_Movement_ColressBattle_Player_2`.

Gauntlet's files follow the game's in the lists, so that no file of the game changes its number. Every zone of the
game is disconnected, and has a script file `gauntlet_<zone>.s` (`SCRIPTS_GAUNTLET_<ZONE>`), its map script file right
after it, `init_gauntlet_<zone>.s` (`SCRIPTS_INIT_GAUNTLET_<ZONE>`), and a text bank
`res/text/script/gauntlet_<zone>.txt` (`SCRIPT_TEXT_GAUNTLET_<ZONE>`), and its header names them in place of the vanilla
ones, which stay as they are. Their entries and messages are named as the game's are, after the file:
`GauntletAspertiaGate_Npc_ExitGuard` and `GauntletAspertiaGate_Text_WayClosed`. An empty script file is
`ScriptEntriesEnd` alone, an empty map script file `MapScriptsEnd`, and an empty text bank a file with no line.

A trip, a way of travelling that Gauntlet keeps between two zones, is two Gauntlet scripts: the departure, in the zone
the player leaves, and the arrival, in the zone they reach. The ferry between Virbank City and Castelia City is the
example (`gauntlet_virbank_city_5.s` and `gauntlet_castelia_city_10.s`):

- **The NPC or trigger** that runs the departure is an event of the zone's events file, where vanilla's stood, with
  vanilla's id, model and facing, and no hide flag (`"flag": 0`), so that it is there from a new game.
- **The question**, where an NPC is asked, is one yes or no question of the zone's Gauntlet text bank, in neutral words
  and with no price or story: `ParentActorMessage`, then `YesNoWindow 0x8010`, which sets 0 for Yes and 1 for No.
  No ends the script and leaves the player where they are:

      GauntletVirbankCity5_Npc_FerryAttendant:
          ActorsPauseAll
          SEPlay SEQ_SE_MESSAGE
          ActorSetEyeToEye
          ParentActorMessage MSGFILE_SCRIPT, GauntletVirbankCity5_Text_SailToCastelia, 0, 0
          YesNoWindow 0x8010
          MessageWindowCloseAll
          WorkCmpConst 0x8010, 1
          VMJumpIf CMP_EQ, GauntletVirbankCity5_FerryAttendant_Stay

- **The departure** fades the screen out and plays vanilla's boarding animation where vanilla has one, here the ship's
  3D scene, between `FieldClose` and `FieldOpen`. It then reserves the arrival, by its label, and changes the map to
  vanilla's tile and facing. It tests and sets no flag, variable, item or money:

          FadeOutBlackQ
          BGMFadeOut 30
          FadeWait
          FieldClose
          Call3DDemo 26, 0
          FieldOpen
          RTReserveScript SCRIPT_ID(GauntletCasteliaCity10_Event_ArriveByFerry)
          MapChangeCore ZONE_CASTELIA_CITY_10, 12, 0, 10, 2

      GauntletVirbankCity5_FerryAttendant_Stay:
          FinishAllEvents
          ActorsUnpauseAll
          VMHalt

- **The arrival** is an entry of the destination zone's Gauntlet script file. The zone runs the reserved script on
  arrival by its number in its own file, and the screen stays black until it fades in:

      GauntletCasteliaCity10_Event_ArriveByFerry:
          ActorsPauseAll
          FadeInBlackQ
          FadeWait
          CallPlaceNameDisplay
          FinishAllEvents
          ActorsUnpauseAll
          VMHalt

  Where vanilla's arrival walks the player off a boat, as at Castelia's piers, Liberty Garden and Unity Tower, the
  arrival keeps that walk (`ActorCommandExec 255` with a movement of the file after its `.balign 4, 0`), since the
  tile the player lands on is the boat's.

Where one NPC offers several destinations, as Mistralton's cargo service does (`gauntlet_mistralton_city_3.s`), the
question is a list menu in place of the yes or no: `ListMenuAnchorTopRight 31, 5, 0, 1, 0x8010`, then one
`ListMenuAdd <message>, 65535, <value>` for each destination and one for Cancel, then `ListMenuShow`. The items are
messages of the zone's Gauntlet text bank, the bank of the script that shows the menu. B sets `0xfffe`, so the script
jumps to each destination's departure on its value and to the end on any other. Each departure reserves its own
destination's arrival.

A script goes on after its map change, in the zone it led to (the map change runs as the script's child event), and
the reserved arrival runs once it ends. Unity Tower's elevator (`gauntlet_unity_tower_2.s` and `_3.s`) uses this as
vanilla's does: the departure fades back in, waits for the ride and rings the bell, then the arrival opens the
elevator's door, walks the player out and closes it.

A trip keeps whatever else vanilla's needed to run, in Gauntlet's files. The Anville train (`gauntlet_gear_station_9.s`
and `gauntlet_anville_town.s`) is a global script of vanilla's written again in its two zones. Its animation is the
Battle Subway's plugin (`Tool`), which the station's zones load and Anville Town does not, so the plugin's commands stay
on the station's side. The departure animates the train that the station's two map scripts start (`Tool 34`); without
them `Tool 19` would find no train. A trigger in front of the agent asks the same question, as vanilla's did. Gear
Station's way in and out are scripts too: Nimbasa City's door arrives on a rail of its own, so Nimbasa City's zone init
sets `EVENT_WORK_GEAR_STATION_PLACE_NAME_STATE` and the station's map script condition on it walks the player in, and
its way out is a trigger that walks them out and arrives in Nimbasa City.

Diving needs no arrival script. The engine itself starts the global Dive prompt on the four spots of Undella Bay
above the Abyssal Ruins, and each entrance's way out (`gauntlet_abyssal_ruins.s` and its three siblings) is a trigger
whose `CallDiving 1` surfaces in Undella Bay at the spot that the `FieldSetNextZone` just before it sets. The ruins'
stairs are ordinary trips between their floors. The engine's own ruins rules, the step limit's scripts and
Flash and Strength at the old walls, are switched off in `src/gauntlet/gauntlet_abyssal_ruins.c`.

Clay Tunnel's mine carts (`gauntlet_clay_tunnel.s`, `_2.s` and `_3.s`) are the exception to the hide flag: each ride
has a worker at each end, and only one of the two stands at a time. A ride hides the worker the player talked to and
shows the one at the far end, with vanilla's flags, which the new game's setup sets to their first state, so that a
worker waits wherever a ride leaves the player. Two of Clay Tunnel 3's rides stay inside the zone and change no map:
the worker is swapped (`ActorDelete`, `ActorAdd`) and the player moved (`ActorSetGPosition`) while the screen is faded.
Vanilla also reset all the flags when the player entered Driftveil City, Mistralton Cave or Twist Mountain 6; Gauntlet
does not, which is safe only while a cart is the one way off the caves that carts alone reach (no Escape Rope, Dig,
Teleport or whiteout). Some map changes need no arrival script, since the command fades in itself:
`MapChangeWarpPad` (the Plasma Frigate's pads), `MapChangeQuicksand` (Relic Castle's quicksand, which needs the trigger
under the player for its effect) and `HiddenHollowCallWarpOut` (a Hidden Grotto's way out).

A reserved script that the destination's file does not have runs nothing, so the screen would stay black. The stage
check therefore stops the build at a `RTReserveScript` of a Gauntlet file that names a script by number, that no map
change to a zone follows before the script's `VMHalt`, or whose label is no entry of the Gauntlet script file of the
zone the map change leads to.

Some ways of travelling fade out and back in by themselves and reserve no arrival: the League's statue lift
(`CallLeagueLiftWarp`) and the warp pads (`MapChangeWarpPad`, whose spin out and in lands the player at the tile it
names). A trigger that runs one (`gauntlet_victory_road_2.s`, the Elite Four's pads in `gauntlet_pokemon_league_5.s`
to `_8.s`) keeps vanilla's position and fires on a local work that no script sets, `EVENT_WORK_LOCAL_0A` with value 0,
so that it always fires; locals are 0 on entering a zone. Where a kept mechanism needs its state again when the field
loads, a map script of `init_gauntlet_<zone>.s` does only that, with the same entry in the events file's
`init_scripts`: the Elite Four's rooms keep their stairs closed and their camera once the player has reached the top.
A script that uses the zone's plugin commands says so under its include, as the game's do.

Two gimmicks start scripts of the current zone by number, and so need Gauntlet scripts at exactly those positions of
the zone's file: Castelia's gym (`gimmick_gym_insect.c`) starts entries 1 to 5 of the gym's file and 1 and 2 of its
second zone's, and Nimbasa's roller coaster (`gimmick_roller_coaster.c`) entries 6, 7, 10, 11 and 12. Their Gauntlet
files keep each script at its number, with an entry that nothing starts where one is needed to pad, and say at the top
which numbers are fixed. A ride between the gym and its second zone is no trip: its script changes the map with no
reserve, and the gimmick goes on running the ride in the zone it reaches and starts that zone's end script by number.

Three doorways where vanilla picked the room lead to their rooms in a fixed order instead, the next room each time and
after the last the first again: the Underground Ruins' door (`gauntlet_underground_ruins.s`) to its five chambers, and
the warp pads of Big Stadium's and Small Court's lobbies (`gauntlet_nimbasa_city_3.s`, `_8.s`) to their three and two
rooms. Each remembers its next room in a work of its own, which Gauntlet renamed from an unused one in
`generated/vars.txt`: `EVENT_WORK_GAUNTLET_UNDERGROUND_RUINS_NEXT_CHAMBER` (0x4050),
`EVENT_WORK_GAUNTLET_BIG_STADIUM_NEXT_ROOM` (0x4051) and `EVENT_WORK_GAUNTLET_SMALL_COURT_NEXT_ROOM` (0x4052). Works
from 0x4020 are saved and survive every map change (only 0x4000 to 0x401E are cleared, by
`FieldScript_ResetMapLocalEvents`), and a new game starts them at 0, the first room. Before Gauntlet, nothing in the
game read or wrote these three: no script file, no events file, no data and no C, by name or by number, and none falls
in a range that the code reaches by an index (the actors' graphics works 0x4020 to 0x402F, the Memory Link's 0x4045 to
0x404C, the Monolith's 0x404D, the badge gates' 0x40E4 to 0x40EC). A later Gauntlet work takes another unused one the
same way, after the same search.

The Recruitment scene, the story's first, is the first of Gauntlet's own scenes. A new game starts in the player's
bedroom (`LoadAspertiaCitySpawnInfo`, `system/zone/zone_spawn.c`), and its state is a fourth work of Gauntlet's,
`EVENT_WORK_GAUNTLET_RECRUITMENT_SCENE` (0x4053, found unused by the same search), whose four values are in
`constants/gauntlet_recruitment_scene.h`: not in play (0, a save from before the scene), to be played, went willingly
and taken by force. The new game's setup sets it to be played (`NewGame_Global_GauntletRecruitmentScene`), and the
house's map script condition starts the scene on that value alone, on the first field before the player can move, as
Gear Station's walk-in starts. The scene is two scripts over two map changes, each part a trip: the house's part
(`GauntletAspertiaCity2_Init_RecruitmentScene`) reserves the city's and changes the map to the city's tile of the front
door, with the sound vanilla plays leaving a house; the city's part (`GauntletAspertiaCity_Event_RecruitmentScene`)
opens that door with its own animation and sound (`BMHndAudioVisualAnimPlay`, as vanilla's arrival through a door does),
lets the player and the Musharna out and closes it, and at its end, on its black screen, writes the outcome, sets the
Briefing scene to be played, reserves the lab's arrival and changes the map to the lab, where the Briefing scene goes on
(below). The bedroom's tile and facing are defined once, in `constants/gauntlet_recruitment_scene.h`, for the new game's
spawn and the Briefing scene's end alike. The outcome is written before the map change, so nothing loads with the scene
still to be played, and the house never starts it again. The city's part creates its actors itself (`ActorNew`, with ids
from 224 up as vanilla's scripts give the actors they create: the Musharna 224, the man who talks 225, the one who
watches the Musharna 226, and the men's Krookodile 227, 228 and 229), so the city's events hold none of them and the map
change at its end leaves none behind. Its one question, the men's, is a yes or no: yes records went willingly, no taken
by force, and the designer's switch records went willingly. On no the Krookodile first win a rigged battle,
`CallTrainerBattle` against the trainer `TRAINER_GAUNTLET_RECRUITMENT_SCENE_STRANGER` with the flag 1, which loses
without whiting out or losing money and goes on with the script; Gauntlet's C (`gauntlet/gauntlet_battle.c`, asked by
hooks in `EventTrainerBattleCall_Create` and the battle's return) gives that battle a party of the Musharna alone and
keeps it from being copied back. `tools/gauntlet/test_recruitment_scene.py` plays a new game on the built data, every
way through, and checks that it ends so and that both answers occur.

What the scene leaves behind is said in one place, the macro `RecruitmentSceneEndState` of
`asm/gauntlet_recruitment_scene.inc`: the outcome, then the hide flag of every actor of the scene. The city's part ends
with it, and so does the new game of a ROM built with the designer's switch, `configure.py --skip-recruitment-scene`
(which `./melon-run.sh` passes on), with "went willingly", followed by the Briefing scene's `BriefingSceneEndState`:
that new game starts in the bedroom with control, in the state a player has after both scenes. The switch reaches only
the scripts, as the define `GAUNTLET_SKIP_RECRUITMENT_SCENE`, and build.ninja keeps it when ninja configures again; the
test reads it there, and on that build checks that playing the scene on top of the new game changes nothing that is
saved.

The scene plays at night whatever the console's clock says, and so does the Briefing scene. While either scene's work
says it is to be played, the field's lighting, its lens flare and the props that change with the time of day (Aspertia
City's sky) follow 23:00 instead of the clock (`src/gauntlet/gauntlet_night.c`, asked by `// Gauntlet:` hooks in
`field/map/map.c` and `field/map/map_build_model.c`); nothing else that reads the time of day changes. The lighting
follows the work on every frame, so the city's part expands the end state only once the screen is black, or the player
would see the city turn to day. The designer's switch's new game is never at night, since it never leaves the scene to
be played. `tools/gauntlet/test_recruitment_night.py` checks that the hour is night in every season and lights the
house, the city and the lab as at midnight, and, compiling `gauntlet_night.c` with clang, that the night holds while
either scene is to be played and only then.

The house plays its own theme throughout its part, and the scene's quiet track starts as the player steps outside: a
map change plays the destination's music, and while the work says the scene is to be played, Aspertia City's music
is the quiet track (`src/gauntlet/gauntlet_music.c`, asked by a `// Gauntlet:` hook in `GetZoneBGMOverrideID`,
`system/sound/sound_field_sound.c`, which every choice of a zone's music goes through). The city's part plays no
music until the men come on screen, after the first man's call. The two pieces of music are single values,
`RECRUITMENT_SCENE_QUIET_BGM` and `RECRUITMENT_SCENE_TENSE_BGM` in `constants/gauntlet_recruitment_scene.h`. Every box
waits for a key with the advance sound: a text ending on `{be01}`, or `MessageWaitAdvance` after it (`LastKeyWait`
waits silently). The Musharna's cry in the house is a balloon on it; its cry in the city shows its line in the box of
a cry (`ScreamMessage`, as vanilla's Dreamyard shows the Latios and Latias). The player's own lines outside are
balloons on the player (actor 255) with no name, which vanilla never shows.

The scene's actors are zone events that stand in place before the first fade-in, each hidden by a flag of Gauntlet's
own, which a new game leaves clear and `RecruitmentSceneEndState` sets. These are Gauntlet's first flags, renamed in
`generated/flags.txt` from unused ones after the same search as the works, by name, hex and decimal, in every script,
events file, C file and header: the house's Mom, Dad and Musharna are `EVENT_FLAG_GAUNTLET_HIDE_RECRUITMENT_SCENE_MOM`
(0x67), `_DAD` (0x68) and `_HOUSE_MUSHARNA` (0x6B). Their events in `res/field/events/aspertia_city_2.json` run no
script, since the player never has control while they stand. Dad's sprite is the one value of his event's `"model"`;
`.scratch/recruitment-scene/dad-candidates.png` shows the unnamed sprites to choose from.

The Briefing scene, the story's second, follows the Recruitment scene's fade to black, on the upper floor of Fennel's
old lab in Striaton City (`ZONE_STRIATON_CITY_4`, `gauntlet_striaton_city_4.s` and its text bank). Its state is a fifth
work of Gauntlet's, `EVENT_WORK_GAUNTLET_BRIEFING_SCENE` (0x4054, found unused by the same search), whose three values
are in `constants/gauntlet_briefing_scene.h`: not in play (0, a new game and a save from before the scene), to be played
and played. The Recruitment scene's end sets it to be played on its black screen; the scene is the lab's reserved
arrival (`GauntletStriatonCity4_Event_BriefingScene`), which only that end reserves, so the lab has no map script for it
and no state of the work starts it. The player arrives beside the stairs without control, and the lab fades in from
the city's black (`FadeInBlack`). The spec's line 0, "Hours later..." in a box over black, is dropped: it turned the
master brightness's black into the field's brightness blend, under which vanilla's Route 21 shows a box, but in the
user's emulator run the screen stayed black there, the box waiting for a key. The scene ends, after the Musharna's last cry, with one shake of the camera (`EvCameraShake`, mostly vertical, its strength
`BRIEFING_SCENE_SHAKE_STRENGTH`) and a slow fade of both screens' master brightness to white (`FadeEx` on
`BRIEFING_SCENE_FADE_BOTH_WHITE` with `BRIEFING_SCENE_DIVE_FADE_SLOWNESS`) with the music fading out alongside
(`BGMFadeOut`). On the white screen it writes `BriefingSceneEndState` (`asm/gauntlet_briefing_scene.inc`: the work
played; the scene's actors are ones it creates, so none needs a hide flag), reserves the bedroom's arrival and changes
the map to the bedroom's tile; the arrival (`GauntletAspertiaCity2_Event_ArriveAfterBriefingScene`) fades in from white
and gives the player control, with nothing said. The Recruitment scene's outcome is never overwritten.

The scene creates its cast on the black screen (`ActorNew`, ids from 224 up as the city's part gives them): the
Musharna 224, the man who announces the player 225, the one who remarks on how they came 226, Alder 227, Burgh 228 and
Fennel 229, whose sprite is the single value `BRIEFING_SCENE_FENNEL_OBJ_CODE`. Alder, Burgh and Fennel stand in place at
the fade-in (at the east window with his back to the room, by the desk and at the console). The men, the player and the
Musharna wait hidden on the stairs' tile, which is not walkable, and come up them one after another, each shown there as
the one ahead steps off, as anyone arriving by stairs does; the men leave by stepping back onto it, each with the
stairs' sound (`SEQ_SE_KAIDAN`), and are hidden there. Every line is a balloon on its speaker (the position 0, placed by
the engine), and the Musharna's two cries are balloons on it with its cry (`PVPlay`). The outcome is read where the
arrival and the apology differ, for where Burgh walks from at the slip (from between Alder and the player, or from the
desk) and for Fennel's line about consent (54 or 55); a value that is neither outcome counts as went willingly. There is
no yes or no window and no menu. While the scene is to be played the night holds and the lab's music is silence
(`BRIEFING_SCENE_LAB_BGM`, `gauntlet/gauntlet_music.c`), and afterwards the lab plays the town's theme from its header.
Within the scene the script changes the music three times, each piece a single value of the same header: `BGMPlay
BRIEFING_SCENE_EXPLANATION_BGM` before line 18, `BGMPlayEx BRIEFING_SCENE_SLIP_BGM, BRIEFING_SCENE_SLIP_FADE_FRAMES`
(silence over a fade of no frames, so the music stops dead) before line 41, and `BGMPlay BRIEFING_SCENE_DIVE_BGM` before
line 53. `BGMPlay` itself fades the piece before it out over 6 frames. `tools/gauntlet/test_briefing_scene.py` plays a
new game through both scenes on the built data, every way through, and asks the compiled music C for the lab's music.

Debug mode is the designer's way into a strong-party test ground, the Debug island ([Stages](stages.md)), and comes
before both scenes. The intro asks "Enter debug mode?" right after its fade-in, before the gender selector
(`sScriptStart`, `demo/intro/intro_script.c`): a message with nobody on screen (`INTRO_COMMAND_MESSAGE`) and the
intro's own yes or no menu (`INTRO_COMMAND_YES_NUMBER`), the cursor on Yes and B meaning No. The question and the
name "Debug" are the last two lines of the opening's text bank (`GameStart_Text_EnterDebugMode`,
`GameStart_Text_Debug`), since the dead rival branch of `title_game_start.c` names a line of it by number. No clears
the message and opens the gender selector as before. Yes sets the gender to a girl's with no selector, sets the result
`INTRO_RESULT_DEBUG_MODE`, waits for the save data ("Creating save data. Please wait..." only if it isn't created yet)
and fades the music and both screens out. The new game's proc, on that result, runs neither the name entry nor the
intro's second run: it names the player Debug, gives the rival the name Hugh as in any new game, and, as it copies the
player into the save, sets Gauntlet's flag `EVENT_FLAG_GAUNTLET_DEBUG_MODE` (0x6C, renamed in `generated/flags.txt`
from an unused saved flag after the same search as the works) there (`GauntletDebugMode_Start`). The field's event work
is that block of the save itself (`GameData_Create` points at it, and only the new game's `SaveControl_InitNewGame`
clears it), so the flag reaches the first field with nothing carried alongside the game system's start, and it stays
set for good, saved and continued like any other flag: it is what later debug features test.

The first field asks Gauntlet's C (`src/gauntlet/gauntlet_debug_mode.c`, in overlay 12, which the game keeps loaded
from boot) twice: where a new game starts, through a `// Gauntlet:` hook in `EventFieldFirst_Create`
(`field/event/event_map_change.c`), the island's start in `constants/gauntlet_debug_mode.h` for a Debug mode game and
the bedroom otherwise; and which setup script to run, through one in `FieldScript_CallPlayerInitSetup`
(`field/script/script_system.c`): `NewGame_Global_Start` otherwise and `NewGame_Global_DebugModeStart`, the fourth
entry of `global_new_game.s`, for a Debug mode game, by their `SCRIPT_ID` from `constants/script_ids.h`. Both run
`NewGame_Global_CommonStart`, vanilla's hidden actors and survey answers and the starting money, and then Gauntlet's
starting state, every Fly destination, the Running Shoes and the menu's Pokémon entry. The normal setup gives the
placeholder party between the two (`NewGame_Global_GauntletPlaceholderParty`, the three starters and the field moves
they know), in the order it always had; the Debug mode setup gives no Pokémon and leaves both scenes as their ends leave them (`RecruitmentSceneEndState RECRUITMENT_SCENE_WENT_WILLINGLY`
and `BriefingSceneEndState`, as the designer's switch does), so neither scene starts nor lights the field as night
anywhere it flies. The normal setup is otherwise unchanged, and the designer's switch is independent of Debug mode.

A Debug mode game's party, the debug party, is built in C, since script commands cannot set a nature or EVs: right
after the setup script, the same hook asks `GauntletDebugMode_GiveNewGameParty`, which for a Debug mode game alone adds
a Pokémon of each of Debug mode's six sets, in their order (Arcanine, Nidoking, Milotic, Flygon, Snorlax, Sableye), as
the player's own (their ID and met data, so that they obey), Flygon knowing Fly in place of its set's Fire Punch. The
six sets are one table in `src/gauntlet/gauntlet_battle.c`, in ARM9 main so that the first field and a battle's setup
can both reach it, indexed by the `DEBUG_SET_*` of `constants/gauntlet_debug_mode.h`, and
`GauntletBattle_NewDebugSetPkm` makes a Pokémon of one: level 50, every IV 31, its four moves with full PP, its item,
its ability set directly by `PKM_PARAM_ABILITY` with `PKM_PARAM_HIDDEN_ABILITY` for a hidden one (Nidoking's Sheer
Force and Sableye's Prankster), its nature and EVs, and its stats calculated from them. The Sparring Pokémon are made
by the same function. `gauntlet_battle.c` has a zero-length `.rodata` range in ARM9 main's `delinks.txt` for the table,
at the start of `ui_text_speed.c`'s: at the start of `battle_setup.c`'s, where its `.text` range was, dsd found a cycle
in the link order.

The Sparring Pokémon are what there is to fight on the island ([Stages](stages.md)): six NPCs, one of each set, each
running its entry of `gauntlet_debug_island.s`, which puts its set's index (`DEBUG_SET_*`) and its species in the
script's own variables 0x8000 and 0x8001 and goes on to one shared script. That plays the species' cry, asks "Fight
{species}?" (`GauntletDebugIsland_Text_Fight`, the species' name by `WordSetPokemonSpecies`) with a yes or no question,
and on No ends with nothing changed. On Yes it copies the set's index into a sixth work of Gauntlet's,
`EVENT_WORK_GAUNTLET_SPARRING_SET` (0x4055, renamed in `generated/vars.txt` from an unused saved work after the same
search as the works above), and fights `CallTrainerBattle TRAINER_GAUNTLET_SPARRING, 0, 1`, the flag 1 losing without
whiting out or losing money, then `CallTrainerBattleEnd` and `PokemonPartyRecoverAll`, which heals the party's HP,
status and PP with no animation, won or lost; the player stays on their tile. The script sets and tests no defeated
flag, so the same fight starts again at once, and never moves or hides the NPC. The Sparring trainer is a trainer slot
of Gauntlet's, `TRAINER_GAUNTLET_SPARRING`, renamed from the unused `TRAINER_NO_DATA_617`
(`res/trainers/data/gauntlet_sparring.json`): named "Sparring", an Ace Trainer, a single battle with no items, no
prize money (`money` 0) and no reward, and the Champion's AI flags (basic, attack evaluation and expert), with a
stand-in party of one level 50 Arcanine. Gauntlet's battle C replaces that party: the setup hook in
`EventTrainerBattleCall_Create` asks `GauntletBattle_SetParties`, which for this trainer reads the work and gives the
trainer's side the one Pokémon `GauntletBattle_NewDebugSetPkm` makes of that set, so the Sparring Flygon keeps Fire
Punch. The player's party is the player's own and is copied back after the battle as after any; Gauntlet gives no EXP
and no EVs anywhere. The battle opens as a trainer's does, with "Ace Trainer Sparring would like to battle!", which
the user accepted for the trainer AI, the lack of catching and running, and the no-whiteout flag that it brings.
`tools/gauntlet/test_sparring_pokemon.py` reads the island's built events and plays each Sparring Pokémon's built script
along every way, the battle both won and lost, and, compiling the battle C with clang, checks the opponent it builds
for each set.

The Move Maestro's prototype stands on the island too (`.scratch/move-maestro-prototype/spec.md`), a seventh NPC
with Alder's field sprite as a stand-in, running `GauntletDebugIsland_Npc_MoveMaestro`: he turns to the player and
says "Let me show you what a move can become." (`GauntletDebugIsland_Text_MoveMaestroHello`), the box closes, and
`FieldSubscreenChange SCRIPTED_SUBSCREEN_GAUNTLET_MOVE_MAESTRO` (1, in `constants/gauntlet_move_maestro.h`) fades the
bottom screen to his menu while the island stays on the top screen; then `FieldSubscreenReturn` fades it back to
the field's default bottom screen and he says "Come back when you've decided." (`..._MoveMaestroGoodbye`). Both lines
are placeholders. The script sets, gives and changes nothing, so he can be talked to again at once. His menu is a
fourteenth screen of the field's bottom-screen table, `FIELD_SUBSCREEN_ID_GAUNTLET_MOVE_MAESTRO`, after the game's
thirteen so that each keeps its number, and the second entry of `SCRIPTED_SUBSCREEN_LUT`, the list that
`FieldSubscreenChange`'s index chooses from, whose first, the save report, keeps its 0; there is no new script
command. `FieldSubscreenChange` returns once the new screen has faded in, so one hook marked as Gauntlet's in its
event, `EventFieldSubscreenChange_Callback`, waits until `FieldSubscreen_GauntletMoveMaestro_IsOpen` says the menu is
closed: the script, and so the player, stay put meanwhile, nothing in the save is used for it, and every other
change of the screen is as before. The screen's code is `src/gauntlet/gauntlet_move_maestro_screen.c`, in overlay 36
with the table, which calls it through three small functions of `menu_subscreen.c`, so it loads no overlay; it takes
buttons and touch only once the bottom screen has faded in (the table calls it with `acceptsInput` only when it is
idle, and not at all while it fades out), and closes on B or its Back button with the cancel sound.
`tools/gauntlet/test_move_maestro.py`
reads the island's built events and plays his built script along every way: a seventh NPC with Alder's sprite where
the spec puts him, a message, the change to his screen, its return and a second message in that order, and nothing
but talking and the screen's two commands, so no battle, item, Pokémon, flag, work or map change.

The menu opens on the moves on offer, which `sOffers` in `src/gauntlet/gauntlet_move_maestro.c` lists, Flamethrower
then Surf, and which nothing else names: that file, with no graphics in it, says what is on offer and reads a Base
move's numbers (`GauntletMoveMaestro_ReadBaseMove`: type, category, power, accuracy, PP, priority, target, and the
condition inflicted with its chance) from the game's move data with `PML_MoveGetParam` each time the panel is drawn.
Step one shows the moves and nothing else: under the title "Choose a move." (`..._MoveMaestroChooseMove`), each move
is a card like the game's own move buttons, two to a row and up to eight, holding only the move's name, from
`TEXT_BANK_MOVE_NAMES`, and the game's type and category icons, sprites of the common menu archive. A card is drawn in
its move's type's colours: the cards' tiles index colours 5 to 10 of the type's background palette, which the screen
loads to one sub BG palette bank a card from bank 3, and the card under the cursor is drawn with the cursor's tiles,
an orange border with a yellow ring inside it. The D-pad moves the cursor through the game's `CursorMove` with
`SEQ_SE_SELECT1`, on presses and repeats, across a row of cards and up and down their columns, and stops at the ends as
the field's lists do; touching a card highlights it the same way and chooses it as A does. No number, description or
panel is shown until a move is chosen. The step's text windows are made for each step, since step two's fill the text
layer: step one's are the header's and one a card, 120 tiles for two cards. Behind the cards the
highlighted move's type drifts, flames up for Fire and waves across for Water, and a change of type cross-fades: the
old background is copied to BG3 where it was and the new one comes in on BG2 over it with the sub engine's alpha blend,
in 16 steps over 8 of the field's frames, about a quarter of a second. The screen's four layers share their tiles from
0: the panels' and the backgrounds' take the first 160 tiles, which the text layer's windows are kept out of, the
windows the next 608, and the four screens the last 8 KB of the field's 32 KB. `tools/gauntlet/test_move_maestro_menu.py`
compiles `gauntlet_move_maestro.c` for this computer against move data stubbed from `res/moves` and checks the moves on
offer and their numbers, and checks the screen's layout constants, text colours, panel tiles and Back button against
the approved mock-ups (`tools/gauntlet/move_maestro_mockup.py`) and `res/gauntlet/move_maestro/panels.json`.

A on a move, with `SEQ_SE_DECIDE1`, opens its Move variants, which `sVariants` in the same file lists, the one table of
them: the spec's seven placeholder examples, four for Flamethrower and three for Surf, which inflicts nothing and so has
no Effect variant. A Move variant names its move, its kind (`GAUNTLET_MOVE_MAESTRO_KIND_*`), the Base move's numbers it
changes as bits of `changes` (power, accuracy, PP, priority, the condition's chance) with their new values, what it does
to the user's HP in percent (`userHp`, lost below 0 and healed above), its description, a line of the island's text
bank, and its price in Heart Scales; a number it does not name stays the Base move's, read from the move data. Step two
replaces the cards with a list of the kinds' names, with the cursor on the first, the price panel under it, the move's
name in the header with its type and category icons, and the panel of its data: a label and a value a row for power,
accuracy, PP, priority, target ("One target", "All adjacent") and side effect ("Burn 10%", or "None"), and the Move
variant's description across the bottom. The labels, the targets', conditions' and numbers' lines and "None" are lines
of the island's text bank, `gauntlet_debug_island.txt`, loaded from C as `SCRIPT_TEXT_GAUNTLET_DEBUG_ISLAND`. The
background stays the move's. `GauntletMoveMaestro_CompareVariant` is the comparison, apart from any drawing: from the Base
move and a Move variant it gives the Move variant's numbers and a verdict for each row of the panel
(`GAUNTLET_MOVE_MAESTRO_ROW_*`), unchanged, better or worse for the player. More power, accuracy, PP and priority and a
higher chance of the condition are better, a move that never misses beats any chance, and HP given to the user is better
and HP taken worse; no Move variant changes the type, the category, the target or the condition. The panel draws only
what it says: an unchanged row is one value in the normal colour, and a changed one the Base move's value, an arrow and
the Move variant's value, green where better and red where worse (colours of the screen's own palette), the effect's new
value its chance alone ("Burn 10% → 50%"). The user effect is a line of its own under the rows, "User loses 10% HP" in
red or "User heals 10% HP" in green. The price reads "Price"
and "×3" beside the Heart Scale's own item icon, loaded from the item icon archive as the game's menus load an item's,
to the sub engine's fourth OBJ palette. A, or a touch, on a Move variant plays `SEQ_SE_DECIDE1` and does nothing else;
B, with `SEQ_SE_CANCEL1`, goes back to the cards with the cursor on the move it left, and B there closes the menu. The
Back button in the top right corner does what B does in both steps: a small plate as high as the header's icons and
level with them, inside the header's band, it is one more position of the `CursorMove`, after the step's cards or rows,
touched on the plate it draws (`MOVE_MAESTRO_BACK_PLATE_*`, the plate of `panels.json`) and linked to nothing, so the
D-pad never lands on it, and the buttons and touch can be mixed freely since they drive the one cursor. Step two's
windows take 581 of the text layer's 608 tiles. `test_move_maestro_menu.py` runs the comparison on
the seven examples with the moves' real values and checks each row's verdict, the prices, the kinds and how many each
move has, that every Move variant changes a row, that the verdicts follow the move data, and that the Move variants'
words are the mock-ups'.

New Gauntlet files in overlay 36 are zero-length ranges of its `delinks.txt`, and dsd's sort of the link order is
fragile around them: a second such range beside the screen's, or at most other boundaries where `.text` and `.rodata`
meet, gives a link-order cycle or a "mixed section order" error elsewhere. `gauntlet_move_maestro.c` sits between
`actor_g3d_obj.c` and `actor_rail_actor.c`, one of the boundaries where dsd accepts it; trying each boundary in turn with
`dsd json delinks` is how it was found.

A build for players does not ask the question: `configure.py --no-debug-mode`, off by default, compiles the intro's
scripts with `GAUNTLET_NO_DEBUG_MODE` (`GAUNTLET_NO_DEBUG_MODE_SOURCES` in `configure.py`, so that only they compile again when
the option changes), whose `sScriptStart` then fades in straight to the gender selector as it did before Debug mode.
No script of the intro leads to `INTRO_SCRIPT_DEBUG_MODE`, so the intro never sets `INTRO_RESULT_DEBUG_MODE`, the new
game's proc never sets the Debug mode flag, and the first field never reaches the island or the Debug mode setup. The
island's zone, its files, the Debug mode setup and the Sparring slot stay in the ROM, out of reach. A save of a Debug
mode game continued on such a ROM would still be on the island with its party, which nothing guards against. The option
is kept when the build configures itself again, `melon-run.sh` passes it on as it does every flag of `configure.py`,
and it is independent of the designer's switch: a ROM may be built with either, both or neither.
`tools/gauntlet/test_no_debug_mode.py` compiles the intro's scripts with clang with and without the define, walks them
from the opening along every jump and both answers, and checks that the built ROM's intro asks the question only
without the option. Every test of `tools/gauntlet` passes on a build of either kind; none skips for this option.

`tools/gauntlet/test_debug_mode.py` traces the Debug mode setup in the built script and, compiling the C with clang,
checks which setup and spawn it chooses by the flag, that starting Debug mode sets that flag alone, that each of the
table's sets is the spec's, and that a Debug mode game gets the six with Fly for Flygon's Fire Punch and a normal game
none; the new game's own tests check, unedited, that the normal new game did not move.

Starting a script that its file doesn't have runs nothing. The game finds a script by adding its index to the file's
start and jumping by the offset it reads there, with no bounds check, so on an empty file it would run whatever bytes
follow. `FieldScript_CreateVM` asks `GauntletScript_HasEntry` (`src/gauntlet/gauntlet_script.c`) first, which walks
the file's entry table to its end mark, or to where its first script starts in a file without the mark
(`global_hidden_item.s`), within the file's length; for a script the file doesn't have, the VM stops before its first
command and the event that started it ends. The check reads the mark as an entry's low 16 bits, so the field scripts'
packer, `tools/gauntlet/script_pack.py` in place of `narc.py`, stops the build with the file and the label at an entry
whose offset has `0xFD13` as its low 16 bits; moving the script by a few bytes fixes it. Their tests are
`.venv/bin/python -m unittest tools.gauntlet.test_script_entry tools.gauntlet.test_script_pack`; the first compiles the
check with clang for the computer it runs on and needs a build for its test over every assembled script file.

A name that nothing defines stops the build too. The assembler takes an unknown name, a misspelled message, label,
`ZONE_` constant or `SCRIPT_ID(label)`, for a symbol that a linker would resolve, and objcopy writes 0 in its place,
with no warning. So before objcopy, the build runs `tools/gauntlet/script_symbols.py` on each Gauntlet script file's
object, which prints each undefined name with the file and stops (`tools.gauntlet.test_script_symbols`).

`tools/gauntlet/disconnect_zone.py ZONE...` disconnects zones (`ZONE_ASPERTIA_CITY_2` or `aspertia_city_2`), and
`disconnect_zone.py --all` every zone of the game; it is how a zone becomes a blank canvas. Every zone of the game was
disconnected with `--all` on 2026-11-30, so it is for a zone that comes back vanilla, as from a merge. For each zone it
creates the three Gauntlet files where they are missing, empty, and lists them where they are not listed, at the end of
the lists with the map script file right after the script file; it points the header at the Gauntlet script file and
text bank, and sets its `encounters` to `null`, leaving the encounter table's file as it is; and it empties the zone's
events but for its warps and the NPCs and background events that run a global script that
`res/gauntlet/global_scripts.json` marks with `keep`. No trigger or map script is left. A script marked
`"keep": "as vanilla"` keeps its events exactly as vanilla has them, id included: the Strength boulders, whose saved
positions are found by zone and NPC id, the building elevators and the Hidden Grottoes' entrances. One marked
`"keep": "with id 0"`, the nurse, keeps her NPC with id 0 and nothing else changed, since the whiteout's healing scene
finds her by her tile. Files that exist and are listed, as Stage 1's reserved ones, are used as they are. It never
changes the vanilla script file, text bank or encounter table. A zone whose header already names its Gauntlet files is
left alone, encounters included, so running it again keeps what Gauntlet has put in the zone. A zone's gimmick is not an
event, so it is left too, and the command says so. It checks every zone it is given before it changes anything, and
stops with a message, changing nothing, at a zone that does not exist, a header that names one of its two Gauntlet
files, a map script file listed apart from its script file, or kept NPCs that would share an id. What it kept, removed
and renumbered is printed per zone, with a count of the zones at the end when it was given several, and a warp out of
the stage is left for the stage check below to list. Its tests are
`.venv/bin/python -m unittest tools.gauntlet.test_disconnect_zone`.

A Gauntlet stage is declared in `res/gauntlet/stages/<stage>.json`: its name, its zones and its exit, the one warp
(a zone and its index in the zone's `warps`) that leaves it (`stage.schema.json`). `tools/gauntlet/stage_check.py`
lists, by stage or "Outside any stage", zone and reason, what keeps any zone of the game from being a blank canvas: a
header naming a script file or text bank other than the zone's Gauntlet ones, or an encounter table, and an event
running a script that is neither an entry of the zone's `gauntlet_<zone>.s` nor one of the global scripts that
`res/gauntlet/global_scripts.json` allows, a departure whose reserved script is no entry of the zone it leads to
(above), and a zone whose gimmick's C starts its scripts by number (Castelia's gym rides, Nimbasa's roller coaster)
whose Gauntlet script file has no entry at one of those numbers; and, for a stage's zones, a warp out of the stage that
is not its exit and a zone listed in two stages. It exits with 1 when anything is listed, and the build runs it before
the ROM, so a zone that regains vanilla content stops the build. [Gauntlet's stages](stages.md) has the steps that make
a stage, and the check's details. `tools/gauntlet/events_census.py` reads the built events archive back and counts every
zone's events by the script each runs (`--zones` lists them zone by zone), to see what the ROM holds.
