# 01: A script the zone's file doesn't have runs nothing

**What to build:** Starting a zone's script by a number its script file does not have does nothing at all: no hang, no
corruption, and control returns to the player. Today nothing checks. The script system adds the number to the file's
start, reads an offset there and jumps to it, so on an empty Gauntlet script file it runs whatever bytes follow. Once
every zone has an empty script file, any engine code that starts a zone's script by number would do that.

The check is a small Gauntlet function in Gauntlet's own C file, called from the one place where the script system
finds a script's entry. It walks the file's entry table to its end mark, using the file's length, which the archive
reader already returns. So that the check can trust the mark, the script packer stops on an entry whose encoding
could be mistaken for it.

**Blocked by:** None (can start immediately).

**Status:** ready-for-human

- [ ] Starting entry N of a zone's script file that has fewer than N entries runs nothing, and the event that
      started it ends normally. An empty file, and a file one entry short, are both covered.
- [x] A script that exists runs as before: global scripts, and a zone's own entries.
- [x] The check is in a Gauntlet C file, and the game's script system gains one call to it.
- [x] The script packer stops, with the file and the entry, on an entry whose encoding could be read as the end
      mark, and a test covers it.
- [x] How the check was tried is written in this ticket's comments: which missing entry was started, how, and what
      happened before and after the check.
- [x] The style check and clang-format pass on the C files changed, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator:**

- [ ] The nurse in Aspertia's Pokémon Center still heals, and the PC still opens.

## Comments

**Built, 2026-11-30.**

- **The check:** `GauntletScript_HasEntry(fileId, scriptData, index)` in `src/gauntlet/gauntlet_script.c`, declared
  in `include/gauntlet/gauntlet_script.h`. It asks the archive for the file's length
  (`GFL_ArcSystemGetDataLength(ARCID_EVENT_SCRIPT, fileId)`) and walks the entry table. An entry is missing when the
  walk reaches the end mark (an entry whose low 16 bits are `0xFD13`), the end of the file, or the start of the first
  script, or when the entry's script would start past the end of the file. The first-script bound is there because
  `global_hidden_item.s` has no end mark: its table runs straight into its scripts.
- **The hook:** `FieldScript_CreateVM` (`src/field/script/script_system.c`) is the one place where a script's entry is
  read: every script VM, whether from an event, a reserved script, `FieldScript_Run` or a script command adding a
  VM, is created there. It now jumps to the entry only when `GauntletScript_HasEntry` says the file has it, and
  otherwise calls `VM_Halt`. A halted VM's first `VM_Run` returns FALSE, so `FieldScriptSupervisor_Update` frees it,
  `EventScriptCall_Callback` finds no VM left and ends the event, and `FieldScript_Run`'s loop exits at once.
- **Linking:** the new file is listed in overlay 12's `delinks.txt` (Black 2 only) right after `script_system.c`, with
  an empty original `.text` range (`0x02153da4-0x02153da4`). The linker puts its 0x70 bytes of Thumb code in overlay 12,
  and the linker script's `AFTER(OV012)` chain moves the overlays after it.
- **The packer:** `tools/gauntlet/script_pack.py` packs `a/0/5/6` in place of `narc.py` (`SCRIPT_PACKS` in
  `configure.py`). It reads each member's entry labels from its `.s`, since the binary alone can't tell such an entry
  from the mark. It stops, writing nothing, at an entry whose offset has `0xFD13` as its low 16 bits, printing the
  `.s`, the entry's index and its label. It skips the map script files, `init_*.s`. Its archive is byte for byte the
  one `narc.py` made. No vanilla or Gauntlet entry has such an offset today. To try it in the real build, I gave
  `gauntlet_aspertia_city_2.s` one entry 0xFD13 bytes away (then reverted it), and `ninja` stopped with
  `res/field/scripts/gauntlet_aspertia_city_2.s: entry 0, GauntletTrial_Event_Far, is at offset 0xfd13, ...`.
- **Docs:** `docs/scripts.md`, after the paragraph on empty Gauntlet files.

**How the check was tried.** It was tried on this computer, not in the emulator. `tools/gauntlet/test_script_entry.py`
compiles `gauntlet_script.c` with clang and AddressSanitizer, with a stub archive reader that returns the length of
the file under test, and asks the check for entries 0, 1, 2 and so on until it says no.

- *Made-up files:* an empty file has no entry 0; a file with two entries has entries 0 and 1 and no entry 2 (one entry
  short); a file with no end mark ends where its first script starts; a file cut short (0 to 3 bytes) has no entry;
  an entry pointing past the end of the file is none. None of these reads past the end of the file (AddressSanitizer
  would stop on that).
- *Every assembled script file:* for all 686 script files the build assembles (zones', globals' and Gauntlet's, but
  not `init_*`), the check finds exactly as many entries as the source has `ScriptEntry` lines. So every script that
  exists, global or a zone's own, still passes the check, and the jump after it is unchanged. That includes the
  trainers' 2000-entry table and `global_hidden_item.s`.
- *Before and after, on the built files:*
  - Script 1 of Aspertia City 2 (`gauntlet_aspertia_city_2.bin`, empty, 4 bytes: `13 fd 00 00`). Without the check,
    the script system reads `0x0000fd13` as entry 0's offset and jumps 0xfd17 bytes past the start of a 4-byte file,
    into whatever lies on the heap there. With the check, entry 0 is missing and the VM stops.
  - Script 2 of Aspertia's gate (`gauntlet_aspertia_gate.bin`, one entry, so one short). Without the check, the script
    system reads the mark and the first two bytes of the first script, `13 fd 2e 00`, and jumps 0x2efd1b bytes, about
    3 MB, past the start of a 36-byte file. With the check, entry 1 is missing and the VM stops.

**Not yet seen in the emulator.** The first box, that the event ends and control returns to the player, is verified
only by the host test and by reading the code above. No zone starts a missing script today: the stage check forbids
an event that runs one. So seeing it in-game needs a temporary edit, such as an NPC in one Aspertia zone given the
number of an entry that the zone's Gauntlet file lacks. The box is left for that. The nurse and PC check below is
the user's.

**For later tickets.** A trip's arrival is a reserved script, and the departure has already faded the screen out. If
the arrival zone's Gauntlet file lacks that entry, the check now runs nothing, so nothing fades the screen back in,
and the player is likely left on a black screen rather than a crash. The travel tickets should give every reserved
number its script.
