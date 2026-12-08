// Gauntlet: the Move Maestro's menu, the prototype of .scratch/move-maestro-prototype/spec.md. It is a screen of the
// field's bottom-screen table (field/menu/menu_subscreen.c), which the Debug island's Move Maestro opens with
// FieldSubscreenChange, so the island stays on the top screen; his script waits until the screen says it is closed,
// and FieldSubscreenReturn gives the bottom screen back to what it showed. The screen owns the sub engine's four
// layers and the sprites it makes while it is up and gives them back when it ends; nothing in it touches the save.
//
// It opens on the moves on offer (gauntlet_move_maestro.c) and nothing else: under a title, each move is a card in its
// type's colors, like the game's own move buttons, with the move's name and its type and category icons, two cards to
// a row, with the cursor on the first. Behind them the highlighted move's type drifts, flames up for Fire and waves
// across for Water, and a change of type cross-fades from the one background to the other. A, or a touch of its card,
// opens the move's Move variants, each row of a list named by its kind, with the cursor on the first, and only then
// the move's name and icons in the header and a panel of its data: the Base move against the highlighted Move variant,
// read from the game's move data and compared by gauntlet_move_maestro.c, a changed row reading as the Base move's
// value, an arrow and the Move variant's in green where it is better for the player and red where it is worse, the
// user effect a line of its own in the same colors, then the Move variant's description and its price beside the
// Heart Scale's icon. The background stays the move's. A, or a touch, on a Move variant plays the confirm sound and
// does nothing else; B, or the Back button, goes back to the cards with the cursor on the move it left, and closes the
// screen from there. The D-pad moves the cursor and stops at the ends, as the field's lists do, and buttons and touch
// go through the game's CursorMove together; neither does anything while the screen fades. Its art is members of the
// field menu's archive (NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_*, drawn by tools/gauntlet/move_maestro_art.py), its
// layout the approved mock-ups' (tools/gauntlet/move_maestro_mockup.py, which tools/gauntlet/test_move_maestro_menu.py
// checks it against), and its words lines of the Debug island's text bank.

#include "types.h"
#include "constants/arc.h"
#include "constants/battle.h"
#include "constants/items.h"
#include "constants/narc_field_menu.h"
#include "constants/script_text_banks.h"
#include "constants/sound.h"
#include "constants/text_banks.h"
#include "constants/types.h"
#include "gauntlet/gauntlet_move_maestro.h"
#include "gauntlet/gauntlet_move_maestro_screen.h"
#include "gfl/archive/archive_arc_tool.h"
#include "gfl/archive/archive_arc_util.h"
#include "gfl/graphics/graphics_bg_system.h"
#include "gfl/graphics/graphics_bmp.h"
#include "gfl/graphics/graphics_bmp_window.h"
#include "gfl/graphics/graphics_cell_actor.h"
#include "gfl/heap/heap.h"
#include "gfl/net/net_gfl_net.h"
#include "gfl/text/text_message_data.h"
#include "gfl/text/text_string_buffer.h"
#include "nitro/gx.h"
#include "nitro/hw.h"
#include "pml/pml_item.h"
#include "pml/pml_move_tool.h"
#include "system/sound/sound_system.h"
#include "system/ui/ui_app_menu_common.h"
#include "system/ui/ui_cursor_move.h"
#include "system/ui/ui_gf_font.h"
#include "system/ui/ui_print_system.h"
#include "system/ui/ui_string_tool.h"
#include "system/ui/ui_word_set.h"
#include "text/script/gauntlet_debug_island.h"

// The screen's layers, the sub engine's four BGs: the text over the panels over the highlighted type's background, and
// the previous type's background under it while the type changes
enum {
    MOVE_MAESTRO_BG_TEXT = BGSYS_BG_SUB,
    MOVE_MAESTRO_BG_PANELS,
    MOVE_MAESTRO_BG_BACKGROUND,
    MOVE_MAESTRO_BG_PREVIOUS_BACKGROUND,
    MOVE_MAESTRO_BG_END,
};

// The field gives the bottom screen 32 KB of BG VRAM (VRAM H). Every layer's tiles start at its start: the panels'
// and the backgrounds' tiles take the first 160 tiles, at these tile numbers, each background with room for the
// largest, the text's windows the tiles after them up to 0x6000, and the four screens the last 8 KB
#define MOVE_MAESTRO_PANEL_TILES 0
#define MOVE_MAESTRO_BACKGROUND_TILES 32
#define MOVE_MAESTRO_PREVIOUS_BACKGROUND_TILES 96
#define MOVE_MAESTRO_SHARED_TILES 160
#define MOVE_MAESTRO_SHARED_TILES_SIZE (MOVE_MAESTRO_SHARED_TILES * BGSYS_TILE_SIZE_16)
#define MOVE_MAESTRO_TEXT_TILES_SIZE 0x6000

// The sub engine's BG palette banks: the screen's own, for the panels and the text, the background's, which its
// screen names, the previous background's, and from MOVE_MAESTRO_CARD_PALETTE one for each card, its move's type's
// palette, whose colors after the background's are the card's
#define MOVE_MAESTRO_SCREEN_PALETTE 0
#define MOVE_MAESTRO_BACKGROUND_PALETTE 1
#define MOVE_MAESTRO_PREVIOUS_BACKGROUND_PALETTE 2
#define MOVE_MAESTRO_CARD_PALETTE 3
#define MOVE_MAESTRO_PALETTE_SIZE 0x20
// A screen entry's flips and palette bank
#define MOVE_MAESTRO_HFLIP (1 << 10)
#define MOVE_MAESTRO_VFLIP (1 << 11)
#define MOVE_MAESTRO_PALETTE_SHIFT 12

// The colors of the screen's palette (move_maestro_art.py's SCREEN_COLORS) that the text uses
#define MOVE_MAESTRO_COLOR_TEXT 7
#define MOVE_MAESTRO_COLOR_TEXT_SHADOW 8
#define MOVE_MAESTRO_COLOR_RED 9
#define MOVE_MAESTRO_COLOR_RED_SHADOW 10
#define MOVE_MAESTRO_COLOR_GREEN 11
#define MOVE_MAESTRO_COLOR_GREEN_SHADOW 12
#define MOVE_MAESTRO_COLOR_WHITE 13
#define MOVE_MAESTRO_COLOR_DARK_SHADOW 14
#define MOVE_MAESTRO_COLOR_LABEL 15
#define MOVE_MAESTRO_PRINT_SAME PRINT_COLOR(MOVE_MAESTRO_COLOR_TEXT, MOVE_MAESTRO_COLOR_TEXT_SHADOW, 0)
#define MOVE_MAESTRO_PRINT_LABEL PRINT_COLOR(MOVE_MAESTRO_COLOR_LABEL, MOVE_MAESTRO_COLOR_TEXT_SHADOW, 0)
#define MOVE_MAESTRO_PRINT_HEADER PRINT_COLOR(MOVE_MAESTRO_COLOR_WHITE, MOVE_MAESTRO_COLOR_DARK_SHADOW, 0)
#define MOVE_MAESTRO_PRINT_BETTER PRINT_COLOR(MOVE_MAESTRO_COLOR_GREEN, MOVE_MAESTRO_COLOR_GREEN_SHADOW, 0)
#define MOVE_MAESTRO_PRINT_WORSE PRINT_COLOR(MOVE_MAESTRO_COLOR_RED, MOVE_MAESTRO_COLOR_RED_SHADOW, 0)

// The panels' tiles, as res/gauntlet/move_maestro/panels.json names them
#define MOVE_MAESTRO_TILE_BLANK 0
#define MOVE_MAESTRO_TILE_FRAME_CORNER 1
#define MOVE_MAESTRO_TILE_FRAME_TOP 2
#define MOVE_MAESTRO_TILE_FRAME_SIDE 3
#define MOVE_MAESTRO_TILE_FILL 4
#define MOVE_MAESTRO_TILE_ROW_END 5
#define MOVE_MAESTRO_TILE_ROW_MIDDLE 6
#define MOVE_MAESTRO_TILE_CURSOR_END 7
#define MOVE_MAESTRO_TILE_CURSOR_MIDDLE 8
#define MOVE_MAESTRO_TILE_CARD_CORNER 9
#define MOVE_MAESTRO_TILE_CARD_TOP 10
#define MOVE_MAESTRO_TILE_CARD_SIDE 11
#define MOVE_MAESTRO_TILE_CARD_BOTTOM_CORNER 12
#define MOVE_MAESTRO_TILE_CARD_BOTTOM 13
#define MOVE_MAESTRO_TILE_CARD_FILL 14
#define MOVE_MAESTRO_TILE_CARD_CURSOR_CORNER 15
#define MOVE_MAESTRO_TILE_CARD_CURSOR_TOP 16
#define MOVE_MAESTRO_TILE_CARD_CURSOR_SIDE 17
#define MOVE_MAESTRO_TILE_CARD_CURSOR_BOTTOM_CORNER 18
#define MOVE_MAESTRO_TILE_CARD_CURSOR_BOTTOM 19
// The cursor's card's tiles are the card's, this many after them
#define MOVE_MAESTRO_CARD_CURSOR_TILES (MOVE_MAESTRO_TILE_CARD_CURSOR_CORNER - MOVE_MAESTRO_TILE_CARD_CORNER)

// The bottom screen, in tiles, and the header's band of tiles at its top
#define MOVE_MAESTRO_SCREEN_WIDTH 32
#define MOVE_MAESTRO_SCREEN_HEIGHT 24
#define MOVE_MAESTRO_HEADER_HEIGHT 3

// The layout of the approved mock-ups: panels in tiles (x, y, width, height), text and icons in pixels. The header row
// holds the title in step one and the move's name and its type and category icons in step two, and the Back button,
// whose plate, as high as an icon and level with them, is drawn inside its tiles and is what touch takes
#define MOVE_MAESTRO_NAME_X 8
#define MOVE_MAESTRO_NAME_Y 4
#define MOVE_MAESTRO_TYPE_ICON_X 140
#define MOVE_MAESTRO_CATEGORY_ICON_X 176
#define MOVE_MAESTRO_ICON_Y 4
#define MOVE_MAESTRO_BACK_X 27
#define MOVE_MAESTRO_BACK_Y 0
#define MOVE_MAESTRO_BACK_WIDTH 4
#define MOVE_MAESTRO_BACK_HEIGHT 3
#define MOVE_MAESTRO_BACK_PLATE_X 2
#define MOVE_MAESTRO_BACK_PLATE_Y 4
#define MOVE_MAESTRO_BACK_PLATE_WIDTH 28
#define MOVE_MAESTRO_BACK_PLATE_HEIGHT 16
// Step one: a card a move, MOVE_MAESTRO_CARD_COLUMNS to a row under the header, and inside each, in pixels from its
// corner, the move's name and under it its type and category icons
#define MOVE_MAESTRO_CARD_X 1
#define MOVE_MAESTRO_CARD_Y 3
#define MOVE_MAESTRO_CARD_WIDTH 15
#define MOVE_MAESTRO_CARD_HEIGHT 5
#define MOVE_MAESTRO_CARD_COLUMNS 2
#define MOVE_MAESTRO_MAX_CARDS 8
#define MOVE_MAESTRO_CARD_NAME_X 10
#define MOVE_MAESTRO_CARD_NAME_Y 5
#define MOVE_MAESTRO_CARD_TYPE_ICON_X 10
#define MOVE_MAESTRO_CARD_CATEGORY_ICON_X 46
#define MOVE_MAESTRO_CARD_ICON_Y 19
// The tiles of a card's name's window: inside its border, from its top, as high as the font's line from the name's y
#define MOVE_MAESTRO_CARD_NAME_HEIGHT 3
// Step two: the list, two tiles a row inside a frame, each row a Move variant's kind
#define MOVE_MAESTRO_LIST_X 0
#define MOVE_MAESTRO_LIST_Y 3
#define MOVE_MAESTRO_LIST_WIDTH 15
#define MOVE_MAESTRO_LIST_KIND_X 12
#define MOVE_MAESTRO_ROW_HEIGHT 2
// The rows of the list that fit above the price panel
#define MOVE_MAESTRO_MAX_ROWS 4
// The price panel under the list in step two: its label, the Heart Scale's icon and the price
#define MOVE_MAESTRO_PRICE_X 0
#define MOVE_MAESTRO_PRICE_Y 13
#define MOVE_MAESTRO_PRICE_WIDTH 15
#define MOVE_MAESTRO_PRICE_HEIGHT 4
#define MOVE_MAESTRO_PRICE_LABEL_X 12
#define MOVE_MAESTRO_PRICE_TEXT_Y 112
#define MOVE_MAESTRO_PRICE_ICON_X 47
#define MOVE_MAESTRO_PRICE_ICON_Y 107
#define MOVE_MAESTRO_PRICE_VALUE_X 72
// The panel of the move's data: a label and a value a row, the value right-aligned, or in step two the Base move's
// value, an arrow and the Move variant's
#define MOVE_MAESTRO_DATA_X 15
#define MOVE_MAESTRO_DATA_Y 3
#define MOVE_MAESTRO_DATA_WIDTH 17
#define MOVE_MAESTRO_DATA_HEIGHT 14
#define MOVE_MAESTRO_DATA_LABEL_X 128
#define MOVE_MAESTRO_DATA_BEFORE_RIGHT 214
#define MOVE_MAESTRO_DATA_ARROW_X 218
#define MOVE_MAESTRO_DATA_VALUE_RIGHT 247
#define MOVE_MAESTRO_DATA_TEXT_Y 28
#define MOVE_MAESTRO_DATA_PITCH 14
// The description, across the bottom, printed in one call, so that its lines are the game's renderer's 16 pixels apart
// as in the mock-ups (move_maestro_mockup.DESCRIPTION_PITCH)
#define MOVE_MAESTRO_DESCRIPTION_X 0
#define MOVE_MAESTRO_DESCRIPTION_Y 17
#define MOVE_MAESTRO_DESCRIPTION_WIDTH 32
#define MOVE_MAESTRO_DESCRIPTION_HEIGHT 7
#define MOVE_MAESTRO_DESCRIPTION_TEXT_X 8
#define MOVE_MAESTRO_DESCRIPTION_TEXT_Y 141

// The text's windows on the text layer, in tiles, each covering the text it holds. They are made for each step, since
// step two's would leave no room for step one's: the header's, then in step one a window for each card's name from
// MOVE_MAESTRO_WINDOW_FIRST_CARD, and in step two these
enum {
    MOVE_MAESTRO_WINDOW_HEADER,
    MOVE_MAESTRO_WINDOW_LIST,
    MOVE_MAESTRO_WINDOW_DATA,
    MOVE_MAESTRO_WINDOW_DESCRIPTION,
    MOVE_MAESTRO_WINDOW_PRICE,
    MOVE_MAESTRO_WINDOW_VARIANTS_COUNT,
};

#define MOVE_MAESTRO_WINDOW_FIRST_CARD 1
// Step one has the more windows
#define MOVE_MAESTRO_MAX_WINDOWS (MOVE_MAESTRO_WINDOW_FIRST_CARD + MOVE_MAESTRO_MAX_CARDS)

typedef struct {
    u8 x;
    u8 y;
    u8 width;
    u8 height;
} MoveMaestroWindow;

// The header's window, and step two's others
static const MoveMaestroWindow sWindows[MOVE_MAESTRO_WINDOW_VARIANTS_COUNT] = {
    { 1, 0, 14, 3 },
    { MOVE_MAESTRO_LIST_X + 1, MOVE_MAESTRO_LIST_Y + 1, MOVE_MAESTRO_LIST_WIDTH - 1,
      MOVE_MAESTRO_MAX_ROWS * MOVE_MAESTRO_ROW_HEIGHT },
    { MOVE_MAESTRO_DATA_LABEL_X / 8, MOVE_MAESTRO_DATA_Y, 15, 13 },
    { MOVE_MAESTRO_DESCRIPTION_X + 1, MOVE_MAESTRO_DESCRIPTION_Y, MOVE_MAESTRO_DESCRIPTION_WIDTH - 2,
      MOVE_MAESTRO_DESCRIPTION_HEIGHT },
    { MOVE_MAESTRO_PRICE_X + 1, MOVE_MAESTRO_PRICE_TEXT_Y / 8, MOVE_MAESTRO_PRICE_WIDTH - 4, 2 },
};

// The panel's rows of a move's data (GAUNTLET_MOVE_MAESTRO_ROW_*) that have a label: all but the user effect, which
// is a line of its own under them
#define MOVE_MAESTRO_LABELLED_ROWS (GAUNTLET_MOVE_MAESTRO_ROW_EFFECT + 1)

static const u16 sRowLabels[MOVE_MAESTRO_LABELLED_ROWS] = {
    GauntletDebugIsland_Text_MoveMaestroPower,  GauntletDebugIsland_Text_MoveMaestroAccuracy,
    GauntletDebugIsland_Text_MoveMaestroPP,     GauntletDebugIsland_Text_MoveMaestroPriority,
    GauntletDebugIsland_Text_MoveMaestroTarget, GauntletDebugIsland_Text_MoveMaestroEffect,
};

// How the target row and the effect row name what the move data says; another target or condition is "Other"
typedef struct {
    u8 value;
    u16 message;
} MoveMaestroName;

static const MoveMaestroName sTargetNames[] = {
    { MOVE_TARGET_SELECTED, GauntletDebugIsland_Text_MoveMaestroOneTarget },
    { MOVE_TARGET_ALL_ADJACENT, GauntletDebugIsland_Text_MoveMaestroAllAdjacent },
};

static const MoveMaestroName sConditionNames[] = {
    { CONDITION_PARALYSIS, GauntletDebugIsland_Text_MoveMaestroParalysis },
    { CONDITION_SLEEP, GauntletDebugIsland_Text_MoveMaestroSleep },
    { CONDITION_FREEZE, GauntletDebugIsland_Text_MoveMaestroFreeze },
    { CONDITION_BURN, GauntletDebugIsland_Text_MoveMaestroBurn },
    { CONDITION_POISON, GauntletDebugIsland_Text_MoveMaestroPoison },
    { CONDITION_CONFUSION, GauntletDebugIsland_Text_MoveMaestroConfusion },
};

// The names of the kinds of Move variant, by GAUNTLET_MOVE_MAESTRO_KIND_*
static const u16 sKindNames[] = {
    GauntletDebugIsland_Text_MoveMaestroKindPower,
    GauntletDebugIsland_Text_MoveMaestroKindEffect,
    GauntletDebugIsland_Text_MoveMaestroKindPriority,
    GauntletDebugIsland_Text_MoveMaestroKindUserEffect,
};

// The menu's two steps: the moves on offer, then the highlighted move's Move variants
enum {
    MOVE_MAESTRO_STEP_MOVES,
    MOVE_MAESTRO_STEP_VARIANTS,
};

// The digits a number of the panel is printed with
#define MOVE_MAESTRO_NUMBER_DIGITS 3

// The Back button's entries, row by row, as res/gauntlet/move_maestro/panels.json gives them
typedef struct {
    u8 tile;
    BOOL hflip;
    BOOL vflip;
} MoveMaestroEntry;

static const MoveMaestroEntry sBackButton[MOVE_MAESTRO_BACK_WIDTH * MOVE_MAESTRO_BACK_HEIGHT] = {
    { 20, FALSE, FALSE }, { 21, FALSE, FALSE }, { 22, FALSE, FALSE }, { 20, TRUE, FALSE },
    { 23, FALSE, FALSE }, { 24, FALSE, FALSE }, { 25, FALSE, FALSE }, { 23, TRUE, FALSE },
    { 26, FALSE, FALSE }, { 27, FALSE, FALSE }, { 28, FALSE, FALSE }, { 26, TRUE, FALSE },
};

// The sprites: step two's header's type and category icons and the price panel's Heart Scale, then step one's type
// icon of each card and its category icon
enum {
    MOVE_MAESTRO_ACTOR_TYPE,
    MOVE_MAESTRO_ACTOR_CATEGORY,
    MOVE_MAESTRO_ACTOR_PRICE,
    MOVE_MAESTRO_ACTOR_CARD_TYPE,
    MOVE_MAESTRO_ACTOR_CARD_CATEGORY = MOVE_MAESTRO_ACTOR_CARD_TYPE + MOVE_MAESTRO_MAX_CARDS,
    MOVE_MAESTRO_ACTOR_COUNT = MOVE_MAESTRO_ACTOR_CARD_CATEGORY + MOVE_MAESTRO_MAX_CARDS,
};

#define MOVE_MAESTRO_CATEGORY_COUNT (MOVE_CATEGORY_SPECIAL + 1)
// The common menu archive's type icon palette holds three palettes, which the screen loads to the first of the sub
// engine's OBJ palettes
#define MOVE_MAESTRO_ICON_PALETTES 3
// A type or category icon is 32 by 16 pixels, and its cell is centred on its position
#define MOVE_MAESTRO_ICON_HALF_WIDTH 16
#define MOVE_MAESTRO_ICON_HALF_HEIGHT 8
// An item's icon is 32 by 32 pixels, centred too, and its palette goes to the OBJ palette after the type icons'
#define MOVE_MAESTRO_ITEM_ICON_HALF_SIZE 16
#define MOVE_MAESTRO_ITEM_ICON_PALETTE MOVE_MAESTRO_ICON_PALETTES
// The common menu archive's cells come in one file for each OBJ VRAM mapping
enum {
    MOVE_MAESTRO_MAPPING_32K,
    MOVE_MAESTRO_MAPPING_64K,
    MOVE_MAESTRO_MAPPING_128K,
};

// How fast a background drifts, in sixteenths of a pixel per frame of the screen: half a pixel
#define MOVE_MAESTRO_DRIFT_SPEED 8
#define MOVE_MAESTRO_DRIFT_SHIFT 4
// A background's layer repeats every 256 pixels both ways
#define MOVE_MAESTRO_DRIFT_MASK 0xff

// A change of type cross-fades the new background over the old one in 16 steps, 2 a frame of the screen: 8 frames
// of the field, about a quarter of a second
#define MOVE_MAESTRO_FADE_STEPS 16
#define MOVE_MAESTRO_FADE_SPEED 2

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

// Only Fire and Water are drawn; another type is a row here and its art
static const MoveMaestroBackground sBackgrounds[] = {
    { TYPE_FIRE, MOVE_MAESTRO_DRIFT_UP, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_FIRE_NCGR,
      NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_FIRE_NCLR, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_FIRE_NSCR },
    { TYPE_WATER, MOVE_MAESTRO_DRIFT_LEFT, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_WATER_NCGR,
      NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_WATER_NCLR, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_WATER_NSCR },
};

struct GauntletMoveMaestroScreen {
    HeapID heapId;
    BOOL open;
    // The step shown, the moves on offer that the first shows as cards and the one highlighted, the rows of the step,
    // its cards or the rows of its list, and in step two the highlighted Move variant of the highlighted move
    u8 step;
    u8 offerCount;
    u8 moveCursor;
    u8 rowCount;
    u8 variantCursor;
    // The background shown and how far it has drifted, in sixteenths of a pixel, and while the type changes, the
    // background it fades from, how far that one has drifted, and how far the fade has gone, out of
    // MOVE_MAESTRO_FADE_STEPS
    const MoveMaestroBackground *background;
    u32 drift;
    const MoveMaestroBackground *previousBackground;
    u32 previousDrift;
    u32 fade;
    // The cursor over the step's cards or rows, from the D-pad and from touch, and its positions: the cards or rows,
    // then the Back button, which only touch reaches, ended by TOUCH_RECT_END. There are more cards than rows
    CursorMove *cursor;
    CursorMoveData positions[MOVE_MAESTRO_MAX_CARDS + 2];
    // The text: the island's text bank for the screen's own words, and the game's move names, and the step's windows
    Font *font;
    MessageData *messages;
    MessageData *moveNames;
    WordSet *wordSet;
    StringBuf *format;
    StringBuf *text;
    u32 windowCount;
    BmpWindow *windows[MOVE_MAESTRO_MAX_WINDOWS];
    // The icons, the game's own: a type icon's characters for each move on offer, a category icon's for each category
    CellActorUnit *actorUnit;
    CellActor *actors[MOVE_MAESTRO_ACTOR_COUNT];
    u32 typeChars[MOVE_MAESTRO_MAX_CARDS];
    u32 categoryChars[MOVE_MAESTRO_CATEGORY_COUNT];
    u32 iconPalette;
    u32 iconCellAnims;
    // The Heart Scale's icon, the game's item icon
    u32 priceChars;
    u32 pricePalette;
    u32 priceCellAnims;
};

typedef struct {
    u8 bg;
    u8 screenBase;
    u32 charSize;
    u8 priority;
} MoveMaestroLayer;

// A layer of 256 by 256 pixels of 16-colour tiles
static const MoveMaestroLayer sLayers[MOVE_MAESTRO_BG_END - MOVE_MAESTRO_BG_TEXT] = {
    { MOVE_MAESTRO_BG_TEXT, GX_BG_SCRBASE(0x7800), MOVE_MAESTRO_TEXT_TILES_SIZE, 0 },
    { MOVE_MAESTRO_BG_PANELS, GX_BG_SCRBASE(0x7000), MOVE_MAESTRO_SHARED_TILES_SIZE, 1 },
    { MOVE_MAESTRO_BG_BACKGROUND, GX_BG_SCRBASE(0x6800), MOVE_MAESTRO_SHARED_TILES_SIZE, 2 },
    { MOVE_MAESTRO_BG_PREVIOUS_BACKGROUND, GX_BG_SCRBASE(0x6000), MOVE_MAESTRO_SHARED_TILES_SIZE, 3 },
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
            GX_BG_CHARBASE(0x0000),
            sLayers[i].charSize,
            GX_BG_EXTPLTT_01,
            sLayers[i].priority,
            GX_BG_AREAOVER_XLU,
            FALSE,
        };

        GFL_BGSystemSetBGEnabled(sLayers[i].bg, FALSE);
        GFL_BGSystemCreateBG(sLayers[i].bg, &setup, BGMODE_TEXT);
        GFL_BGSystemClearScript(sLayers[i].bg);
        GFL_BGSystemLoadScript(sLayers[i].bg);
    }
    // Tile 0, which a cleared screen shows everywhere, is empty, and the text's windows take their tiles after the
    // panels' and the backgrounds'
    GFL_BGSystemClearCharCore(MOVE_MAESTRO_BG_TEXT, BGSYS_TILE_SIZE_16, 0, heapId);
    GFL_BGSystemAllocCharAt(MOVE_MAESTRO_BG_TEXT, 0, MOVE_MAESTRO_SHARED_TILES);
}

static void GauntletMoveMaestroScreen_ReleaseLayers(void) {
    u32 i;

    GFL_BGSystemFreeCharMemory(MOVE_MAESTRO_BG_TEXT, 0, MOVE_MAESTRO_SHARED_TILES_SIZE);
    for (i = 0; i < NELEMS(sLayers); i++) {
        GFL_BGSystemSetBGEnabled(sLayers[i].bg, FALSE);
        GFL_BGSystemMoveBG(sLayers[i].bg, BG_MOVE_SET_X, 0);
        GFL_BGSystemMoveBG(sLayers[i].bg, BG_MOVE_SET_Y, 0);
        GFL_BGSystemReleaseBG(sLayers[i].bg);
    }
}

// Fills a rectangle of the panels' layer with one of the panels' tiles, flipped by the MOVE_MAESTRO_HFLIP and
// MOVE_MAESTRO_VFLIP bits OR'd into tile
static void GauntletMoveMaestroScreen_FillPanel(u16 tile, u8 x, u8 y, u8 width, u8 height) {
    GFL_BGSystemFillScriptArea(MOVE_MAESTRO_BG_PANELS, MOVE_MAESTRO_PANEL_TILES + tile, x, y, width, height,
                               MOVE_MAESTRO_SCREEN_PALETTE);
}

// A frame of width by height tiles at tile (x, y), filled with the panel's color (move_maestro_art.panel_entries)
static void GauntletMoveMaestroScreen_DrawFrame(u8 x, u8 y, u8 width, u8 height) {
    u8 right = x + width - 1;
    u8 bottom = y + height - 1;

    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_FILL, x + 1, y + 1, width - 2, height - 2);
    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_FRAME_TOP, x + 1, y, width - 2, 1);
    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_FRAME_TOP | MOVE_MAESTRO_VFLIP, x + 1, bottom, width - 2, 1);
    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_FRAME_SIDE, x, y + 1, 1, height - 2);
    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_FRAME_SIDE | MOVE_MAESTRO_HFLIP, right, y + 1, 1, height - 2);
    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_FRAME_CORNER, x, y, 1, 1);
    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_FRAME_CORNER | MOVE_MAESTRO_HFLIP, right, y, 1, 1);
    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_FRAME_CORNER | MOVE_MAESTRO_VFLIP, x, bottom, 1, 1);
    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_FRAME_CORNER | MOVE_MAESTRO_HFLIP | MOVE_MAESTRO_VFLIP, right,
                                        bottom, 1, 1);
}

// A row of the list, two tiles high from tile y, across the list's panel, the cursor's if cursor
// (move_maestro_art.row_entries)
static void GauntletMoveMaestroScreen_DrawRow(u8 y, BOOL cursor) {
    u16 end = cursor ? MOVE_MAESTRO_TILE_CURSOR_END : MOVE_MAESTRO_TILE_ROW_END;
    u16 middle = cursor ? MOVE_MAESTRO_TILE_CURSOR_MIDDLE : MOVE_MAESTRO_TILE_ROW_MIDDLE;
    u8 right = MOVE_MAESTRO_LIST_X + MOVE_MAESTRO_LIST_WIDTH - 1;
    u32 i;

    for (i = 0; i < MOVE_MAESTRO_ROW_HEIGHT; i++) {
        u16 flip = i == 0 ? 0 : MOVE_MAESTRO_VFLIP;

        GauntletMoveMaestroScreen_FillPanel(end | flip, MOVE_MAESTRO_LIST_X, y + i, 1, 1);
        GauntletMoveMaestroScreen_FillPanel(middle | flip, MOVE_MAESTRO_LIST_X + 1, y + i, MOVE_MAESTRO_LIST_WIDTH - 2,
                                            1);
        GauntletMoveMaestroScreen_FillPanel(end | flip | MOVE_MAESTRO_HFLIP, right, y + i, 1, 1);
    }
}

static u8 GauntletMoveMaestroScreen_GetRowY(u32 row) {
    return MOVE_MAESTRO_LIST_Y + 1 + row * MOVE_MAESTRO_ROW_HEIGHT;
}

// The row of the list that the cursor is on: the highlighted move's, or in step two the highlighted Move variant's
static u32 GauntletMoveMaestroScreen_GetCursorRow(GauntletMoveMaestroScreen *screen) {
    return screen->step == MOVE_MAESTRO_STEP_MOVES ? screen->moveCursor : screen->variantCursor;
}

// The tile of the corner of the card of a move on offer
static u8 GauntletMoveMaestroScreen_GetCardX(u32 card) {
    return MOVE_MAESTRO_CARD_X + card % MOVE_MAESTRO_CARD_COLUMNS * MOVE_MAESTRO_CARD_WIDTH;
}

static u8 GauntletMoveMaestroScreen_GetCardY(u32 card) {
    return MOVE_MAESTRO_CARD_Y + card / MOVE_MAESTRO_CARD_COLUMNS * MOVE_MAESTRO_CARD_HEIGHT;
}

// Fills a rectangle of the panels' layer with one of a card's tiles, flipped by MOVE_MAESTRO_HFLIP OR'd into tile, in
// its move's type's palette
static void GauntletMoveMaestroScreen_FillCard(u16 tile, u32 card, u8 x, u8 y, u8 width, u8 height) {
    GFL_BGSystemFillScriptArea(MOVE_MAESTRO_BG_PANELS, MOVE_MAESTRO_PANEL_TILES + tile, x, y, width, height,
                               MOVE_MAESTRO_CARD_PALETTE + card);
}

// The card of a move on offer, the cursor's if cursor (move_maestro_art.card_entries)
static void GauntletMoveMaestroScreen_DrawCard(u32 card, BOOL cursor) {
    u16 shift = cursor ? MOVE_MAESTRO_CARD_CURSOR_TILES : 0;
    u8 x = GauntletMoveMaestroScreen_GetCardX(card);
    u8 y = GauntletMoveMaestroScreen_GetCardY(card);
    u8 right = x + MOVE_MAESTRO_CARD_WIDTH - 1;
    u8 bottom = y + MOVE_MAESTRO_CARD_HEIGHT - 1;
    u8 innerWidth = MOVE_MAESTRO_CARD_WIDTH - 2;
    u8 innerHeight = MOVE_MAESTRO_CARD_HEIGHT - 2;

    GauntletMoveMaestroScreen_FillCard(MOVE_MAESTRO_TILE_CARD_FILL, card, x + 1, y + 1, innerWidth, innerHeight);
    GauntletMoveMaestroScreen_FillCard(MOVE_MAESTRO_TILE_CARD_TOP + shift, card, x + 1, y, innerWidth, 1);
    GauntletMoveMaestroScreen_FillCard(MOVE_MAESTRO_TILE_CARD_BOTTOM + shift, card, x + 1, bottom, innerWidth, 1);
    GauntletMoveMaestroScreen_FillCard(MOVE_MAESTRO_TILE_CARD_SIDE + shift, card, x, y + 1, 1, innerHeight);
    GauntletMoveMaestroScreen_FillCard((MOVE_MAESTRO_TILE_CARD_SIDE + shift) | MOVE_MAESTRO_HFLIP, card, right, y + 1,
                                       1, innerHeight);
    GauntletMoveMaestroScreen_FillCard(MOVE_MAESTRO_TILE_CARD_CORNER + shift, card, x, y, 1, 1);
    GauntletMoveMaestroScreen_FillCard((MOVE_MAESTRO_TILE_CARD_CORNER + shift) | MOVE_MAESTRO_HFLIP, card, right, y, 1,
                                       1);
    GauntletMoveMaestroScreen_FillCard(MOVE_MAESTRO_TILE_CARD_BOTTOM_CORNER + shift, card, x, bottom, 1, 1);
    GauntletMoveMaestroScreen_FillCard((MOVE_MAESTRO_TILE_CARD_BOTTOM_CORNER + shift) | MOVE_MAESTRO_HFLIP, card, right,
                                       bottom, 1, 1);
}

// Draws the Back button, which stays through both steps
static void GauntletMoveMaestroScreen_DrawBackButton(void) {
    u32 i;

    for (i = 0; i < NELEMS(sBackButton); i++) {
        u16 tile = sBackButton[i].tile;

        if (sBackButton[i].hflip) {
            tile |= MOVE_MAESTRO_HFLIP;
        }
        if (sBackButton[i].vflip) {
            tile |= MOVE_MAESTRO_VFLIP;
        }
        GauntletMoveMaestroScreen_FillPanel(tile, MOVE_MAESTRO_BACK_X + i % MOVE_MAESTRO_BACK_WIDTH,
                                            MOVE_MAESTRO_BACK_Y + i / MOVE_MAESTRO_BACK_WIDTH, 1, 1);
    }
}

// Draws the step's cards or the rows of its list, the cursor's on the highlighted one
static void GauntletMoveMaestroScreen_DrawRows(GauntletMoveMaestroScreen *screen) {
    u32 cursorRow = GauntletMoveMaestroScreen_GetCursorRow(screen);
    u32 i;

    for (i = 0; i < screen->rowCount; i++) {
        if (screen->step == MOVE_MAESTRO_STEP_MOVES) {
            GauntletMoveMaestroScreen_DrawCard(i, i == cursorRow);
        } else {
            GauntletMoveMaestroScreen_DrawRow(GauntletMoveMaestroScreen_GetRowY(i), i == cursorRow);
        }
    }
    GFL_BGSystemQueueScriptLoad(MOVE_MAESTRO_BG_PANELS);
}

// Draws the step's panels over what the other step left under the header, which the background shows through: the
// cards in step one, and in step two the list, its frame as long as its rows, the price panel under it, the data
// panel and the description's
static void GauntletMoveMaestroScreen_DrawStepPanels(GauntletMoveMaestroScreen *screen) {
    GauntletMoveMaestroScreen_FillPanel(MOVE_MAESTRO_TILE_BLANK, 0, MOVE_MAESTRO_HEADER_HEIGHT,
                                        MOVE_MAESTRO_SCREEN_WIDTH,
                                        MOVE_MAESTRO_SCREEN_HEIGHT - MOVE_MAESTRO_HEADER_HEIGHT);
    if (screen->step == MOVE_MAESTRO_STEP_VARIANTS) {
        GauntletMoveMaestroScreen_DrawFrame(MOVE_MAESTRO_LIST_X, MOVE_MAESTRO_LIST_Y, MOVE_MAESTRO_LIST_WIDTH,
                                            2 + screen->rowCount * MOVE_MAESTRO_ROW_HEIGHT);
        GauntletMoveMaestroScreen_DrawFrame(MOVE_MAESTRO_PRICE_X, MOVE_MAESTRO_PRICE_Y, MOVE_MAESTRO_PRICE_WIDTH,
                                            MOVE_MAESTRO_PRICE_HEIGHT);
        GauntletMoveMaestroScreen_DrawFrame(MOVE_MAESTRO_DATA_X, MOVE_MAESTRO_DATA_Y, MOVE_MAESTRO_DATA_WIDTH,
                                            MOVE_MAESTRO_DATA_HEIGHT);
        GauntletMoveMaestroScreen_DrawFrame(MOVE_MAESTRO_DESCRIPTION_X, MOVE_MAESTRO_DESCRIPTION_Y,
                                            MOVE_MAESTRO_DESCRIPTION_WIDTH, MOVE_MAESTRO_DESCRIPTION_HEIGHT);
    }
    GauntletMoveMaestroScreen_DrawRows(screen);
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

// Loads a type's background to a layer: its palette to a bank, its tiles from a tile number, and its screen, whose
// entries name MOVE_MAESTRO_BACKGROUND_PALETTE, moved to them
static void GauntletMoveMaestroScreen_LoadBackground(const MoveMaestroBackground *background, u32 bg, u32 tiles,
                                                     u32 paletteBank, HeapID heapId) {
    ArcTool *arc = GFL_ArcSystemCreateFileHandle(ARCID_FIELD_MENU, heapId);

    GFL_G2DIOLoadArcNCLRDefault(arc, background->palette, PALTYPE_SUB_BG, paletteBank * MOVE_MAESTRO_PALETTE_SIZE,
                                MOVE_MAESTRO_PALETTE_SIZE, heapId);
    GFL_BGSystemLoadArcNCGRStatic(arc, background->characters, bg, tiles, 0, FALSE, heapId);
    GFL_G2DIOLoadNSCRSync(arc, background->screen, bg, 0,
                          tiles + ((paletteBank - MOVE_MAESTRO_BACKGROUND_PALETTE) << MOVE_MAESTRO_PALETTE_SHIFT), 0,
                          FALSE, heapId);
    GFL_ArcToolFree(arc);
}

// Moves a background's layer to how far it has drifted, at once or at the next VBlank. Moving the layer's view down
// and to the right moves its picture up and to the left
static void GauntletMoveMaestroScreen_PlaceBackground(const MoveMaestroBackground *background, u32 bg, u32 drift,
                                                      BOOL now) {
    int offset = (drift >> MOVE_MAESTRO_DRIFT_SHIFT) & MOVE_MAESTRO_DRIFT_MASK;
    u8 axis = background->drift == MOVE_MAESTRO_DRIFT_UP ? BG_MOVE_SET_Y : BG_MOVE_SET_X;

    if (now) {
        GFL_BGSystemMoveBG(bg, BG_MOVE_SET_X, 0);
        GFL_BGSystemMoveBG(bg, BG_MOVE_SET_Y, 0);
        GFL_BGSystemMoveBG(bg, axis, offset);
    } else {
        GFL_BGSystemMoveBGRequest(bg, axis, offset);
    }
}

// Shows a type's background from the start of its drift, cross-fading from the one shown if that is another
static void GauntletMoveMaestroScreen_ShowBackground(GauntletMoveMaestroScreen *screen, u32 type) {
    const MoveMaestroBackground *background = GauntletMoveMaestroScreen_GetBackground(type);

    if (background == screen->background) {
        return;
    }
    if (screen->background != NULL) {
        // The old background goes under the new one where it was, and the new one comes in from nothing
        screen->previousBackground = screen->background;
        screen->previousDrift = screen->drift;
        screen->fade = 0;
        GauntletMoveMaestroScreen_LoadBackground(screen->previousBackground, MOVE_MAESTRO_BG_PREVIOUS_BACKGROUND,
                                                 MOVE_MAESTRO_PREVIOUS_BACKGROUND_TILES,
                                                 MOVE_MAESTRO_PREVIOUS_BACKGROUND_PALETTE, screen->heapId);
        GauntletMoveMaestroScreen_PlaceBackground(screen->previousBackground, MOVE_MAESTRO_BG_PREVIOUS_BACKGROUND,
                                                  screen->previousDrift, TRUE);
        GFL_BGSystemSetBGEnabled(MOVE_MAESTRO_BG_PREVIOUS_BACKGROUND, TRUE);
        G2x_SetBlendAlpha_(REG_DB_BLDCNT_ADDR, GX_BLEND_PLANEMASK_BG2, GX_BLEND_PLANEMASK_BG3, 0,
                           MOVE_MAESTRO_FADE_STEPS);
    }
    screen->background = background;
    screen->drift = 0;
    GauntletMoveMaestroScreen_LoadBackground(background, MOVE_MAESTRO_BG_BACKGROUND, MOVE_MAESTRO_BACKGROUND_TILES,
                                             MOVE_MAESTRO_BACKGROUND_PALETTE, screen->heapId);
    GauntletMoveMaestroScreen_PlaceBackground(background, MOVE_MAESTRO_BG_BACKGROUND, 0, TRUE);
}

// Ends a cross-fade at once, leaving the new background alone
static void GauntletMoveMaestroScreen_EndFade(GauntletMoveMaestroScreen *screen) {
    screen->previousBackground = NULL;
    G2S_BlendNone();
    GFL_BGSystemSetBGEnabled(MOVE_MAESTRO_BG_PREVIOUS_BACKGROUND, FALSE);
}

// Runs a frame of the backgrounds: each drifts its own way, and a cross-fade goes on a step
static void GauntletMoveMaestroScreen_UpdateBackgrounds(GauntletMoveMaestroScreen *screen) {
    screen->drift += MOVE_MAESTRO_DRIFT_SPEED;
    GauntletMoveMaestroScreen_PlaceBackground(screen->background, MOVE_MAESTRO_BG_BACKGROUND, screen->drift, FALSE);
    if (screen->previousBackground == NULL) {
        return;
    }
    screen->fade += MOVE_MAESTRO_FADE_SPEED;
    if (screen->fade >= MOVE_MAESTRO_FADE_STEPS) {
        GauntletMoveMaestroScreen_EndFade(screen);
        return;
    }
    screen->previousDrift += MOVE_MAESTRO_DRIFT_SPEED;
    GauntletMoveMaestroScreen_PlaceBackground(screen->previousBackground, MOVE_MAESTRO_BG_PREVIOUS_BACKGROUND,
                                              screen->previousDrift, FALSE);
    G2S_ChangeBlendAlpha(screen->fade, MOVE_MAESTRO_FADE_STEPS - screen->fade);
}

// The text

static void GauntletMoveMaestroScreen_CreateText(GauntletMoveMaestroScreen *screen) {
    screen->font = GFL_FontCreate(ARCID_FONT, 0, 0, FALSE, screen->heapId);
    screen->messages =
        GFL_MessageSystemLoadData(FALSE, ARCID_SCRIPT_MESSAGE, SCRIPT_TEXT_GAUNTLET_DEBUG_ISLAND, screen->heapId);
    screen->moveNames = GFL_MessageSystemLoadData(FALSE, ARCID_SYSTEM_MESSAGE, TEXT_BANK_MOVE_NAMES, screen->heapId);
    screen->wordSet = GFL_WordSetSystemCreateDefault(screen->heapId);
    screen->format = GFL_StringBufCreate(0x100, screen->heapId);
    screen->text = GFL_StringBufCreate(0x100, screen->heapId);
}

// Frees the step's windows, cleared from the text layer at once, so that no other window shows their tiles
static void GauntletMoveMaestroScreen_FreeWindows(GauntletMoveMaestroScreen *screen) {
    u32 i;

    for (i = 0; i < screen->windowCount; i++) {
        BmpWindow_ClearScreen(screen->windows[i]);
        BmpWindow_Free(screen->windows[i]);
    }
    screen->windowCount = 0;
    GFL_BGSystemLoadScript(MOVE_MAESTRO_BG_TEXT);
}

static void GauntletMoveMaestroScreen_AddWindow(GauntletMoveMaestroScreen *screen, u8 x, u8 y, u8 width, u8 height) {
    BmpWindow *window =
        BmpWindow_CreateDynamic(MOVE_MAESTRO_BG_TEXT, x, y, width, height, MOVE_MAESTRO_SCREEN_PALETTE, FALSE);

    GFL_BitmapFill(BmpWindow_GetBitmap(window), 0);
    screen->windows[screen->windowCount++] = window;
}

// Makes the step's windows in place of the other step's: the header's, then each card's name's in step one, or the
// list's, the data's, the description's and the price's in step two
static void GauntletMoveMaestroScreen_CreateWindows(GauntletMoveMaestroScreen *screen) {
    u32 i;

    GauntletMoveMaestroScreen_FreeWindows(screen);
    if (screen->step == MOVE_MAESTRO_STEP_MOVES) {
        GauntletMoveMaestroScreen_AddWindow(
            screen, sWindows[MOVE_MAESTRO_WINDOW_HEADER].x, sWindows[MOVE_MAESTRO_WINDOW_HEADER].y,
            sWindows[MOVE_MAESTRO_WINDOW_HEADER].width, sWindows[MOVE_MAESTRO_WINDOW_HEADER].height);
        for (i = 0; i < screen->rowCount; i++) {
            GauntletMoveMaestroScreen_AddWindow(screen, GauntletMoveMaestroScreen_GetCardX(i) + 1,
                                                GauntletMoveMaestroScreen_GetCardY(i), MOVE_MAESTRO_CARD_WIDTH - 2,
                                                MOVE_MAESTRO_CARD_NAME_HEIGHT);
        }
    } else {
        for (i = 0; i < MOVE_MAESTRO_WINDOW_VARIANTS_COUNT; i++) {
            GauntletMoveMaestroScreen_AddWindow(screen, sWindows[i].x, sWindows[i].y, sWindows[i].width,
                                                sWindows[i].height);
        }
    }
}

static void GauntletMoveMaestroScreen_FreeText(GauntletMoveMaestroScreen *screen) {
    GauntletMoveMaestroScreen_FreeWindows(screen);
    GFL_StringBufFree(screen->text);
    GFL_StringBufFree(screen->format);
    GFL_WordSetSystemFree(screen->wordSet);
    GFL_MessageDataFree(screen->moveNames);
    GFL_MessageDataFree(screen->messages);
    GFL_FontFree(screen->font);
}

// Prints screen->text into a window at a point of the screen in pixels, from its left or, where right, ending there
static void GauntletMoveMaestroScreen_Print(GauntletMoveMaestroScreen *screen, u32 window, int x, int y, u16 color,
                                            BOOL right) {
    BmpWindow *target = screen->windows[window];

    if (right) {
        x -= GFL_FontGetBlockWidth(screen->text, screen->font, 0);
    }
    GFL_TextRendererDrawToBitmapEx(BmpWindow_GetBitmap(target), x - BmpWindow_GetPositionX(target) * 8,
                                   y - BmpWindow_GetPositionY(target) * 8, screen->text, screen->font, color);
}

// Loads a line of the island's text bank into screen->text, with a number where it has one
static void GauntletMoveMaestroScreen_LoadLine(GauntletMoveMaestroScreen *screen, u32 message, int number) {
    GFL_MessageDataLoadStringBuffer(screen->messages, message, screen->format);
    WordSetNumber(screen->wordSet, 0, number, MOVE_MAESTRO_NUMBER_DIGITS, NUMBER_PAD_NONE, TRUE);
    GFL_WordSetFormatStringBuffer(screen->wordSet, screen->text, screen->format);
}

static u32 GauntletMoveMaestroScreen_FindName(const MoveMaestroName *names, u32 count, u32 value, u32 other) {
    u32 i;

    for (i = 0; i < count; i++) {
        if (names[i].value == value) {
            return names[i].message;
        }
    }
    return other;
}

// Loads a row's value of a move's data into screen->text
static void GauntletMoveMaestroScreen_LoadValue(GauntletMoveMaestroScreen *screen, u32 row,
                                                const GauntletMoveMaestroMoveData *data) {
    u32 message;

    switch (row) {
    case GAUNTLET_MOVE_MAESTRO_ROW_POWER:
        if (data->power == 0) {
            GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroNoNumber, 0);
        } else {
            GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroNumber, data->power);
        }
        break;
    case GAUNTLET_MOVE_MAESTRO_ROW_ACCURACY:
        if (GauntletMoveMaestro_NeverMisses(data->accuracy)) {
            GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroNoNumber, 0);
        } else {
            GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroNumber, data->accuracy);
        }
        break;
    case GAUNTLET_MOVE_MAESTRO_ROW_PP:
        GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroNumber, data->pp);
        break;
    case GAUNTLET_MOVE_MAESTRO_ROW_PRIORITY:
        if (data->priority > 0) {
            GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroPlusNumber, data->priority);
        } else if (data->priority < 0) {
            GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroMinusNumber,
                                               -data->priority);
        } else {
            GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroNumber, 0);
        }
        break;
    case GAUNTLET_MOVE_MAESTRO_ROW_TARGET:
        message = GauntletMoveMaestroScreen_FindName(sTargetNames, NELEMS(sTargetNames), data->target,
                                                     GauntletDebugIsland_Text_MoveMaestroOtherTarget);
        GauntletMoveMaestroScreen_LoadLine(screen, message, 0);
        break;
    case GAUNTLET_MOVE_MAESTRO_ROW_EFFECT:
        if (data->condition == CONDITION_NONE) {
            GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroNoEffect, 0);
        } else {
            message = GauntletMoveMaestroScreen_FindName(sConditionNames, NELEMS(sConditionNames), data->condition,
                                                         GauntletDebugIsland_Text_MoveMaestroOtherEffect);
            GauntletMoveMaestroScreen_LoadLine(screen, message, data->conditionChance);
        }
        break;
    }
}

// Prints step one: the title, and each card's move's name
static void GauntletMoveMaestroScreen_PrintCards(GauntletMoveMaestroScreen *screen) {
    u32 i;

    GFL_MessageDataLoadStringBuffer(screen->messages, GauntletDebugIsland_Text_MoveMaestroChooseMove, screen->text);
    GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_HEADER, MOVE_MAESTRO_NAME_X, MOVE_MAESTRO_NAME_Y,
                                    MOVE_MAESTRO_PRINT_HEADER, FALSE);
    for (i = 0; i < screen->rowCount; i++) {
        GFL_MessageDataLoadStringBuffer(screen->moveNames, GauntletMoveMaestro_GetOfferedMove(i), screen->text);
        GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_FIRST_CARD + i,
                                        GauntletMoveMaestroScreen_GetCardX(i) * 8 + MOVE_MAESTRO_CARD_NAME_X,
                                        GauntletMoveMaestroScreen_GetCardY(i) * 8 + MOVE_MAESTRO_CARD_NAME_Y,
                                        MOVE_MAESTRO_PRINT_SAME, FALSE);
    }
    for (i = 0; i < screen->windowCount; i++) {
        BmpWindow_Transfer(screen->windows[i]);
    }
}

// Prints step two's list: the highlighted move's Move variants, each named by its kind
static void GauntletMoveMaestroScreen_PrintList(GauntletMoveMaestroScreen *screen) {
    u32 i;

    for (i = 0; i < screen->rowCount; i++) {
        const GauntletMoveMaestroVariant *variant = GauntletMoveMaestro_GetVariant(screen->moveCursor, i);

        GFL_MessageDataLoadStringBuffer(screen->messages, sKindNames[variant->kind], screen->text);
        GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_LIST, MOVE_MAESTRO_LIST_KIND_X,
                                        GauntletMoveMaestroScreen_GetRowY(i) * 8, MOVE_MAESTRO_PRINT_SAME, FALSE);
    }
    BmpWindow_Transfer(screen->windows[MOVE_MAESTRO_WINDOW_LIST]);
}

// The colors of a Move variant's value: green where it is better for the player, red where it is worse
static u16 GauntletMoveMaestroScreen_GetVerdictColor(u8 verdict) {
    switch (verdict) {
    case GAUNTLET_MOVE_MAESTRO_VERDICT_BETTER:
        return MOVE_MAESTRO_PRINT_BETTER;
    case GAUNTLET_MOVE_MAESTRO_VERDICT_WORSE:
        return MOVE_MAESTRO_PRINT_WORSE;
    default:
        return MOVE_MAESTRO_PRINT_SAME;
    }
}

// Prints a labelled row of the panel: its label and its value, or, where the Move variant changes it, the Base move's
// value, an arrow, and the Move variant's value in its verdict's color
static void GauntletMoveMaestroScreen_PrintRow(GauntletMoveMaestroScreen *screen, u32 row,
                                               const GauntletMoveMaestroMoveData *base,
                                               const GauntletMoveMaestroMoveData *after, u8 verdict) {
    int y = MOVE_MAESTRO_DATA_TEXT_Y + MOVE_MAESTRO_DATA_PITCH * row;

    GFL_MessageDataLoadStringBuffer(screen->messages, sRowLabels[row], screen->text);
    GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_DATA, MOVE_MAESTRO_DATA_LABEL_X, y,
                                    MOVE_MAESTRO_PRINT_LABEL, FALSE);
    GauntletMoveMaestroScreen_LoadValue(screen, row, base);
    if (verdict == GAUNTLET_MOVE_MAESTRO_VERDICT_UNCHANGED) {
        GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_DATA, MOVE_MAESTRO_DATA_VALUE_RIGHT, y,
                                        MOVE_MAESTRO_PRINT_SAME, TRUE);
        return;
    }
    GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_DATA, MOVE_MAESTRO_DATA_BEFORE_RIGHT, y,
                                    MOVE_MAESTRO_PRINT_SAME, TRUE);
    GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroArrow, 0);
    GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_DATA, MOVE_MAESTRO_DATA_ARROW_X, y,
                                    MOVE_MAESTRO_PRINT_SAME, FALSE);
    // No Move variant changes the condition, so the effect's new value is its chance alone
    if (row == GAUNTLET_MOVE_MAESTRO_ROW_EFFECT) {
        GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroPercent, after->conditionChance);
    } else {
        GauntletMoveMaestroScreen_LoadValue(screen, row, after);
    }
    GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_DATA, MOVE_MAESTRO_DATA_VALUE_RIGHT, y,
                                    GauntletMoveMaestroScreen_GetVerdictColor(verdict), TRUE);
}

// Prints a Move variant's own lines: what it does to the user, a line of its own in its verdict's color, its
// description, and its price beside the Heart Scale's icon
static void GauntletMoveMaestroScreen_PrintVariant(GauntletMoveMaestroScreen *screen,
                                                   const GauntletMoveMaestroVariant *variant,
                                                   const GauntletMoveMaestroMoveData *after, const u8 *verdicts) {
    if (after->userHp > 0) {
        GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroUserHealsHP, after->userHp);
    } else if (after->userHp < 0) {
        GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroUserLosesHP, -after->userHp);
    }
    if (after->userHp != 0) {
        GauntletMoveMaestroScreen_Print(
            screen, MOVE_MAESTRO_WINDOW_DATA, MOVE_MAESTRO_DATA_LABEL_X,
            MOVE_MAESTRO_DATA_TEXT_Y + MOVE_MAESTRO_DATA_PITCH * GAUNTLET_MOVE_MAESTRO_ROW_USER_EFFECT,
            GauntletMoveMaestroScreen_GetVerdictColor(verdicts[GAUNTLET_MOVE_MAESTRO_ROW_USER_EFFECT]), FALSE);
    }
    GFL_MessageDataLoadStringBuffer(screen->messages, variant->description, screen->text);
    GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_DESCRIPTION, MOVE_MAESTRO_DESCRIPTION_TEXT_X,
                                    MOVE_MAESTRO_DESCRIPTION_TEXT_Y, MOVE_MAESTRO_PRINT_SAME, FALSE);
    GFL_MessageDataLoadStringBuffer(screen->messages, GauntletDebugIsland_Text_MoveMaestroPrice, screen->text);
    GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_PRICE, MOVE_MAESTRO_PRICE_LABEL_X,
                                    MOVE_MAESTRO_PRICE_TEXT_Y, MOVE_MAESTRO_PRINT_LABEL, FALSE);
    GauntletMoveMaestroScreen_LoadLine(screen, GauntletDebugIsland_Text_MoveMaestroPriceHeartScales, variant->price);
    GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_PRICE, MOVE_MAESTRO_PRICE_VALUE_X,
                                    MOVE_MAESTRO_PRICE_TEXT_Y, MOVE_MAESTRO_PRINT_SAME, FALSE);
}

// Draws step two's panel: the highlighted move's name in the header, and its data, read from the game's move data,
// against the highlighted Move variant, as GauntletMoveMaestro_CompareVariant judges each row
static void GauntletMoveMaestroScreen_DrawPanel(GauntletMoveMaestroScreen *screen) {
    u16 move = GauntletMoveMaestro_GetOfferedMove(screen->moveCursor);
    const GauntletMoveMaestroVariant *variant =
        GauntletMoveMaestro_GetVariant(screen->moveCursor, screen->variantCursor);
    GauntletMoveMaestroMoveData data;
    GauntletMoveMaestroMoveData after;
    u8 verdicts[GAUNTLET_MOVE_MAESTRO_ROW_COUNT];
    NNSG2dImageProxy proxy;
    u32 i;

    GauntletMoveMaestro_ReadBaseMove(move, &data);
    GauntletMoveMaestro_CompareVariant(&data, variant, &after, verdicts);
    for (i = 0; i < MOVE_MAESTRO_WINDOW_VARIANTS_COUNT; i++) {
        if (i != MOVE_MAESTRO_WINDOW_LIST) {
            GFL_BitmapFill(BmpWindow_GetBitmap(screen->windows[i]), 0);
        }
    }
    GFL_MessageDataLoadStringBuffer(screen->moveNames, move, screen->text);
    GauntletMoveMaestroScreen_Print(screen, MOVE_MAESTRO_WINDOW_HEADER, MOVE_MAESTRO_NAME_X, MOVE_MAESTRO_NAME_Y,
                                    MOVE_MAESTRO_PRINT_HEADER, FALSE);
    for (i = 0; i < MOVE_MAESTRO_LABELLED_ROWS; i++) {
        GauntletMoveMaestroScreen_PrintRow(screen, i, &data, &after, verdicts[i]);
    }
    GauntletMoveMaestroScreen_PrintVariant(screen, variant, &after, verdicts);
    for (i = 0; i < MOVE_MAESTRO_WINDOW_VARIANTS_COUNT; i++) {
        if (i != MOVE_MAESTRO_WINDOW_LIST) {
            BmpWindow_Transfer(screen->windows[i]);
        }
    }

    // The header's icons show the highlighted move's type, whose characters its card has, and its category
    CellActorSystem_GetCharProxy(screen->typeChars[screen->moveCursor], &proxy);
    CellActor_SetImageProxy(screen->actors[MOVE_MAESTRO_ACTOR_TYPE], &proxy);
    CellActor_SetPalette(screen->actors[MOVE_MAESTRO_ACTOR_TYPE], AppMenuCommon_GetTypeIconPaletteIndex(data.type),
                         CELL_ACTOR_PALETTE_REPLACE);
    CellActorSystem_GetCharProxy(screen->categoryChars[data.category], &proxy);
    CellActor_SetImageProxy(screen->actors[MOVE_MAESTRO_ACTOR_CATEGORY], &proxy);
    CellActor_SetPalette(screen->actors[MOVE_MAESTRO_ACTOR_CATEGORY],
                         AppMenuCommon_GetCategoryIconPaletteIndex(data.category), CELL_ACTOR_PALETTE_REPLACE);
}

// The icons

static u32 GauntletMoveMaestroScreen_GetObjMapping(void) {
    switch (GXS_GetOBJVRamModeChar()) {
    case GX_OBJVRAMMODE_CHAR_1D_32K:
        return MOVE_MAESTRO_MAPPING_32K;
    case GX_OBJVRAMMODE_CHAR_1D_64K:
        return MOVE_MAESTRO_MAPPING_64K;
    default:
        return MOVE_MAESTRO_MAPPING_128K;
    }
}

static CellActor *GauntletMoveMaestroScreen_CreateIcon(GauntletMoveMaestroScreen *screen, u32 chars, u32 palette, int x,
                                                       int y) {
    CellActorSetup setup;
    CellActor *actor;

    setup.x = x + MOVE_MAESTRO_ICON_HALF_WIDTH;
    setup.y = y + MOVE_MAESTRO_ICON_HALF_HEIGHT;
    setup.sequence = 0;
    setup.priority = 0;
    setup.bgPriority = 0;
    actor = CellActor_Create(screen->actorUnit, chars, screen->iconPalette, screen->iconCellAnims, &setup,
                             CELL_ACTOR_SURFACE_SUB, screen->heapId);
    CellActor_SetAutoAnim(actor, FALSE);
    CellActor_SetPalette(actor, palette, CELL_ACTOR_PALETTE_REPLACE);
    return actor;
}

// The price panel's Heart Scale, the item's own icon as the game's menus load an item's, shown in step two only
static void GauntletMoveMaestroScreen_CreatePriceIcon(GauntletMoveMaestroScreen *screen) {
    ArcTool *arc = GFL_ArcSystemCreateFileHandle(PML_ItemGetIconArcID(), screen->heapId);
    CellActorSetup setup;

    screen->pricePalette = CellActorSystem_LoadPlttRange(
        arc, GetItemGraphicsDataID(ITEM_HEART_SCALE, ITEM_FILE_ICON_PLTT), CELL_ACTOR_VRAM_SUB,
        MOVE_MAESTRO_ITEM_ICON_PALETTE * MOVE_MAESTRO_PALETTE_SIZE, 0, 1, screen->heapId);
    screen->priceChars = CellActorSystem_LoadChars(arc, GetItemGraphicsDataID(ITEM_HEART_SCALE, ITEM_FILE_ICON_CHAR),
                                                   FALSE, CELL_ACTOR_VRAM_SUB, screen->heapId);
    screen->priceCellAnims =
        CellActorSystem_LoadCellAnims(arc, PML_ItemGetIconCellDataID(), PML_ItemGetIconAnimDataID(), screen->heapId);
    GFL_ArcToolFree(arc);
    setup.x = MOVE_MAESTRO_PRICE_ICON_X + MOVE_MAESTRO_ITEM_ICON_HALF_SIZE;
    setup.y = MOVE_MAESTRO_PRICE_ICON_Y + MOVE_MAESTRO_ITEM_ICON_HALF_SIZE;
    setup.sequence = 0;
    setup.priority = 0;
    setup.bgPriority = 0;
    screen->actors[MOVE_MAESTRO_ACTOR_PRICE] =
        CellActor_Create(screen->actorUnit, screen->priceChars, screen->pricePalette, screen->priceCellAnims, &setup,
                         CELL_ACTOR_SURFACE_SUB, screen->heapId);
    CellActor_SetAutoAnim(screen->actors[MOVE_MAESTRO_ACTOR_PRICE], FALSE);
    CellActor_SetVisible(screen->actors[MOVE_MAESTRO_ACTOR_PRICE], FALSE);
}

static void GauntletMoveMaestroScreen_CreateIcons(GauntletMoveMaestroScreen *screen) {
    ArcTool *arc = GFL_ArcSystemCreateFileHandle(getUINarcIdx(), screen->heapId);
    u32 mapping = GauntletMoveMaestroScreen_GetObjMapping();
    u32 i;

    screen->actorUnit = CellActorUnit_Create(MOVE_MAESTRO_ACTOR_COUNT, 0, screen->heapId);
    screen->iconPalette =
        CellActorSystem_LoadPlttRange(arc, AppMenuCommon_GetTypeIconPaletteFile(), CELL_ACTOR_VRAM_SUB, 0, 0,
                                      MOVE_MAESTRO_ICON_PALETTES, screen->heapId);
    screen->iconCellAnims = CellActorSystem_LoadCellAnims(arc, AppMenuCommon_GetTypeIconCellFile(mapping),
                                                          AppMenuCommon_GetTypeIconAnimFile(mapping), screen->heapId);
    for (i = 0; i < MOVE_MAESTRO_CATEGORY_COUNT; i++) {
        screen->categoryChars[i] = CellActorSystem_LoadChars(arc, AppMenuCommon_GetCategoryIconCharFile(i), FALSE,
                                                             CELL_ACTOR_VRAM_SUB, screen->heapId);
    }
    for (i = 0; i < screen->offerCount; i++) {
        u16 move = GauntletMoveMaestro_GetOfferedMove(i);
        u32 type = PML_MoveGetParam(move, MOVE_PARAM_TYPE);
        u32 category = PML_MoveGetParam(move, MOVE_PARAM_CATEGORY);
        int x = GauntletMoveMaestroScreen_GetCardX(i) * 8;
        int y = GauntletMoveMaestroScreen_GetCardY(i) * 8 + MOVE_MAESTRO_CARD_ICON_Y;

        screen->typeChars[i] = CellActorSystem_LoadChars(arc, AppMenuCommon_GetTypeIconCharFile(type), FALSE,
                                                         CELL_ACTOR_VRAM_SUB, screen->heapId);
        screen->actors[MOVE_MAESTRO_ACTOR_CARD_TYPE + i] = GauntletMoveMaestroScreen_CreateIcon(
            screen, screen->typeChars[i], AppMenuCommon_GetTypeIconPaletteIndex(type),
            x + MOVE_MAESTRO_CARD_TYPE_ICON_X, y);
        screen->actors[MOVE_MAESTRO_ACTOR_CARD_CATEGORY + i] = GauntletMoveMaestroScreen_CreateIcon(
            screen, screen->categoryChars[category], AppMenuCommon_GetCategoryIconPaletteIndex(category),
            x + MOVE_MAESTRO_CARD_CATEGORY_ICON_X, y);
    }
    GFL_ArcToolFree(arc);
    // Which move's type and category step two's header shows is set as its panel is drawn
    screen->actors[MOVE_MAESTRO_ACTOR_TYPE] = GauntletMoveMaestroScreen_CreateIcon(
        screen, screen->typeChars[0], 0, MOVE_MAESTRO_TYPE_ICON_X, MOVE_MAESTRO_ICON_Y);
    screen->actors[MOVE_MAESTRO_ACTOR_CATEGORY] = GauntletMoveMaestroScreen_CreateIcon(
        screen, screen->categoryChars[0], 0, MOVE_MAESTRO_CATEGORY_ICON_X, MOVE_MAESTRO_ICON_Y);
    GauntletMoveMaestroScreen_CreatePriceIcon(screen);
    GFL_BGSystemSetBGEnabledB(GX_PLANEMASK_OBJ, TRUE);
}

static void GauntletMoveMaestroScreen_FreeIcons(GauntletMoveMaestroScreen *screen) {
    u32 i;

    CellActor_Delete(screen->actors[MOVE_MAESTRO_ACTOR_TYPE]);
    CellActor_Delete(screen->actors[MOVE_MAESTRO_ACTOR_CATEGORY]);
    CellActor_Delete(screen->actors[MOVE_MAESTRO_ACTOR_PRICE]);
    CellActorSystem_FreeChars(screen->priceChars);
    CellActorSystem_FreeCellAnims(screen->priceCellAnims);
    CellActorSystem_FreePltt(screen->pricePalette);
    for (i = 0; i < screen->offerCount; i++) {
        CellActor_Delete(screen->actors[MOVE_MAESTRO_ACTOR_CARD_TYPE + i]);
        CellActor_Delete(screen->actors[MOVE_MAESTRO_ACTOR_CARD_CATEGORY + i]);
        CellActorSystem_FreeChars(screen->typeChars[i]);
    }
    for (i = 0; i < MOVE_MAESTRO_CATEGORY_COUNT; i++) {
        CellActorSystem_FreeChars(screen->categoryChars[i]);
    }
    CellActorSystem_FreeCellAnims(screen->iconCellAnims);
    CellActorSystem_FreePltt(screen->iconPalette);
    CellActorUnit_Delete(screen->actorUnit);
    GFL_BGSystemSetBGEnabledB(GX_PLANEMASK_OBJ, FALSE);
}

// The cursor

// Highlights a card or a row: it takes the cursor, and a move's type becomes the background, or in step two the panel
// shows the Move variant against its Base move, over the background its move left
static void GauntletMoveMaestroScreen_HighlightRow(GauntletMoveMaestroScreen *screen, u32 row) {
    if (screen->step == MOVE_MAESTRO_STEP_VARIANTS) {
        screen->variantCursor = row;
    } else {
        screen->moveCursor = row;
    }
    GauntletMoveMaestroScreen_DrawRows(screen);
    if (screen->step == MOVE_MAESTRO_STEP_MOVES) {
        GauntletMoveMaestroScreen_ShowBackground(
            screen, PML_MoveGetParam(GauntletMoveMaestro_GetOfferedMove(row), MOVE_PARAM_TYPE));
    } else {
        GauntletMoveMaestroScreen_DrawPanel(screen);
    }
}

static void GauntletMoveMaestroScreen_OnCursorIdle(void *work, int pos, int previousPosition) {
}

static void GauntletMoveMaestroScreen_OnCursorMove(void *work, int pos, int previousPosition) {
    GFL_SoundSEPlay(SEQ_SE_SELECT1);
    GauntletMoveMaestroScreen_HighlightRow(work, pos);
}

// A touched row is highlighted as if the cursor had moved to it, and then chosen as with A; the Back button, the
// position after the rows, highlights nothing and does what B does
static void GauntletMoveMaestroScreen_OnCursorTouch(void *work, int pos, int previousPosition) {
    GauntletMoveMaestroScreen *screen = work;

    if (pos < screen->rowCount) {
        GauntletMoveMaestroScreen_HighlightRow(screen, pos);
    }
}

static const CursorMoveCallbacks sCursorCallbacks = {
    GauntletMoveMaestroScreen_OnCursorIdle,
    GauntletMoveMaestroScreen_OnCursorIdle,
    GauntletMoveMaestroScreen_OnCursorMove,
    GauntletMoveMaestroScreen_OnCursorTouch,
};

// Makes a position of the cursor over width by height tiles at tile (x, y), touched on them
static void GauntletMoveMaestroScreen_SetPosition(CursorMoveData *position, u8 x, u8 y, u8 width, u8 height) {
    position->x = x;
    position->y = y;
    position->width = width;
    position->height = height;
    position->up = CURSOR_MOVE_NO_LINK;
    position->down = CURSOR_MOVE_NO_LINK;
    position->left = CURSOR_MOVE_NO_LINK;
    position->right = CURSOR_MOVE_NO_LINK;
    position->rect.top = y * 8;
    position->rect.bottom = (y + height) * 8 - 1;
    position->rect.left = x * 8;
    position->rect.right = (x + width) * 8 - 1;
}

// Makes the cursor's positions the step's cards, linked across their rows and up and down their columns, or the rows
// of its list, linked up and down, each touched on its tiles and stopping at the ends; and after them the Back button,
// touched on its plate and linked to nothing, so that the D-pad never reaches it
static void GauntletMoveMaestroScreen_CreateCursor(GauntletMoveMaestroScreen *screen) {
    CursorMoveData *back;
    u32 i;

    for (i = 0; i < screen->rowCount; i++) {
        CursorMoveData *position = &screen->positions[i];

        if (screen->step == MOVE_MAESTRO_STEP_MOVES) {
            u32 column = i % MOVE_MAESTRO_CARD_COLUMNS;

            GauntletMoveMaestroScreen_SetPosition(position, GauntletMoveMaestroScreen_GetCardX(i),
                                                  GauntletMoveMaestroScreen_GetCardY(i), MOVE_MAESTRO_CARD_WIDTH,
                                                  MOVE_MAESTRO_CARD_HEIGHT);
            if (i >= MOVE_MAESTRO_CARD_COLUMNS) {
                position->up = i - MOVE_MAESTRO_CARD_COLUMNS;
            }
            if (i + MOVE_MAESTRO_CARD_COLUMNS < screen->rowCount) {
                position->down = i + MOVE_MAESTRO_CARD_COLUMNS;
            }
            if (column != 0) {
                position->left = i - 1;
            }
            if (column != MOVE_MAESTRO_CARD_COLUMNS - 1 && i + 1 < screen->rowCount) {
                position->right = i + 1;
            }
        } else {
            GauntletMoveMaestroScreen_SetPosition(position, MOVE_MAESTRO_LIST_X, GauntletMoveMaestroScreen_GetRowY(i),
                                                  MOVE_MAESTRO_LIST_WIDTH, MOVE_MAESTRO_ROW_HEIGHT);
            if (i != 0) {
                position->up = i - 1;
            }
            if (i != screen->rowCount - 1) {
                position->down = i + 1;
            }
        }
    }
    back = &screen->positions[screen->rowCount];
    GauntletMoveMaestroScreen_SetPosition(back, MOVE_MAESTRO_BACK_X, MOVE_MAESTRO_BACK_Y, MOVE_MAESTRO_BACK_WIDTH,
                                          MOVE_MAESTRO_BACK_HEIGHT);
    back->rect.left = MOVE_MAESTRO_BACK_X * 8 + MOVE_MAESTRO_BACK_PLATE_X;
    back->rect.top = MOVE_MAESTRO_BACK_Y * 8 + MOVE_MAESTRO_BACK_PLATE_Y;
    back->rect.right = back->rect.left + MOVE_MAESTRO_BACK_PLATE_WIDTH - 1;
    back->rect.bottom = back->rect.top + MOVE_MAESTRO_BACK_PLATE_HEIGHT - 1;
    screen->positions[screen->rowCount + 1].rect.top = TOUCH_RECT_END;
    screen->cursor = CursorMove_Create(screen->positions, &sCursorCallbacks, screen, TRUE,
                                       GauntletMoveMaestroScreen_GetCursorRow(screen), screen->heapId);
}

// Shows a step: the cards with the cursor on the move highlighted, which it keeps from the other step, or the list of
// Move variants with the cursor on the first and the panel; its windows, its text, and the icons the step has
static void GauntletMoveMaestroScreen_ShowStep(GauntletMoveMaestroScreen *screen, u32 step) {
    BOOL moves = step == MOVE_MAESTRO_STEP_MOVES;
    u32 i;

    screen->step = step;
    if (moves) {
        screen->rowCount = screen->offerCount;
    } else {
        screen->rowCount = GauntletMoveMaestro_GetVariantCount(screen->moveCursor);
        screen->variantCursor = 0;
        if (screen->rowCount > MOVE_MAESTRO_MAX_ROWS) {
            screen->rowCount = MOVE_MAESTRO_MAX_ROWS;
        }
    }
    for (i = 0; i < screen->offerCount; i++) {
        CellActor_SetVisible(screen->actors[MOVE_MAESTRO_ACTOR_CARD_TYPE + i], moves);
        CellActor_SetVisible(screen->actors[MOVE_MAESTRO_ACTOR_CARD_CATEGORY + i], moves);
    }
    CellActor_SetVisible(screen->actors[MOVE_MAESTRO_ACTOR_TYPE], !moves);
    CellActor_SetVisible(screen->actors[MOVE_MAESTRO_ACTOR_CATEGORY], !moves);
    CellActor_SetVisible(screen->actors[MOVE_MAESTRO_ACTOR_PRICE], !moves);
    GauntletMoveMaestroScreen_DrawStepPanels(screen);
    GauntletMoveMaestroScreen_CreateWindows(screen);
    if (moves) {
        GauntletMoveMaestroScreen_PrintCards(screen);
    } else {
        GauntletMoveMaestroScreen_PrintList(screen);
        GauntletMoveMaestroScreen_DrawPanel(screen);
    }
    if (screen->cursor != NULL) {
        CursorMove_Delete(screen->cursor);
    }
    GauntletMoveMaestroScreen_CreateCursor(screen);
}

GauntletMoveMaestroScreen *GauntletMoveMaestroScreen_Create(HeapID heapId) {
    GauntletMoveMaestroScreen *screen =
        GFL_HeapAllocate(heapId, sizeof(GauntletMoveMaestroScreen), TRUE, "gauntlet_move_maestro_screen.c", __LINE__);
    u32 i;
    ArcTool *arc;

    screen->heapId = heapId;
    screen->open = TRUE;
    screen->offerCount = GauntletMoveMaestro_GetOfferCount();
    if (screen->offerCount > MOVE_MAESTRO_MAX_CARDS) {
        screen->offerCount = MOVE_MAESTRO_MAX_CARDS;
    }
    G2S_BlendNone();
    GauntletMoveMaestroScreen_CreateLayers(heapId);
    arc = GFL_ArcSystemCreateFileHandle(ARCID_FIELD_MENU, heapId);
    GFL_G2DIOLoadArcNCLRDefault(arc, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_SCREEN_NCLR, PALTYPE_SUB_BG,
                                MOVE_MAESTRO_SCREEN_PALETTE * MOVE_MAESTRO_PALETTE_SIZE, MOVE_MAESTRO_PALETTE_SIZE,
                                heapId);
    // Each card's colors are in its move's type's palette, after its background's
    for (i = 0; i < screen->offerCount; i++) {
        const MoveMaestroBackground *background = GauntletMoveMaestroScreen_GetBackground(
            PML_MoveGetParam(GauntletMoveMaestro_GetOfferedMove(i), MOVE_PARAM_TYPE));

        GFL_G2DIOLoadArcNCLRDefault(arc, background->palette, PALTYPE_SUB_BG,
                                    (MOVE_MAESTRO_CARD_PALETTE + i) * MOVE_MAESTRO_PALETTE_SIZE,
                                    MOVE_MAESTRO_PALETTE_SIZE, heapId);
    }
    GFL_BGSystemLoadArcNCGRStatic(arc, NARC_FIELD_MENU_GAUNTLET_MOVE_MAESTRO_PANELS_NCGR, MOVE_MAESTRO_BG_PANELS,
                                  MOVE_MAESTRO_PANEL_TILES, 0, FALSE, heapId);
    GFL_ArcToolFree(arc);
    GauntletMoveMaestroScreen_DrawBackButton();
    GauntletMoveMaestroScreen_CreateText(screen);
    GauntletMoveMaestroScreen_CreateIcons(screen);
    GauntletMoveMaestroScreen_ShowStep(screen, MOVE_MAESTRO_STEP_MOVES);
    GauntletMoveMaestroScreen_ShowBackground(
        screen, PML_MoveGetParam(GauntletMoveMaestro_GetOfferedMove(screen->moveCursor), MOVE_PARAM_TYPE));
    for (i = 0; i < NELEMS(sLayers); i++) {
        GFL_BGSystemLoadScript(sLayers[i].bg);
    }
    GFL_BGSystemSetBGEnabled(MOVE_MAESTRO_BG_TEXT, TRUE);
    GFL_BGSystemSetBGEnabled(MOVE_MAESTRO_BG_PANELS, TRUE);
    GFL_BGSystemSetBGEnabled(MOVE_MAESTRO_BG_BACKGROUND, TRUE);
    GFL_NetSetIconScreen(FALSE, heapId);
    return screen;
}

void GauntletMoveMaestroScreen_Free(GauntletMoveMaestroScreen *screen) {
    CursorMove_Delete(screen->cursor);
    GauntletMoveMaestroScreen_FreeIcons(screen);
    GauntletMoveMaestroScreen_FreeText(screen);
    G2S_BlendNone();
    GauntletMoveMaestroScreen_ReleaseLayers();
    GFL_HeapFree(screen);
}

void GauntletMoveMaestroScreen_Update(GauntletMoveMaestroScreen *screen, BOOL acceptsInput) {
    int result;

    GauntletMoveMaestroScreen_UpdateBackgrounds(screen);
    if (!screen->open || !acceptsInput) {
        return;
    }
    // A, or a touch of a row, chooses it: a move opens its Move variants, and a Move variant is acknowledged and
    // nothing more, since nothing is taught. B, or a touch of the Back button, goes back to the moves from the Move
    // variants, and closes the screen from the moves
    result = CursorMove_Update(screen->cursor);
    if (result == screen->rowCount || result == CURSOR_MOVE_CANCEL) {
        GFL_SoundSEPlay(SEQ_SE_CANCEL1);
        if (screen->step == MOVE_MAESTRO_STEP_VARIANTS) {
            GauntletMoveMaestroScreen_ShowStep(screen, MOVE_MAESTRO_STEP_MOVES);
        } else {
            screen->open = FALSE;
        }
    } else if (result >= 0) {
        if (screen->step == MOVE_MAESTRO_STEP_VARIANTS) {
            GFL_SoundSEPlay(SEQ_SE_DECIDE1);
        } else if (GauntletMoveMaestro_GetVariantCount(screen->moveCursor) != 0) {
            // What a move with no Move variants shows is not decided; no move on offer has none
            GFL_SoundSEPlay(SEQ_SE_DECIDE1);
            GauntletMoveMaestroScreen_ShowStep(screen, MOVE_MAESTRO_STEP_VARIANTS);
        }
    }
}

BOOL GauntletMoveMaestroScreen_IsOpen(GauntletMoveMaestroScreen *screen) {
    return screen->open;
}
