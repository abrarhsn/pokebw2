// Gauntlet: the Move Maestro's menu, the prototype of .scratch/move-maestro-prototype/spec.md. It is a screen of the
// field's bottom-screen table (field/menu/menu_subscreen.c), which the Debug island's Move Maestro opens with
// FieldSubscreenChange, so the island stays on the top screen; his script waits until the screen says it is closed,
// and FieldSubscreenReturn gives the bottom screen back to what it showed. The screen owns the sub engine's four
// layers while it is up and gives them back when it ends; nothing in it touches the save.
//
// So far it shows the highlighted move's type as a background that drifts, flames up for Fire and waves across for
// Water, and B closes it. Its graphics are members of the field menu's archive
// (NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_*, drawn by tools/gauntlet/move_maestro_art.py).

#include "types.h"
#include "constants/arc.h"
#include "constants/narc_field_menu.h"
#include "constants/sound.h"
#include "constants/types.h"
#include "gauntlet/gauntlet_move_maestro_screen.h"
#include "gfl/archive/archive_arc_tool.h"
#include "gfl/archive/archive_arc_util.h"
#include "gfl/graphics/graphics_bg_system.h"
#include "gfl/heap/heap.h"
#include "gfl/input/input_key.h"
#include "gfl/net/net_gfl_net.h"
#include "nitro/gx.h"
#include "system/sound/sound_system.h"

// The screen's layers, the sub engine's four BGs: the text over the panels over the highlighted type's background, and
// the previous type's background under it while the type changes
enum {
    MOVE_MAESTRO_BG_TEXT = BGSYS_BG_SUB,
    MOVE_MAESTRO_BG_PANELS,
    MOVE_MAESTRO_BG_BACKGROUND,
    MOVE_MAESTRO_BG_PREVIOUS_BACKGROUND,
    MOVE_MAESTRO_BG_END,
};

// The field gives the bottom screen 32 KB of BG VRAM (VRAM H). The text's tiles have the upper 16 KB to themselves;
// the four screens are the 8 KB below them, and the panels' and the backgrounds' tiles share the lowest 8 KB, 256
// tiles, at these tile numbers, each background with room for its largest
#define MOVE_MAESTRO_SHARED_TILES_SIZE 0x2000
#define MOVE_MAESTRO_TEXT_TILES_SIZE 0x4000
#define MOVE_MAESTRO_PANEL_TILES 0
#define MOVE_MAESTRO_BACKGROUND_TILES 32
#define MOVE_MAESTRO_PREVIOUS_BACKGROUND_TILES 128

// The sub engine's BG palette banks: the screen's own, for the panels and the text, and a background's, which its
// screen names, then the previous background's
#define MOVE_MAESTRO_SCREEN_PALETTE 0
#define MOVE_MAESTRO_BACKGROUND_PALETTE 1
#define MOVE_MAESTRO_PALETTE_SIZE 0x20

// How fast a background drifts, in sixteenths of a pixel per frame of the screen: half a pixel
#define MOVE_MAESTRO_DRIFT_SPEED 8
#define MOVE_MAESTRO_DRIFT_SHIFT 4
// A background's layer repeats every 256 pixels both ways
#define MOVE_MAESTRO_DRIFT_MASK 0xff

// The way a background drifts
enum {
    MOVE_MAESTRO_DRIFT_UP,
    MOVE_MAESTRO_DRIFT_LEFT,
};

// A type's background: its tiles, palette and screen in the archive, and the way it drifts
typedef struct {
    u8 type;
    u8 drift;
    u16 characters;
    u16 palette;
    u16 screen;
} MoveMaestroBackground;

struct GauntletMoveMaestroScreen {
    HeapID heapId;
    BOOL open;
    // The background shown, and how far it has drifted, in sixteenths of a pixel
    const MoveMaestroBackground *background;
    u32 drift;
};

// A layer of 256 by 256 pixels of 16-colour tiles
typedef struct {
    u8 bg;
    u8 screenBase;
    u8 charBase;
    u8 priority;
    u32 charSize;
} MoveMaestroLayer;

static const MoveMaestroLayer sLayers[MOVE_MAESTRO_BG_END - MOVE_MAESTRO_BG_TEXT] = {
    { MOVE_MAESTRO_BG_TEXT, GX_BG_SCRBASE(0x3800), GX_BG_CHARBASE(0x4000), 0, MOVE_MAESTRO_TEXT_TILES_SIZE },
    { MOVE_MAESTRO_BG_PANELS, GX_BG_SCRBASE(0x3000), GX_BG_CHARBASE(0x0000), 1, MOVE_MAESTRO_SHARED_TILES_SIZE },
    { MOVE_MAESTRO_BG_BACKGROUND, GX_BG_SCRBASE(0x2800), GX_BG_CHARBASE(0x0000), 2, MOVE_MAESTRO_SHARED_TILES_SIZE },
    { MOVE_MAESTRO_BG_PREVIOUS_BACKGROUND, GX_BG_SCRBASE(0x2000), GX_BG_CHARBASE(0x0000), 3,
      MOVE_MAESTRO_SHARED_TILES_SIZE },
};

// Only Fire and Water are drawn; another type is a row here and its art
static const MoveMaestroBackground sBackgrounds[] = {
    { TYPE_FIRE, MOVE_MAESTRO_DRIFT_UP, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_FIRE_NCGR,
      NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_FIRE_NCLR, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_FIRE_NSCR },
    { TYPE_WATER, MOVE_MAESTRO_DRIFT_LEFT, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_WATER_NCGR,
      NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_WATER_NCLR, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_WATER_NSCR },
};

static void GauntletMoveMaestroScreen_CreateLayers(HeapID heapId) {
    u32 i;

    for (i = 0; i < NELEMS(sLayers); i++) {
        BGSetup setup = {
            0,
            0,
            0x800,
            0,
            BGRES_256x256,
            GX_BG_COLORMODE_16,
            sLayers[i].screenBase,
            sLayers[i].charBase,
            sLayers[i].charSize,
            GX_BG_EXTPLTT_01,
            sLayers[i].priority,
            GX_BG_AREAOVER_XLU,
            FALSE,
        };

        GFL_BGSystemSetBGEnabled(sLayers[i].bg, FALSE);
        GFL_BGSystemCreateBG(sLayers[i].bg, &setup, BGMODE_TEXT);
        GFL_BGSystemClearScript(sLayers[i].bg);
        // Tile 0, which a cleared screen shows everywhere, is empty
        GFL_BGSystemClearCharCore(sLayers[i].bg, BGSYS_TILE_SIZE_16, 0, heapId);
        GFL_BGSystemLoadScript(sLayers[i].bg);
    }
}

static void GauntletMoveMaestroScreen_ReleaseLayers(void) {
    u32 i;

    for (i = 0; i < NELEMS(sLayers); i++) {
        GFL_BGSystemSetBGEnabled(sLayers[i].bg, FALSE);
        GFL_BGSystemMoveBG(sLayers[i].bg, BG_MOVE_SET_X, 0);
        GFL_BGSystemMoveBG(sLayers[i].bg, BG_MOVE_SET_Y, 0);
        GFL_BGSystemReleaseBG(sLayers[i].bg);
    }
}

static const MoveMaestroBackground *GauntletMoveMaestroScreen_GetBackground(u32 type) {
    u32 i;

    for (i = 0; i < NELEMS(sBackgrounds); i++) {
        if (sBackgrounds[i].type == type) {
            return &sBackgrounds[i];
        }
    }
    return &sBackgrounds[0];
}

// Loads a type's background to its layer, its tiles, palette and screen, and shows it from the start of its drift
static void GauntletMoveMaestroScreen_ShowBackground(GauntletMoveMaestroScreen *screen, u32 type) {
    ArcTool *arc = GFL_ArcSystemCreateFileHandle(ARCID_FIELD_MENU, screen->heapId);

    screen->background = GauntletMoveMaestroScreen_GetBackground(type);
    screen->drift = 0;
    GFL_G2DIOLoadArcNCLRDefault(arc, screen->background->palette, PALTYPE_SUB_BG,
                                MOVE_MAESTRO_BACKGROUND_PALETTE * MOVE_MAESTRO_PALETTE_SIZE, MOVE_MAESTRO_PALETTE_SIZE,
                                screen->heapId);
    GFL_BGSystemLoadArcNCGRStatic(arc, screen->background->characters, MOVE_MAESTRO_BG_BACKGROUND,
                                  MOVE_MAESTRO_BACKGROUND_TILES, 0, FALSE, screen->heapId);
    GFL_G2DIOLoadNSCRSync(arc, screen->background->screen, MOVE_MAESTRO_BG_BACKGROUND, 0, MOVE_MAESTRO_BACKGROUND_TILES,
                          0, FALSE, screen->heapId);
    GFL_ArcToolFree(arc);
    GFL_BGSystemMoveBG(MOVE_MAESTRO_BG_BACKGROUND, BG_MOVE_SET_X, 0);
    GFL_BGSystemMoveBG(MOVE_MAESTRO_BG_BACKGROUND, BG_MOVE_SET_Y, 0);
}

static void GauntletMoveMaestroScreen_Drift(GauntletMoveMaestroScreen *screen) {
    int offset;

    screen->drift += MOVE_MAESTRO_DRIFT_SPEED;
    offset = (screen->drift >> MOVE_MAESTRO_DRIFT_SHIFT) & MOVE_MAESTRO_DRIFT_MASK;
    // Moving the layer's view down and to the right moves its picture up and to the left
    if (screen->background->drift == MOVE_MAESTRO_DRIFT_UP) {
        GFL_BGSystemMoveBGRequest(MOVE_MAESTRO_BG_BACKGROUND, BG_MOVE_SET_Y, offset);
    } else {
        GFL_BGSystemMoveBGRequest(MOVE_MAESTRO_BG_BACKGROUND, BG_MOVE_SET_X, offset);
    }
}

GauntletMoveMaestroScreen *GauntletMoveMaestroScreen_Create(HeapID heapId) {
    GauntletMoveMaestroScreen *screen =
        GFL_HeapAllocate(heapId, sizeof(GauntletMoveMaestroScreen), TRUE, "gauntlet_move_maestro_screen.c", __LINE__);
    ArcTool *arc;

    screen->heapId = heapId;
    screen->open = TRUE;
    G2S_BlendNone();
    GauntletMoveMaestroScreen_CreateLayers(heapId);
    arc = GFL_ArcSystemCreateFileHandle(ARCID_FIELD_MENU, heapId);
    GFL_G2DIOLoadArcNCLRDefault(arc, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_SCREEN_NCLR, PALTYPE_SUB_BG,
                                MOVE_MAESTRO_SCREEN_PALETTE * MOVE_MAESTRO_PALETTE_SIZE, MOVE_MAESTRO_PALETTE_SIZE,
                                heapId);
    GFL_ArcToolFree(arc);
    GauntletMoveMaestroScreen_ShowBackground(screen, TYPE_FIRE);
    GFL_BGSystemSetBGEnabled(MOVE_MAESTRO_BG_BACKGROUND, TRUE);
    GFL_NetSetIconScreen(FALSE, heapId);
    return screen;
}

void GauntletMoveMaestroScreen_Free(GauntletMoveMaestroScreen *screen) {
    GauntletMoveMaestroScreen_ReleaseLayers();
    GFL_HeapFree(screen);
}

void GauntletMoveMaestroScreen_Update(GauntletMoveMaestroScreen *screen, BOOL acceptsInput) {
    GauntletMoveMaestroScreen_Drift(screen);
    if (!screen->open || !acceptsInput) {
        return;
    }
    if (GCTX_HIDGetPressedKeys() & PAD_BUTTON_B) {
        GFL_SoundSEPlay(SEQ_SE_CANCEL1);
        screen->open = FALSE;
    }
}

BOOL GauntletMoveMaestroScreen_IsOpen(GauntletMoveMaestroScreen *screen) {
    return screen->open;
}
