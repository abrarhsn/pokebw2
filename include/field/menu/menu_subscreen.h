#ifndef POKEBW2_FIELD_MENU_MENU_SUBSCREEN_H
#define POKEBW2_FIELD_MENU_MENU_SUBSCREEN_H

#include "types.h"
#include "gfl/heap/heap.h"
#include "struct_decls.h"

// The field touch screen's screens, swan's FieldSubscreenID
enum FieldSubscreenID {
    FIELD_SUBSCREEN_ID_DEFAULT,
    FIELD_SUBSCREEN_ID_FIELD_MENU,
    FIELD_SUBSCREEN_ID_UNION_ROOM_STANDBY,
    FIELD_SUBSCREEN_ID_BLANK_STANDBY,
    FIELD_SUBSCREEN_ID_ENTRALINK,
    FIELD_SUBSCREEN_ID_BLANK_STANDBY_2,
    FIELD_SUBSCREEN_ID_DOWSING,
    FIELD_SUBSCREEN_ID_SAVE_REPORT,
    FIELD_SUBSCREEN_ID_CGEAR_WELCOME,
    FIELD_SUBSCREEN_ID_CGEAR_POWEROFF,
    FIELD_SUBSCREEN_ID_FUNFEST,
    FIELD_SUBSCREEN_ID_PWT,
    // inf_dungeon_retire.c's menu for leaving the dungeon, which swan calls FLD_SUBSCREEN_ID_12
    FIELD_SUBSCREEN_ID_INFINITY_DUNGEON_RETIRE,
    // Gauntlet: the Move Maestro's menu (gauntlet/gauntlet_move_maestro_screen.h), after the game's screens so that
    // each keeps its number. menu_subscreen.c's FIELD_SUBSCREEN_ID_NONE follows FIELD_SUBSCREEN_ID_COUNT
    FIELD_SUBSCREEN_ID_GAUNTLET_MOVE_MAESTRO,
    FIELD_SUBSCREEN_ID_COUNT,
};

void FieldSubscreen_RequestChange(FieldSubscreen *subscreen, u32 mode);
// Changes the subscreen, calling the callback with work once it has changed
void FieldSubscreen_RequestChangeEx(FieldSubscreen *subscreen, u32 mode, void (*callback)(void *work), void *work);
u32 FieldSubscreen_GetIDForChange(FieldSubscreen *subscreen, u32 param);
u32 FieldSubscreen_GetScreenID(FieldSubscreen *subscreen);
u32 FieldSubscreen_GetReturnSubscreen(FieldSubscreen *subscreen);
// FieldSubscreen_SaveReturnSubscreen with FIELD_SUBSCREEN_ID_DEFAULT
void FieldSubscreen_ResetReturnSubscreen(FieldSubscreen *subscreen);
void FieldSubscreen_SetMenuSelectedButton(FieldSubscreen *subscreen, u32 param);
BOOL FieldSubscreen_IsReady(FieldSubscreen *subscreen);
void FieldSubscreen_ResumeField(FieldSubscreen *subscreen, HeapID heapId);
// Sets the subscreen to change to once the field menu closes
void FieldSubscreen_SaveReturnSubscreen(FieldSubscreen *subscreen, u32 screenId);
void FieldSubscreen_LoadBackdrop(FieldSubscreen *subscreen, HeapID heapId);
// The report subscreen's save and its bar, through report.h's functions
BOOL FieldSubscreen_Report_IsReady(FieldSubscreen *subscreen);
void FieldSubscreen_Report_InitSave(FieldSubscreen *subscreen);
void FieldSubscreen_Report_StartBar(FieldSubscreen *subscreen);
BOOL FieldSubscreen_Report_IsBarFull(FieldSubscreen *subscreen);
void FieldSubscreen_Report_StopBar(FieldSubscreen *subscreen);
BOOL FieldSubscreen_Report_IsLargeSave(FieldSubscreen *subscreen);
u32 FieldSubscreen_GetMenuSelectedButton(FieldSubscreen *subscreen);
// heapId is a u32, not a HeapID: the original keeps the whole word and only truncates it to 16 bits where it passes it
// to GFL_HeapAllocate and stores it
FieldSubscreen *FieldSubscreen_Create(u32 heapId, Field *field, u32 mode);
u8 FieldSubscreen_Free(FieldSubscreen *subscreen);
void FieldSubscreen_Update(FieldSubscreen *subscreen);
void FieldSubscreen_UpdateAltFrame(FieldSubscreen *subscreen);
// The current screen's event, or NULL, while no change is under way
GameEvent *FieldSubscreen_CheckGameEvents(FieldSubscreen *subscreen, BOOL enabled);
// The C-Gear while it is the current screen, or NULL
CGearSw *FieldSubscreen_GetCGear(FieldSubscreen *subscreen);
// Gauntlet: whether the Move Maestro's menu is the current screen and not yet closed, which a script's change of the
// screen waits on
BOOL FieldSubscreen_GauntletMoveMaestro_IsOpen(FieldSubscreen *subscreen);

#endif // POKEBW2_FIELD_MENU_MENU_SUBSCREEN_H
