# 05: One command disconnects a zone

**What to build:** A command that makes one zone a blank canvas the way ticket 03 did the gate by hand. Given a zone,
it creates the zone's Gauntlet script file, map script file and text bank where they are missing and lists them where
the packers need them, points the zone's header at them, and rewrites the zone's events to keep only its warps. It
never edits the vanilla script file or text bank. The eleven remaining zones of Stage 1 use it in tickets 06 to 08,
and every later stage will.

This ticket was added to the spec's work when the tickets were agreed: it is the "make the change easy" step before
the eleven zones.

**Blocked by:** 03 (the command automates the pattern that ticket proves).

**Status:** resolved

- [x] Given a zone, the command creates its Gauntlet script file, map script file and text bank where they are missing,
      and lists them, keeping a zone's map script file right after its script file.
- [x] It uses files that already exist and are listed, such as the ones ticket 03 reserved, without adding them twice.
- [x] It points the zone's header at the Gauntlet script file and text bank.
- [x] It rewrites the zone's events to hold only the zone's warps.
- [x] It leaves the vanilla script file and text bank unchanged.
- [x] It leaves a zone that is already disconnected alone, so that running it on the gate keeps the gate's NPC.
- [x] It stops with a clear message for a zone that does not exist.
- [x] It follows the naming chosen in ticket 03.
- [x] It has tests on a small made-up tree, beside the tool, as the repository's other tool tests are.
- [x] The data documentation says what the command does and when to use it.

## Comments

**2026-11-30, agent.** Built on `gauntlet`: `tools/gauntlet/disconnect_zone.py ZONE [ZONE...]`, a zone by its constant
(`ZONE_ASPERTIA_CITY_2`) or the name of its files (`aspertia_city_2`). Its tests are
`.venv/bin/python -m unittest tools.gauntlet.test_disconnect_zone`, on a made-up town, house and gate, and the
documentation is in `docs/scripts.md`, beside the Gauntlet files' naming, with a pointer from `docs/data.md`'s zone
events.

What it does for a zone, in order: creates `gauntlet_<zone>.s`, `init_gauntlet_<zone>.s` and `gauntlet_<zone>.txt` where
they are missing, with the same contents as ticket 03's empty ones; lists their constants where they are not listed, at
the end of `generated/field_scripts.txt` and `generated/script_text_banks.txt`, or the map script file right after a
listed script file; sets the header's `scripts` and `text`; and empties the events' `bg_events`, `npcs`, `triggers` and
`init_scripts`, keeping `warps`, and drops the `extra_padding` that Aspertia City 2's file has after its map scripts.
Both JSON files are written with `datajson.write`, which gives every zone header and events file back byte for byte, so
the diffs are only what changed. It prints each step per zone.

Three things it does that the ticket did not list:

- **It checks every zone before changing anything.** A zone that does not exist, a header naming one of its two
  Gauntlet files but not the other, or `SCRIPTS_INIT_GAUNTLET_<ZONE>` listed anywhere but right after
  `SCRIPTS_GAUNTLET_<ZONE>` stops it with a message, and nothing in the tree is changed, even for the other zones
  given. Already disconnected means the header names both Gauntlet files.
- **It says when the zone has a gimmick.** A gimmick is not an event, so the command leaves it, as the spec has each
  zone's decided in its own ticket; it prints a line so the ticket sees it. Aspertia City's (53) is one.
- **It can take several zones at once**, for ticket 08's nine.

Checked on the real data, in a copy of the tree: the gate is left alone; Aspertia City uses its reserved files, and
loses 21 background events, 14 NPCs, 9 triggers and 3 map scripts, keeping its 7 warps; Route 19, with nothing
reserved, gets its three files created and listed. In the worktree, Route 19 disconnected built: its packed header
names script file 1313, map script file 1314 and text bank 688, the new ones, and the script archive holds 1,315
files. That trial was reverted; no zone is disconnected by this ticket.

No zone header names its map script file explicitly (`init_scripts`, which the schema allows), so the command does
not handle one.

Reviewed on both axes before the commit. A new script file or text bank needs no `configure.py` by hand: both folders
are inputs of `build.ninja`, so the next `ninja` reconfigures by itself (checked with `ninja -n -d explain`).
