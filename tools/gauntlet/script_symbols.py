#!/usr/bin/env python3
"""Stops on a name that nothing defines in an assembled Gauntlet script file.

    script_symbols.py SOURCE OBJECT

The assembler takes a name it does not know, such as a misspelled message, label, zone or SCRIPT_ID(label), for a
symbol that a linker would resolve, and objcopy, which writes the script file's binary, writes 0 in its place. A script
would then show message 0, start script 0 or jump to the wrong place, with no warning. The build runs this check on
each Gauntlet script file's object before objcopy (configure.py), and it prints each undefined name, SCRIPT_ID(label)
as written, with the source's path, and exits with 1.
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.build.deadstrip import SHN_UNDEF, read_sections, read_symbols  # noqa: E402

# How the generated header spells SCRIPT_ID(label) (tools/script/script_ids.py)
SCRIPT_ID = "SCRIPT_ID_"


def undefined_names(data: bytes) -> list[str]:
    """The names an object uses and does not define, in the source's spelling"""
    _, sections, _ = read_sections(data)
    _, symbols = read_symbols(sections)
    return [f"SCRIPT_ID({symbol.name.removeprefix(SCRIPT_ID)})" if symbol.name.startswith(SCRIPT_ID) else symbol.name
            for symbol in symbols if symbol.shndx == SHN_UNDEF and symbol.name]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("source", type=Path, help="the script file, for the message")
    parser.add_argument("object", type=Path, help="the object the assembler made from it")
    arguments = parser.parse_args(argv)
    names = undefined_names(arguments.object.read_bytes())
    for name in names:
        print(f"{arguments.source}: {name} is not defined, so it would assemble to 0", file=sys.stderr)
    return 1 if names else 0


if __name__ == "__main__":
    sys.exit(main())
