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
    ScriptEntry GauntletIcirrusCity2_Npc_Barrier
    ScriptEntriesEnd

// Icirrus City's gym. Nothing starts these scripts by number: each is run by its own trigger

// The three switches, each of which turns its barrier on the ice (src/field/gimmick/gimmick_gym_icirrus.c) and moves
// two of the three invisible objects that stand in for the barrier's collision, as vanilla's do. Work 0x4001, 0x4002
// or 0x4003 says which way the switch's objects stand: 0, where the events put them, or 1, moved. The work and the
// gimmick's state both start again whenever the zone is entered
GauntletIcirrusCity2_Trigger_Switch1:
    ActorsPauseAll
    SEPlay SEQ_SE_FLD_64
    IcirrusGymCallSwitchAnim 0
    IcirrusGymCallFlipSwitch 0
    WorkCmpConst EVENT_WORK_LOCAL_01, 0
    VMJumpIf CMP_NE, GauntletIcirrusCity2_Switch1_MoveBack
    ActorSetGPosition 2, 19, 0, 54, 1
    ActorSetGPosition 3, 18, 0, 53, 1
    WorkSetConst EVENT_WORK_LOCAL_01, 1
    VMJump GauntletIcirrusCity2_Switch1_Done

GauntletIcirrusCity2_Switch1_MoveBack:
    ActorSetGPosition 2, 18, 0, 55, 1
    ActorSetGPosition 3, 17, 0, 54, 1
    WorkSetConst EVENT_WORK_LOCAL_01, 0

GauntletIcirrusCity2_Switch1_Done:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Switch2:
    ActorsPauseAll
    SEPlay SEQ_SE_FLD_64
    IcirrusGymCallSwitchAnim 1
    IcirrusGymCallFlipSwitch 1
    WorkCmpConst EVENT_WORK_LOCAL_02, 0
    VMJumpIf CMP_NE, GauntletIcirrusCity2_Switch2_MoveBack
    ActorSetGPosition 5, 55, 3, 42, 1
    ActorSetGPosition 6, 54, 3, 43, 1
    WorkSetConst EVENT_WORK_LOCAL_02, 1
    VMJump GauntletIcirrusCity2_Switch2_Done

GauntletIcirrusCity2_Switch2_MoveBack:
    ActorSetGPosition 5, 55, 3, 44, 1
    ActorSetGPosition 6, 56, 3, 43, 1
    WorkSetConst EVENT_WORK_LOCAL_02, 0

GauntletIcirrusCity2_Switch2_Done:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletIcirrusCity2_Trigger_Switch3:
    ActorsPauseAll
    SEPlay SEQ_SE_FLD_64
    IcirrusGymCallSwitchAnim 2
    IcirrusGymCallFlipSwitch 2
    WorkCmpConst EVENT_WORK_LOCAL_03, 0
    VMJumpIf CMP_NE, GauntletIcirrusCity2_Switch3_MoveBack
    ActorSetGPosition 8, 17, 6, 32, 1
    ActorSetGPosition 9, 18, 6, 33, 1
    WorkSetConst EVENT_WORK_LOCAL_03, 1
    VMJump GauntletIcirrusCity2_Switch3_Done

GauntletIcirrusCity2_Switch3_MoveBack:
    ActorSetGPosition 8, 16, 6, 33, 1
    ActorSetGPosition 9, 17, 6, 34, 1
    WorkSetConst EVENT_WORK_LOCAL_03, 0

GauntletIcirrusCity2_Switch3_Done:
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

// The nine invisible objects of the barriers (ids 1 to 9, three to a switch), which vanilla ran with
// System_Global_Passerby: talking to one does nothing
GauntletIcirrusCity2_Npc_Barrier:
    ActorsPauseAll
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0
