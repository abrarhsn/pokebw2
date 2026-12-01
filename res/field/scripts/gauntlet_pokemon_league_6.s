#include "asm/field_script.inc"

// Script plugin 3, from the zones that use this file

    ScriptEntry GauntletPokemonLeague6_Trigger_RoomChange
    ScriptEntry GauntletPokemonLeague6_Trigger_WarpPad
    ScriptEntry GauntletPokemonLeague6_Init_Load
    ScriptEntry GauntletPokemonLeague6_Init_ShowPad
    ScriptEntriesEnd

// Grimsley's room, with nobody in it. The stairs up from the door are a rail; near their top this trigger disables
// the rail's lines back down and sets the camera of the top of the room, where the player steps onto the grid, as
// vanilla's PokemonLeague6_Trigger_GrimsleyRoomChange does. Vanilla's also plays the room's models
// (PlayGrimsleyModel0Animation, PlayGrimsleyGroup), which the empty room doesn't need. With the stairs closed, the
// pad is the way out, and it always works
GauntletPokemonLeague6_Trigger_RoomChange:
    ActorsPauseAll
    DisableRailLines 2
    SetCamera 2
    WorkSetConst EVENT_WORK_LOCAL_01, 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The pad back to the plaza, which vanilla arms only once Grimsley is beaten
GauntletPokemonLeague6_Trigger_WarpPad:
    ActorsPauseAll
    MapChangeWarpPad ZONE_POKEMON_LEAGUE_2, 31, 48, 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// When the field loads again in the room, such as after the menu, the top of the room keeps its camera and the stairs
// stay closed, as vanilla's PokemonLeague6_Init_SetCamera keeps them; the pad glows
GauntletPokemonLeague6_Init_Load:
    WorkCmpConst EVENT_WORK_LOCAL_01, 1
    VMJumpIf CMP_NE, GauntletPokemonLeague6_Load_ShowPad
    DisableRailLines 2
    SetCamera 2

GauntletPokemonLeague6_Load_ShowPad:
    BMAnimPlayLoop 7, 19, 7
    VMHalt

// The pad glows as an armed pad does in vanilla, whose map scripts play its loop once Grimsley is beaten
GauntletPokemonLeague6_Init_ShowPad:
    BMAnimPlayLoop 7, 19, 7
    VMHalt
    .balign 4, 0
