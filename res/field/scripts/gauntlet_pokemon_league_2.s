#include "asm/field_script.inc"

    ScriptEntry GauntletPokemonLeague2_Bg_Statue
    ScriptEntriesEnd

// The statue in the middle of the plaza takes the player down to the Champion's side, with no condition: vanilla's
// PokemonLeague2_Bg_Statue needs all four of the Elite Four beaten first. CallLeagueLiftWarp turns the camera, lowers
// the lift, changes the map to ZONE_POKEMON_LEAGUE_3 and fades back in itself, so no arrival script is reserved.
// Vanilla's lift rising into place as the player enters the plaza (PokemonLeague2_Event_LiftAnimation, which a flag
// that the League's outside sets starts) is not kept: the lift stands in place without it
GauntletPokemonLeague2_Bg_Statue:
    ActorsPauseAll
    CallLeagueLiftWarp
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
