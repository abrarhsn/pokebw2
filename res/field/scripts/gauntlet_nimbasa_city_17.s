#include "asm/field_script.inc"
#include "text/script/gauntlet_nimbasa_city_17.h"

// Entries 6, 7, 10, 11 and 12 are fixed: the roller coaster's gimmick (src/field/gimmick/gimmick_roller_coaster.c)
// starts them by number, so each must stay at its position. 10 and 11 start and end a ride. 12, 6 and 7 are a car's
// first stop: cars 1 and 2 stop once, with a trainer in them, before anyone can board, unless the gimmick's state says
// that stop has been seen. Vanilla added the two trainers and battled them there; the map script at entry 1 marks both
// stops seen, so these three never run, and they keep the car's stop alone if anything starts them. Entries 2 to 5 are
// the four switches' triggers and 8 the map script that starts the coaster's sound after a save is continued here, as
// vanilla numbered them; 9 holds the ride's scripts at 10 to 12
    ScriptEntry GauntletNimbasaCity17_Init_Setup
    ScriptEntry GauntletNimbasaCity17_Trigger_Switch1
    ScriptEntry GauntletNimbasaCity17_Trigger_Switch2
    ScriptEntry GauntletNimbasaCity17_Trigger_Switch3
    ScriptEntry GauntletNimbasaCity17_Trigger_Switch4
    ScriptEntry GauntletNimbasaCity17_Event_FirstStop
    ScriptEntry GauntletNimbasaCity17_Event_FirstStopEnd
    ScriptEntry GauntletNimbasaCity17_Init_Ambience
    ScriptEntry GauntletNimbasaCity17_Event_Spacer
    ScriptEntry GauntletNimbasaCity17_Event_RideStart
    ScriptEntry GauntletNimbasaCity17_Event_RideEnd
    ScriptEntry GauntletNimbasaCity17_Event_FirstStopStart
    ScriptEntriesEnd

// When the zone loads: marks the first stops of cars 1 and 2 seen, so that every car can be boarded at once. The
// gimmick's state starts empty whenever the zone is entered from one with another gimmick
GauntletNimbasaCity17_Init_Setup:
    WorkSetConst 0x8020, 1
    WorkSetConst 0x8021, 1
    GimmickSetNimbasaFlags 0x8020, 0x8021
    WorkSetConst 0x8020, 0
    WorkSetConst 0x8021, 0
    VMHalt

// When a saved game is continued in the zone: starts the coaster's sound
GauntletNimbasaCity17_Init_Ambience:
    FieldGetContinueFlag 0x8010
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletNimbasaCity17_Ambience_Start
    VMHalt

GauntletNimbasaCity17_Ambience_Start:
    RollerCoasterAmbienceStart
    VMHalt

// The four switches, each of which turns one car's track to its other path
GauntletNimbasaCity17_Trigger_Switch1:
    ActorsPauseAll
    RollerCoasterCallSwitch 0
    VMCall GauntletNimbasaCity17_SwitchMessage
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletNimbasaCity17_Trigger_Switch2:
    ActorsPauseAll
    RollerCoasterCallSwitch 1
    VMCall GauntletNimbasaCity17_SwitchMessage
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletNimbasaCity17_Trigger_Switch3:
    ActorsPauseAll
    RollerCoasterCallSwitch 2
    VMCall GauntletNimbasaCity17_SwitchMessage
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletNimbasaCity17_Trigger_Switch4:
    ActorsPauseAll
    RollerCoasterCallSwitch 3
    VMCall GauntletNimbasaCity17_SwitchMessage
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletNimbasaCity17_SwitchMessage:
    // "The track has switched!"
    SystemMessage GauntletNimbasaCity17_Text_TrackSwitched, 2
    LastKeyWait
    SystemMessageClose
    VMReturn

// A car's first stop, which the map script keeps from happening: the car stops empty, nobody gets out, and its stop is
// marked seen, so the next time the player faces it they board
GauntletNimbasaCity17_Event_FirstStopStart:
    VMHalt

GauntletNimbasaCity17_Event_FirstStop:
    VMHalt

GauntletNimbasaCity17_Event_FirstStopEnd:
    RollerCoasterSetCarIntroSeen 1
    RollerCoasterSetCarIntroSeen 2
    VMHalt

// Started by nothing: it holds the ride's scripts at the numbers the gimmick starts
GauntletNimbasaCity17_Event_Spacer:
    VMHalt

// The car has lowered at the platform, and the player jumps into it
GauntletNimbasaCity17_Event_RideStart:
    ActorsPauseAll
    ActorCommandExec 255, GauntletNimbasaCity17_Movement_RideStart_Player
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

// The car has lowered at the platform where the player pressed down, and they jump out
GauntletNimbasaCity17_Event_RideEnd:
    ActorsPauseAll
    ActorCommandExec 255, GauntletNimbasaCity17_Movement_RideEnd_Player
    ActorCommandWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletNimbasaCity17_Movement_RideStart_Player:
    Move MOVEMENT_JUMP_LEFT_2_G16F, 1
    Move MOVEMENT_STAY_WALK_LEFT_8F, 1
    MoveEnd

GauntletNimbasaCity17_Movement_RideEnd_Player:
    Move MOVEMENT_JUMP_RIGHT_2_G16F, 1
    MoveEnd
    .balign 4, 0
