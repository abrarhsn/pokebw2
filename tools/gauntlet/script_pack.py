#!/usr/bin/env python3
"""Pack the field scripts' archive, a/0/5/6, from the files the build assembled, after checking their entry tables.

    script_pack.py --sources res/field/scripts OUTPUT MEMBER.bin...

A script file starts with its entry table: the offset of each script, 32 bits, then the 16-bit end mark 0xFD13
(ScriptEntry and ScriptEntriesEnd in include/asm/field_script.inc). The engine's check for a script that a file doesn't
have (src/gauntlet/gauntlet_script.c) walks the table to the mark, which it reads as the low 16 bits of an entry, so an
entry whose offset has 0xFD13 as its low 16 bits would end the table early and its script and the ones after it would
never run. The packer stops on such an entry, with its file and label, and writes nothing. It finds each member's
entries in its source, SOURCES/<member>.s, since the binary alone can't tell such an entry from the mark. The map
script files, init_*.s, have no entry table. The archive is written as tools/data/narc.py packs one, members in order.
"""
import argparse
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.data.narc import write_narc  # noqa: E402

ENTRY = re.compile(r"^\s+ScriptEntry (\w+)", re.M)
ENTRIES_END = 0xFD13
ENTRY_SIZE = 4


def mark_entries(source: Path, data: bytes) -> list[str]:
    """The problems of a script file's entries that read as the end mark, one line each."""
    if source.stem.startswith("init_"):
        return []
    problems = []
    for i, label in enumerate(ENTRY.findall(source.read_text())):
        if len(data) < (i + 1) * ENTRY_SIZE:
            break
        offset, = struct.unpack_from("<I", data, i * ENTRY_SIZE)
        if offset & 0xFFFF == ENTRIES_END:
            problems.append(f"{source}: entry {i}, {label}, is at offset {offset:#x}, whose low 16 bits read as the "
                            f"end of the entry table ({ENTRIES_END:#x}); move the script by a few bytes, such as by "
                            f"putting another script or movement before it")
    return problems


def main(argv: list[str] | None = None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--sources", type=Path, required=True, help="the directory of the members' sources")
    parser.add_argument("output", type=Path)
    parser.add_argument("members", type=Path, nargs="*")
    args = parser.parse_args(argv)
    members = [member.read_bytes() for member in args.members]
    problems = [problem for member, data in zip(args.members, members)
                for problem in mark_entries(args.sources / f"{member.stem}.s", data)]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(1)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(write_narc(members))


if __name__ == "__main__":
    main()
