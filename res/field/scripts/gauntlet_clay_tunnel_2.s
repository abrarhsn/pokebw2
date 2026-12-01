#include "asm/field_script.inc"
#include "text/script/gauntlet_clay_tunnel_2.h"

// The mine cart's worker. A ride hides the worker the player talked to and shows the one at the far end, as vanilla
// does (see gauntlet_clay_tunnel.s).
    ScriptEntry GauntletClayTunnel2_Npc_CartWorkerToTunnel
    ScriptEntry GauntletClayTunnel2_Event_ArriveByCart
    ScriptEntriesEnd

GauntletClayTunnel2_Npc_CartWorkerToTunnel:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel2_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel2_CartWorker_Stay
    FadeOutBlack
    ActorCommandExec 7, GauntletClayTunnel2_Movement_CartWorker_TurnRight
    FadeWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_2_HIDE_WORKER_RIDE
    FlagReset EVENT_FLAG_CLAY_TUNNEL_HIDE_WORKER_RIDE_TO_TUNNEL_2
    RTReserveScript SCRIPT_ID(GauntletClayTunnel_Event_ArriveByCart)
    MapChangeCore ZONE_CLAY_TUNNEL, 27, 0, 38, 2

GauntletClayTunnel2_CartWorker_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletClayTunnel2_Event_ArriveByCart:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletClayTunnel2_Movement_CartWorker_TurnRight:
    Move MOVEMENT_STAY_WALK_RIGHT_8F, 1
    MoveEnd
