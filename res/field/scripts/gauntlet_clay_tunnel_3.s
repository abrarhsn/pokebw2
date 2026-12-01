#include "asm/field_script.inc"
#include "text/script/gauntlet_clay_tunnel_3.h"

// The mine carts' workers. A ride hides the worker the player talked to and shows the one at the far end, as vanilla
// does (see gauntlet_clay_tunnel.s). Workers A and B ride to Clay Tunnel. C and D, and E and F, are the two ends of
// two rides inside this zone, which move the player with no map change: C's and D's ride joins the south-east cave,
// where B's ride arrives, to a cave whose stairs (warps 1 and 2) lead to a third, and E's and F's ride joins that
// third cave to the main one. Those three caves are reached only by cart.
    ScriptEntry GauntletClayTunnel3_Npc_CartWorkerAToTunnel
    ScriptEntry GauntletClayTunnel3_Npc_CartWorkerBToTunnel
    ScriptEntry GauntletClayTunnel3_Npc_CartWorkerC
    ScriptEntry GauntletClayTunnel3_Npc_CartWorkerD
    ScriptEntry GauntletClayTunnel3_Npc_CartWorkerE
    ScriptEntry GauntletClayTunnel3_Npc_CartWorkerF
    ScriptEntry GauntletClayTunnel3_Event_ArriveByCart
    ScriptEntriesEnd

GauntletClayTunnel3_Npc_CartWorkerAToTunnel:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel3_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel3_CartWorker_Stay
    FadeOutBlack
    ActorCommandExec 8, GauntletClayTunnel3_Movement_CartWorker_TurnUp
    FadeWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_A
    FlagReset EVENT_FLAG_CLAY_TUNNEL_HIDE_WORKER_RIDE_TO_TUNNEL_3A
    RTReserveScript SCRIPT_ID(GauntletClayTunnel_Event_ArriveByCart)
    MapChangeCore ZONE_CLAY_TUNNEL, 16, 0, 7, 1
    VMJump GauntletClayTunnel3_CartWorker_Stay

GauntletClayTunnel3_Npc_CartWorkerBToTunnel:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel3_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel3_CartWorker_Stay
    FadeOutBlack
    ActorCommandExec 13, GauntletClayTunnel3_Movement_CartWorker_TurnUp
    FadeWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_B
    FlagReset EVENT_FLAG_CLAY_TUNNEL_HIDE_WORKER_RIDE_TO_TUNNEL_3B
    RTReserveScript SCRIPT_ID(GauntletClayTunnel_Event_ArriveByCart)
    MapChangeCore ZONE_CLAY_TUNNEL, 24, 0, 14, 2
    VMJump GauntletClayTunnel3_CartWorker_Stay

GauntletClayTunnel3_Npc_CartWorkerC:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel3_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel3_CartWorker_Stay
    FadeEx 3, 0, 16, 2
    ActorCommandExec 9, GauntletClayTunnel3_Movement_CartWorker_TurnRight
    FadeExWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_C
    FlagReset EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_D
    ActorDelete 9
    ActorAdd 12
    ActorSetGPosition 255, 26, 0, 73, 2
    VMJump GauntletClayTunnel3_CartWorker_RideEnd

GauntletClayTunnel3_Npc_CartWorkerD:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel3_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel3_CartWorker_Stay
    FadeEx 3, 0, 16, 2
    ActorCommandExec 12, GauntletClayTunnel3_Movement_CartWorker_TurnRight
    FadeExWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_D
    FlagReset EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_C
    ActorDelete 12
    ActorAdd 9
    ActorSetGPosition 255, 58, 0, 90, 2
    VMJump GauntletClayTunnel3_CartWorker_RideEnd

GauntletClayTunnel3_Npc_CartWorkerE:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel3_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel3_CartWorker_Stay
    FadeEx 3, 0, 16, 2
    ActorCommandExec 10, GauntletClayTunnel3_Movement_CartWorker_TurnUp
    FadeExWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_E
    FlagReset EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_F
    ActorDelete 10
    ActorAdd 11
    ActorSetGPosition 255, 26, 0, 48, 2
    VMJump GauntletClayTunnel3_CartWorker_RideEnd

GauntletClayTunnel3_Npc_CartWorkerF:
    ActorsPauseAll
    SEPlay SEQ_SE_MESSAGE
    ActorSetEyeToEye
    ParentActorMessage MSGFILE_SCRIPT, GauntletClayTunnel3_Text_RideMineCart, 0, 0
    YesNoWindow 0x8010
    MessageWindowCloseAll
    WorkCmpConst 0x8010, 1
    VMJumpIf CMP_EQ, GauntletClayTunnel3_CartWorker_Stay
    FadeEx 3, 0, 16, 2
    ActorCommandExec 11, GauntletClayTunnel3_Movement_CartWorker_TurnRight
    FadeExWait
    ActorCommandWait
    SEPlay SEQ_SE_SW_YACONROAD_01
    SEWait
    FlagSet EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_F
    FlagReset EVENT_FLAG_CLAY_TUNNEL_3_HIDE_WORKER_RIDE_E
    ActorDelete 11
    ActorAdd 10
    ActorSetGPosition 255, 47, 0, 88, 1

// A ride inside the zone: the screen fades back in where the player now stands
GauntletClayTunnel3_CartWorker_RideEnd:
    VMSleep 60
    FadeEx 3, 16, 0, 2
    FadeExWait

GauntletClayTunnel3_CartWorker_Stay:
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt

GauntletClayTunnel3_Event_ArriveByCart:
    ActorsPauseAll
    FadeInBlackQ
    FadeWait
    FinishAllEvents
    ActorsUnpauseAll
    VMHalt
    .balign 4, 0

GauntletClayTunnel3_Movement_CartWorker_TurnUp:
    Move MOVEMENT_STAY_WALK_UP_8F, 1
    MoveEnd

GauntletClayTunnel3_Movement_CartWorker_TurnRight:
    Move MOVEMENT_STAY_WALK_RIGHT_8F, 1
    MoveEnd
