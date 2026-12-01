"""script_pack.py on small made-up script files: files it packs, and an entry whose encoding reads as the end mark.

    .venv/bin/python -m unittest tools.gauntlet.test_script_pack
"""
import contextlib
import io
import struct
import tempfile
import unittest
from pathlib import Path

from tools.data.narc import read_narc
from tools.gauntlet import script_pack

END = struct.pack("<H", script_pack.ENTRIES_END)


class ScriptPackTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)
        self.sources = self.root / "res/field/scripts"
        self.sources.mkdir(parents=True)
        self.built = self.root / "build/res/field/scripts"
        self.built.mkdir(parents=True)

    def tearDown(self):
        self.directory.cleanup()

    def member(self, name: str, entries: list[str], data: bytes) -> Path:
        """A script file's source, with its entries, and the binary the build assembled from it."""
        lines = ['#include "asm/field_script.inc"', ""] + [f"    ScriptEntry {label}" for label in entries]
        (self.sources / f"{name}.s").write_text("\n".join(lines) + "\n")
        binary = self.built / f"{name}.bin"
        binary.write_bytes(data)
        return binary

    def pack(self, members: list[Path]) -> tuple[int, str]:
        output = self.root / "archive"
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors):
            try:
                script_pack.main(["--sources", str(self.sources), str(output), *map(str, members)])
                code = 0
            except SystemExit as exit:
                code = exit.code if isinstance(exit.code, int) else 1
                errors.write(str(exit.code) if not isinstance(exit.code, int) else "")
        return code, errors.getvalue()

    def test_it_packs_script_files_map_script_files_and_empty_files_in_order(self):
        script = self.member("small_town", ["SmallTown_Npc_Mayor"], struct.pack("<I", 0) + END + b"\x02\x00")
        empty = self.member("gauntlet_small_town", [], END)
        # A map script file has no entry table
        init = self.member("init_gauntlet_small_town", [], b"\x00\x00")
        code, errors = self.pack([script, empty, init])
        self.assertEqual((code, errors), (0, ""))
        archive = read_narc((self.root / "archive").read_bytes())
        self.assertEqual(archive, [script.read_bytes(), END, b"\x00\x00"])

    def test_it_stops_on_an_entry_that_reads_as_the_end_mark(self):
        # The second entry's offset is 0x1FD13: its low 16 bits are the end mark
        data = struct.pack("<II", 4, 0x1FD13) + END + b"\x02\x00" * 2
        member = self.member("gauntlet_route_1", ["GauntletRoute1_Npc_Hiker", "GauntletRoute1_Sign_Route"], data)
        code, errors = self.pack([member])
        self.assertEqual(code, 1)
        self.assertIn("gauntlet_route_1.s", errors)
        self.assertIn("GauntletRoute1_Sign_Route", errors)
        self.assertNotIn("GauntletRoute1_Npc_Hiker", errors)
        self.assertFalse((self.root / "archive").exists())

    def test_it_stops_on_such_an_entry_in_a_file_without_the_end_mark(self):
        data = struct.pack("<I", 0xFD13) + b"\x02\x00"
        member = self.member("global_hidden_item", ["HiddenItem_Route1_Potion"], data)
        code, errors = self.pack([member])
        self.assertEqual(code, 1)
        self.assertIn("HiddenItem_Route1_Potion", errors)


if __name__ == "__main__":
    unittest.main()
