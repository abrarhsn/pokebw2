// Gauntlet's checks on the field scripts. A script file starts with its entry table: the offset of each script, 32
// bits and relative to the end of the offset, then the 16-bit end mark (ScriptEntry and ScriptEntriesEnd in
// asm/field_script.inc). The script system finds a script by adding its index to the file's start and jumping by the
// offset it reads there, with no bounds check, so a script that the file doesn't have would run whatever bytes follow
// the table. Every disconnected zone's script file starts empty, so FieldScript_CreateVM asks this file first and runs
// nothing for a script the file doesn't have.

#include "types.h"
#include "constants/arc.h"
#include "gauntlet/gauntlet_script.h"
#include "gfl/archive/archive_arc_tool.h"

// The end of a script file's entry table, read as the low 16 bits of an entry. The script packer
// (tools/gauntlet/script_pack.py) stops on an entry whose low 16 bits are the mark, so the mark is never an entry
#define SCRIPT_ENTRIES_END 0xfd13
#define SCRIPT_ENTRY_SIZE 4

BOOL GauntletScript_HasEntry(u16 fileId, const void *scriptData, u32 index) {
    const u8 *data = scriptData;
    u32 size = GFL_ArcSystemGetDataLength(ARCID_EVENT_SCRIPT, fileId);
    // The table also ends where its first script starts, since a global file such as global_hidden_item.s has no end
    // mark
    u32 tableEnd = size;
    u32 position;
    u32 offset;

    for (position = 0; position < tableEnd && position + SCRIPT_ENTRY_SIZE <= size; position += SCRIPT_ENTRY_SIZE) {
        offset =
            data[position] + (data[position + 1] << 8) + (data[position + 2] << 16) + ((u32)data[position + 3] << 24);
        if ((offset & 0xffff) == SCRIPT_ENTRIES_END) {
            return FALSE;
        }
        // A script that would start past the end of the file isn't one
        if (offset >= size - (position + SCRIPT_ENTRY_SIZE)) {
            return FALSE;
        }
        if (position / SCRIPT_ENTRY_SIZE == index) {
            return TRUE;
        }
        if (position + SCRIPT_ENTRY_SIZE + offset < tableEnd) {
            tableEnd = position + SCRIPT_ENTRY_SIZE + offset;
        }
    }
    return FALSE;
}
