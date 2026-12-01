#include "asm/field_script.inc"

// Script plugin 3, from the zones that use this file

    ScriptEntry GauntletPokemonLeague5_Trigger_RoomChange
    ScriptEntry GauntletPokemonLeague5_Trigger_WarpPad
    ScriptEntry GauntletPokemonLeague5_Init_Load
    ScriptEntry GauntletPokemonLeague5_Init_ShowPad
    ScriptEntriesEnd

// Shauntal's room, with nobody in it. The stairs up from the door are a rail; near their top this trigger disables
// the rail's lines back down and sets the camera of the top of the room, where the player steps onto the grid, as
// vanilla's PokemonLeague5_Trigger_ShauntalRoomChange does. Vanilla's also opens the wall with the member's actor
// (CallShauntalRoomChangeEvent) and plays two models (CallShauntalModels6And9Event), which the empty room doesn't
// need. With the stairs closed, the pad is the way out, and it always works
GauntletPokemonLeague5_Trigger_RoomChange:
    ActorsPauseAll
    DisableRailLines 1
    SetCamera 1
    WorkSetConst EVENT_WORK_LOCAL_01, 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The pad back to the plaza, which vanilla arms only once Shauntal is beaten
GauntletPokemonLeague5_Trigger_WarpPad:
    ActorsPauseAll
    MapChangeWarpPad ZONE_POKEMON_LEAGUE_2, 31, 48, 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// When the field loads again in the room, such as after the menu, the top of the room keeps its camera and the stairs
// stay closed, as vanilla's PokemonLeague5_Init_SetCamera keeps them; the pad glows
GauntletPokemonLeague5_Init_Load:
    WorkCmpConst EVENT_WORK_LOCAL_01, 1
    VMJumpIf CMP_NE, GauntletPokemonLeague5_Load_ShowPad
    DisableRailLines 1
    SetCamera 1

GauntletPokemonLeague5_Load_ShowPad:
    BMAnimPlayLoop 7, 18, 8
    VMHalt

// The pad glows as an armed pad does in vanilla, whose map scripts play its loop once Shauntal is beaten
GauntletPokemonLeague5_Init_ShowPad:
    BMAnimPlayLoop 7, 18, 8
    VMHalt
    .balign 4, 0
