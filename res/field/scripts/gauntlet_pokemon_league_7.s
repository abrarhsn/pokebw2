#include "asm/field_script.inc"

// Script plugin 3, from the zones that use this file

    ScriptEntry GauntletPokemonLeague7_Trigger_RoomChange
    ScriptEntry GauntletPokemonLeague7_Trigger_WarpPad
    ScriptEntry GauntletPokemonLeague7_Init_Load
    ScriptEntry GauntletPokemonLeague7_Init_ShowPad
    ScriptEntriesEnd

// Marshal's room, with nobody in it. The stairs up from the door are a rail; near their top this trigger disables
// the rail's lines back down and sets the camera of the top of the room, where the player steps onto the grid, as
// vanilla's PokemonLeague7_Trigger_MarshalPlatform does. Vanilla's also steps the player back, plays the room's
// models and lowers the member on a platform with the member's actor (CallMarshalPlatformEvent), which the empty
// room doesn't need. With the stairs closed, the pad is the way out, and it always works
GauntletPokemonLeague7_Trigger_RoomChange:
    ActorsPauseAll
    DisableRailLines 3
    SetCamera 3
    WorkSetConst EVENT_WORK_LOCAL_01, 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The pad back to the plaza, which vanilla arms only once Marshal is beaten
GauntletPokemonLeague7_Trigger_WarpPad:
    ActorsPauseAll
    MapChangeWarpPad ZONE_POKEMON_LEAGUE_2, 31, 48, 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// When the field loads again in the room, such as after the menu, the top of the room keeps its camera and the stairs
// stay closed, as vanilla's PokemonLeague7_Init_SetCamera keeps them; the pad glows
GauntletPokemonLeague7_Init_Load:
    WorkCmpConst EVENT_WORK_LOCAL_01, 1
    VMJumpIf CMP_NE, GauntletPokemonLeague7_Load_ShowPad
    DisableRailLines 3
    SetCamera 3

GauntletPokemonLeague7_Load_ShowPad:
    BMAnimPlayLoop 7, 17, 9
    VMHalt

// The pad glows as an armed pad does in vanilla, whose map scripts play its loop once Marshal is beaten
GauntletPokemonLeague7_Init_ShowPad:
    BMAnimPlayLoop 7, 17, 9
    VMHalt
    .balign 4, 0
