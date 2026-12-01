#include "asm/field_script.inc"
#include "text/script/gauntlet_clay_tunnel.h"

// The mine carts' workers. A ride hides the worker the player talked to and shows the one at the far end, as vanilla
// does, so that a worker waits wherever a ride leaves the player. The new game's setup sets the hide flags' first
// state (global_new_game.s).
    ScriptEntry GauntletClayTunnel_Npc_CartWorkerToTunnel2
    ScriptEntry GauntletClayTunnel_Npc_CartWorkerToTunnel3A
    ScriptEntry GauntletClayTunnel_Npc_CartWorkerToTunnel3B
    ScriptEntry GauntletClayTunnel_Event_ArriveByCart
    ScriptEntriesEnd

GauntletClayTunnel_Npc_CartWorkerToTunnel2:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel_CartWorker_Stay
    FadeOutBlack
    ActorCommandExec 16, GauntletClayTunnel_Movement_CartWorker_TurnRight
    FadeWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_HIDE_WORKER_RIDE_TO_TUNNEL_2
    FlagReset EVENT_FLAG_CLAY_TUNNEL_2_HIDE_WORKER_RIDE
    RTReserveScript SCRIPT_ID(GauntletClayTunnel2_Event_ArriveByCart)
    MapChangeCore ZONE_CLAY_TUNNEL_2, 27, 0, 14, 2
    VMJump GauntletClayTunnel_CartWorker_Stay

GauntletClayTunnel_Npc_CartWorkerToTunnel3A:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel_CartWorker_Stay
    FadeOutBlack
    ActorCommandExec 18, GauntletClayTunnel_Movement_CartWorker_TurnUp
    FadeWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_HIDE_WORKER_RIDE_TO_TUNNEL_3A
    FlagReset EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_A
    RTReserveScript SCRIPT_ID(GauntletClayTunnel3_Event_ArriveByCart)
    MapChangeCore ZONE_CLAY_TUNNEL_3, 19, 0, 35, 1
    VMJump GauntletClayTunnel_CartWorker_Stay

GauntletClayTunnel_Npc_CartWorkerToTunnel3B:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel_CartWorker_Stay
    FadeOutBlack
    ActorCommandExec 17, GauntletClayTunnel_Movement_CartWorker_TurnRight
    FadeWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_HIDE_WORKER_RIDE_TO_TUNNEL_3B
    FlagReset EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_B
    RTReserveScript SCRIPT_ID(GauntletClayTunnel3_Event_ArriveByCart)
    MapChangeCore ZONE_CLAY_TUNNEL_3, 56, 0, 84, 1

GauntletClayTunnel_CartWorker_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletClayTunnel_Event_ArriveByCart:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletClayTunnel_Movement_CartWorker_TurnUp:
    Move MOVEMENT_STAY_WALK_UP_8F, 1
    MoveEnd

GauntletClayTunnel_Movement_CartWorker_TurnRight:
    Move MOVEMENT_STAY_WALK_RIGHT_8F, 1
    MoveEnd
