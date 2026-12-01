#include "asm/field_script.inc"

    ScriptEntry GauntletPokemonLeague3_Bg_LiftUp
    ScriptEntriesEnd

// The way back up from the bottom of the lift to the plaza, which vanilla doesn't have: its background event here
// says "It seems you can't go back until you win" (PokemonLeague3_Bg_NothingHappens). The player warps to the plaza
// where the Elite Four's pads land them (PokemonLeague5_Trigger_WarpPad), with the pads' spin out and in, which fades
// out and in by itself, so no arrival script is reserved
GauntletPokemonLeague3_Bg_LiftUp:
    ActorsPauseAll
    MapChangeWarpPad ZONE_POKEMON_LEAGUE_2, 31, 48, 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
