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

**Status:** ready-for-agent

- [ ] Starting entry N of a zone's script file that has fewer than N entries runs nothing, and the event that
      started it ends normally. An empty file, and a file one entry short, are both covered.
- [ ] A script that exists runs as before: global scripts, and a zone's own entries.
- [ ] The check is in a Gauntlet C file, and the game's script system gains one call to it.
- [ ] The script packer stops, with the file and the entry, on an entry whose encoding could be read as the end
      mark, and a test covers it.
- [ ] How the check was tried is written in this ticket's comments: which missing entry was started, how, and what
      happened before and after the check.
- [ ] The style check and clang-format pass on the C files changed, and the branch builds with no compiler warnings.

**For the user to confirm in the emulator:**

- [ ] The nurse in Aspertia's Pokémon Center still heals, and the PC still opens.
