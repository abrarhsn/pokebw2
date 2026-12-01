#include "asm/field_script.inc"

    ScriptEntry GauntletPokemonLeague_Event_ArriveFromVictoryRoad
    ScriptEntriesEnd

// The arrival from Victory Road, which its last step reserves: the screen is black from the departure. The camera
// looks up at the League as the screen fades in and the place name shows, then comes down to the player, who walks
// three steps up, as vanilla's PokemonLeague_Event_CameraPlaceName does
GauntletPokemonLeague_Event_ArriveFromVictoryRoad:
    ActorsPauseAll
    EvCameraInit
    EvCameraUnbind
    EvCameraMoveTo 1055, 0, 0x150000, 0x208000, 0x4a6a0, 0x398000, 1
    EvCameraWait
    FadeInBlack
    EvCameraMoveTo 1055, 0, 0x150000, 0x208000, 0, 0x398000, 110
    CallPlaceNameDisplay
    VMSleep 96
    FadeWait
    FadeEx 3, 0, 16, 4
    EvCameraWait
    FadeExWait
    EvCameraMoveTo 6563, 0, 0x160000, 0x208000, 0x186a0, 0x398000, 1
    EvCameraWait
    FadeEx 3, 16, 0, 4
    EvCameraMoveToDefault 60
    VMSleep 40
    ActorCommandExec 255, GauntletPokemonLeague_Movement_ArriveFromVictoryRoad_Player
    EvCameraWait
    ActorCommandWait
    FadeExWait
    EvCameraWait
    EvCameraRebind
    EvCameraEnd
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletPokemonLeague_Movement_ArriveFromVictoryRoad_Player:
    Move MOVEMENT_WALK_UP_8F, 3
    MoveEnd
    .balign 4, 0
