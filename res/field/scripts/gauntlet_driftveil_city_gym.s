#include "asm/field_script.inc"
#include "text/script/gauntlet_driftveil_city_gym.h"

    ScriptEntry GauntletDriftveilCityGym_Bg_LiftSwitch
    ScriptEntry GauntletDriftveilCityGym_Event_ArriveByLift
    ScriptEntry GauntletDriftveilCityGym_Bg_ElevatorSwitchA
    ScriptEntry GauntletDriftveilCityGym_Bg_ElevatorSwitchB
    ScriptEntry GauntletDriftveilCityGym_Bg_ElevatorSwitchC
    ScriptEntry GauntletDriftveilCityGym_Bg_ElevatorSwitchD
    ScriptEntriesEnd

// The gym has no warp: the freight elevator and the lift above it are its only way in and out. The switch at the
// freight elevator sends it up, as vanilla's DriftveilCityGym_Bg_ElevatorSwitchToLift does, and the entrance's
// GauntletDriftveilCityGym2_Event_ArriveByLift brings the lift up to the door
GauntletDriftveilCityGym_Bg_LiftSwitch:
    ActorsPauseAll
    WordSetPlayerName 0
    SEPlay SEQ_SE_FLD_61
    // "{0100:0} pressed the\nswitch on the elevator!"
    InfoMessage GauntletDriftveilCityGym_Text_PressedElevatorSwitch, 2
    SEWait
    MessageWaitAdvance
    MessageWindowCloseAll
    FadeOutBlack
    DriftveilGymCallFreight 1
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletDriftveilCityGym2_Event_ArriveByLift)
    MapChangeCore ZONE_DRIFTVEIL_CITY_GYM_2, 8, 0, 4, 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from the entrance, which its lift switch reserves: the freight elevator starts raised and sinks to the
// gym's floor as the screen fades back in, as vanilla's DriftveilCityGym_Event_FreightSetup does
GauntletDriftveilCityGym_Event_ArriveByLift:
    ActorsPauseAll
    DriftveilGymPrepareFreight
    FadeInBlack
    DriftveilGymCallFreight 0
    FadeWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The four elevators between the gym's levels, as vanilla's DriftveilCityGym_Bg_ElevatorSwitchA to D run them: the
// camera looks at the elevator as it rises, and from closer as it comes down
GauntletDriftveilCityGym_Bg_ElevatorSwitchA:
    ActorsPauseAll
    VMCall GauntletDriftveilCityGym_PressElevatorSwitch
    EvCameraMoveTo 10840, 0, 0xed000, 0x110000, 0xc6000, 0x1be000, 30
    DriftveilGymCallElevator 0, 0
    EvCameraWait
    LastKeyWait
    EvCameraMoveTo 9688, 0, 0xed000, 0x118000, 0, 0x1d8000, 30
    DriftveilGymCallElevator 0, 1
    VMJump GauntletDriftveilCityGym_EndElevatorRide

GauntletDriftveilCityGym_Bg_ElevatorSwitchB:
    ActorsPauseAll
    VMCall GauntletDriftveilCityGym_PressElevatorSwitch
    EvCameraMoveTo 10840, 0, 0xed000, 0x2f0000, 0xc6000, 0x1be000, 30
    DriftveilGymCallElevator 1, 0
    EvCameraWait
    LastKeyWait
    EvCameraMoveTo 9688, 0, 0xed000, 0x2f8000, 0, 0x1d8000, 30
    DriftveilGymCallElevator 1, 1
    VMJump GauntletDriftveilCityGym_EndElevatorRide

GauntletDriftveilCityGym_Bg_ElevatorSwitchC:
    ActorsPauseAll
    VMCall GauntletDriftveilCityGym_PressElevatorSwitch
    EvCameraMoveTo 10840, 0, 0xed000, 0x110000, 0xc6000, 0x3ce000, 30
    DriftveilGymCallElevator 2, 0
    EvCameraWait
    LastKeyWait
    EvCameraMoveTo 9688, 0, 0xed000, 0x118000, 0, 0x3e8000, 30
    DriftveilGymCallElevator 2, 1
    VMJump GauntletDriftveilCityGym_EndElevatorRide

GauntletDriftveilCityGym_Bg_ElevatorSwitchD:
    ActorsPauseAll
    VMCall GauntletDriftveilCityGym_PressElevatorSwitch
    EvCameraMoveTo 10840, 0, 0xed000, 0x2f0000, 0xc6000, 0x3ce000, 30
    DriftveilGymCallElevator 3, 0
    EvCameraWait
    LastKeyWait
    EvCameraMoveTo 9688, 0, 0xed000, 0x2f8000, 0, 0x3e8000, 30
    DriftveilGymCallElevator 3, 1
    VMJump GauntletDriftveilCityGym_EndElevatorRide

// The message and the switch's sound, then the camera let go of the player
GauntletDriftveilCityGym_PressElevatorSwitch:
    SEPlay SEQ_SE_MESSAGE
    WordSetPlayerName 0
    // "{0100:0} pressed the\nswitch on the elevator!"
    InfoMessage GauntletDriftveilCityGym_Text_PressedElevatorSwitch, 2
    MessageWaitAdvance
    MessageWindowCloseAll
    SEPlay SEQ_SE_FLD_61
    SEWait
    EvCameraInit
    EvCameraUnbind
    VMReturn

GauntletDriftveilCityGym_EndElevatorRide:
    EvCameraWait
    EvCameraRebind
    EvCameraEnd
    SEWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
