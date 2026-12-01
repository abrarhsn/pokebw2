#include "asm/field_script.inc"

    MapScriptConditions GauntletGearStation_MapScriptConditions
    MapScriptsEnd

GauntletGearStation_MapScriptConditions:
    MapScriptCondition EVENT_WORK_GEAR_STATION_PLACE_NAME_STATE, 1, SCRIPT_ID(GauntletGearStation_Init_WalkIn)
    MapScriptConditionsEnd
    .balign 4, 0
