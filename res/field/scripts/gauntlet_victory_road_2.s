#include "asm/field_script.inc"

    ScriptEntry GauntletVictoryRoad2_Trigger_EnterLeague
    ScriptEntriesEnd

// The last step of Victory Road, into the Pokémon League, from the first minute of a new game: the camera rises, the
// player walks up and the screen fades out, as vanilla's VictoryRoad2_Trigger_EnterLeague does. The League's script
// GauntletPokemonLeague_Event_ArriveFromVictoryRoad shows the League and fades the screen back in
GauntletVictoryRoad2_Trigger_EnterLeague:
    ActorsPauseAll
    EvCameraInit
    EvCameraUnbind
    EvCameraMoveTo 6043, 65423, 0x158000, 0x2026c1, 0x196000, 0xfff53c61, 56
    ActorCommandExec 255, GauntletVictoryRoad2_Movement_EnterLeague_Player
    VMSleep 48
    FadeOutBlack
    FadeWait
    ActorCommandWait
    EvCameraWait
    EvCameraEnd
    RTReserveScript SCRIPT_ID(GauntletPokemonLeague_Event_ArriveFromVictoryRoad)
    MapChangeCore ZONE_POKEMON_LEAGUE, 32, 0, 60, 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletVictoryRoad2_Movement_EnterLeague_Player:
    Move MOVEMENT_WALK_UP_8F, 8
    MoveEnd
    .balign 4, 0
