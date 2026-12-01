#include "asm/field_script.inc"
#include "text/script/gauntlet_driftveil_city_gym_2.h"

    ScriptEntry GauntletDriftveilCityGym2_Bg_LiftSwitch
    ScriptEntry GauntletDriftveilCityGym2_Event_ArriveByLift
    ScriptEntriesEnd

// The lift down into the gym, the only way into GauntletDriftveilCityGym: the switch on the lift's back wall works
// when the player faces it, as vanilla's DriftveilCityGym2_Bg_LiftSwitch does. The lift sinks in the fade, and the
// gym's GauntletDriftveilCityGym_Event_ArriveByLift raises the freight elevator into the gym. Vanilla also kept the
// switch off while a local work said that Clay's lift was in place, which only his story sets
GauntletDriftveilCityGym2_Bg_LiftSwitch:
    ActorsPauseAll
    PlayerGetDirection 0x8010
    // 0 is up
    WorkCmpConst 0x8010, 0
    VMJumpIf CMP_NE, GauntletDriftveilCityGym2_LiftSwitch_End
    SEPlay SEQ_SE_MESSAGE
    WordSetPlayerName 0
    SEPlay SEQ_SE_FLD_61
    // "{0100:0} pressed the\nswitch on the elevator!"
    InfoMessage GauntletDriftveilCityGym2_Text_PressedLiftSwitch, 2
    SEWait
    MessageWaitAdvance
    MessageWindowCloseAll
    FadeOutBlack
    DriftveilLiftCallMove 1
    FadeWait
    RTReserveScript SCRIPT_ID(GauntletDriftveilCityGym_Event_ArriveByLift)
    MapChangeCore ZONE_DRIFTVEIL_CITY_GYM, 12, 0, 87, 0

GauntletDriftveilCityGym2_LiftSwitch_End:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The arrival from the gym, which its switch at the freight elevator reserves: the lift starts at the bottom and rises
// as the screen fades back in, as vanilla's DriftveilCityGym2_Event_LiftArrive does
GauntletDriftveilCityGym2_Event_ArriveByLift:
    ActorsPauseAll
    DriftveilLiftPlaceAtBottom 0
    FadeInBlack
    DriftveilLiftCallMove 0
    FadeWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
