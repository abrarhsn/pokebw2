#include "asm/field_script.inc"

    ScriptEntry GauntletIcirrusCity2_Trigger_Switch1
    ScriptEntry GauntletIcirrusCity2_Trigger_Switch2
    ScriptEntry GauntletIcirrusCity2_Trigger_Switch3
    ScriptEntry GauntletIcirrusCity2_Trigger_Ice1
    ScriptEntry GauntletIcirrusCity2_Trigger_Ice2
    ScriptEntry GauntletIcirrusCity2_Trigger_Ice3
    ScriptEntry GauntletIcirrusCity2_Trigger_Ice4
    ScriptEntry GauntletIcirrusCity2_Trigger_Ice5
    ScriptEntry GauntletIcirrusCity2_Trigger_Ice6
    ScriptEntry GauntletIcirrusCity2_Trigger_Ice7
    ScriptEntry GauntletIcirrusCity2_Trigger_Ice8
    ScriptEntriesEnd

// Icirrus City's gym. Nothing starts these scripts by number: each is run by its own trigger

// The three switches, each of which turns its barrier on the ice (src/field/gimmick/gimmick_gym_icirrus.c). Vanilla's
// also moved two of the invisible objects that stand in for the barrier; Gauntlet's flip the switch alone
GauntletIcirrusCity2_Trigger_Switch1:
    ActorsPauseAll
    SEPlay SEQ_SE_FLD_64
    IcirrusGymCallSwitchAnim 0
    IcirrusGymCallFlipSwitch 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Switch2:
    ActorsPauseAll
    SEPlay SEQ_SE_FLD_64
    IcirrusGymCallSwitchAnim 1
    IcirrusGymCallFlipSwitch 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Switch3:
    ActorsPauseAll
    SEPlay SEQ_SE_FLD_64
    IcirrusGymCallSwitchAnim 2
    IcirrusGymCallFlipSwitch 2
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The eight ends of the ice slides, as vanilla has them. Each turns the player to its trigger's direction and switches
// the player between walking and sliding on the ice's rails, if its place's switch is in the state the place needs.
// The place numbers are vanilla's, which pair triggers 5 and 6, and 7 and 8, crosswise
GauntletIcirrusCity2_Trigger_Ice1:
    ActorsPauseAll
    PlayerTurnByTrigger
    IcirrusGymToggleMovementAtPlace 0
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Ice2:
    ActorsPauseAll
    PlayerTurnByTrigger
    IcirrusGymToggleMovementAtPlace 1
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Ice3:
    ActorsPauseAll
    PlayerTurnByTrigger
    IcirrusGymToggleMovementAtPlace 2
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Ice4:
    ActorsPauseAll
    PlayerTurnByTrigger
    IcirrusGymToggleMovementAtPlace 3
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Ice5:
    ActorsPauseAll
    PlayerTurnByTrigger
    IcirrusGymToggleMovementAtPlace 5
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Ice6:
    ActorsPauseAll
    PlayerTurnByTrigger
    IcirrusGymToggleMovementAtPlace 4
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Ice7:
    ActorsPauseAll
    PlayerTurnByTrigger
    IcirrusGymToggleMovementAtPlace 7
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Ice8:
    ActorsPauseAll
    PlayerTurnByTrigger
    IcirrusGymToggleMovementAtPlace 6
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
