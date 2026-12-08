#include "asm/field_script.inc"
#include "constants/gauntlet_debug_mode.h"
#include "constants/gauntlet_move_maestro.h"
#include "text/script/gauntlet_debug_island.h"

    ScriptEntry GauntletDebugIsland_Npc_SparringArcanine
    ScriptEntry GauntletDebugIsland_Npc_SparringNidoking
    ScriptEntry GauntletDebugIsland_Npc_SparringMilotic
    ScriptEntry GauntletDebugIsland_Npc_SparringFlygon
    ScriptEntry GauntletDebugIsland_Npc_SparringSnorlax
    ScriptEntry GauntletDebugIsland_Npc_SparringSableye
    ScriptEntry GauntletDebugIsland_Npc_MoveMaestro
    ScriptEntriesEnd

// The six Sparring Pokémon, one of each of Debug mode's sets. Each says which set it is and its species, in the
// script's own variables 0x8000 and 0x8001, and asks the same question
GauntletDebugIsland_Npc_SparringArcanine:
    WorkSetConst 0x8000, DEBUG_SET_ARCANINE
    WorkSetConst 0x8001, SPECIES_ARCANINE
    VMJump GauntletDebugIsland_Sparring

GauntletDebugIsland_Npc_SparringNidoking:
    WorkSetConst 0x8000, DEBUG_SET_NIDOKING
    WorkSetConst 0x8001, SPECIES_NIDOKING
    VMJump GauntletDebugIsland_Sparring

GauntletDebugIsland_Npc_SparringMilotic:
    WorkSetConst 0x8000, DEBUG_SET_MILOTIC
    WorkSetConst 0x8001, SPECIES_MILOTIC
    VMJump GauntletDebugIsland_Sparring

GauntletDebugIsland_Npc_SparringFlygon:
    WorkSetConst 0x8000, DEBUG_SET_FLYGON
    WorkSetConst 0x8001, SPECIES_FLYGON
    VMJump GauntletDebugIsland_Sparring

GauntletDebugIsland_Npc_SparringSnorlax:
    WorkSetConst 0x8000, DEBUG_SET_SNORLAX
    WorkSetConst 0x8001, SPECIES_SNORLAX
    VMJump GauntletDebugIsland_Sparring

GauntletDebugIsland_Npc_SparringSableye:
    WorkSetConst 0x8000, DEBUG_SET_SABLEYE
    WorkSetConst 0x8001, SPECIES_SABLEYE
    VMJump GauntletDebugIsland_Sparring

// A Sparring Pokémon cries and asks whether to fight it. Yes leaves its set in EVENT_WORK_GAUNTLET_SPARRING_SET, from
// which Gauntlet's C builds the Sparring trainer's one Pokémon in place of its stand-in party
// (gauntlet/gauntlet_battle.c), and fights it with the flag 1, which loses without whiting out or losing money. Won or
// lost, the party is then healed with no animation, and the player stands where they stood. No trainer's defeated flag
// is set or tested, so the same fight can start again at once; the Pokémon is never moved or hidden
GauntletDebugIsland_Sparring:
    ActorsPauseAll
    PVPlay 0x8001, 0
    WordSetPokemonSpecies 0, 0x8001
    // "Fight {species}?"
    ParentActorMessage MSGFILE_SCRIPT, GauntletDebugIsland_Text_Fight, 0, 0
    PVWait
    // 0 for Yes, 1 for No
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletDebugIsland_Sparring_End
    WorkSet EVENT_WORK_GAUNTLET_SPARRING_SET, 0x8000
    CallTrainerBattle TRAINER_GAUNTLET_SPARRING, 0, 1
    CallTrainerBattleEnd
    PokemonPartyRecoverAll
GauntletDebugIsland_Sparring_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The Move Maestro's prototype, with Alder's sprite as a stand-in (.scratch/move-maestro-prototype/spec.md): he turns
// to the player and says one line, and the bottom screen fades to his menu (gauntlet/gauntlet_move_maestro_screen.c)
// while the island stays on the top screen. FieldSubscreenChange waits until the menu is closed, then
// FieldSubscreenReturn fades the bottom screen back and he says a second line. Nothing is set, given or changed, so he
// can be talked to again at once
GauntletDebugIsland_Npc_MoveMaestro:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    // "Let me show you what a move can become."
    ParentActorMessage MSGFILE_SCRIPT, GauntletDebugIsland_Text_MoveMaestroHello, 0, 0
    LastKeyWait
    ActorMessageClose
    FieldSubscreenChange SCRIPTED_SUBSCREEN_GAUNTLET_MOVE_MAESTRO
    FieldSubscreenReturn
    // "Come back when you've decided."
    ParentActorMessage MSGFILE_SCRIPT, GauntletDebugIsland_Text_MoveMaestroGoodbye, 0, 0
    LastKeyWait
    ActorMessageClose
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
