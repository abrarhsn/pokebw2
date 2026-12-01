"""The engine's check for a script that a script file doesn't have (src/gauntlet/gauntlet_script.c), compiled for this
computer with clang and run on script files: small made-up ones, and every script file that the build assembled.

    .venv/bin/python -m unittest tools.gauntlet.test_script_entry

The check is compiled with AddressSanitizer, so a read past the end of a file fails the test too. The archive reader
that tells the check a file's length is a stub that returns the length of the file the test gives.
"""
import shutil
import struct
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.gauntlet.script_pack import ENTRIES_END
from tools.script.script_ids import ENTRY

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "src/gauntlet/gauntlet_script.c"
SCRIPTS = ROOT / "res/field/scripts"
ASSEMBLED = ROOT / "build/b2_us/res/field/scripts"
ENTRIES_END_MARK = struct.pack("<H", ENTRIES_END)

# Reads each file it is given, and prints how many entries the check finds in it: the first entry it says the file
# doesn't have. The stub archive reader returns the length of the file whose number the check asks for
DRIVER = r"""
#include <stdio.h>
#include <stdlib.h>
#include "gauntlet/gauntlet_script.h"

static u32 sizes[4096];

u32 GFL_ArcSystemGetDataLength(u32 arcId, u32 fileId) {
    (void)arcId;
    return sizes[fileId];
}

int main(int argc, char **argv) {
    int i;

    for (i = 1; i < argc; i++) {
        FILE *file = fopen(argv[i], "rb");
        long size;
        unsigned char *data;
        u32 count = 0;

        fseek(file, 0, SEEK_END);
        size = ftell(file);
        fseek(file, 0, SEEK_SET);
        // Exactly the file's length, so that AddressSanitizer stops a read past its end
        data = malloc(size > 0 ? size : 1);
        fread(data, 1, size, file);
        fclose(file);
        sizes[i] = size;
        while (count < 4096 && GauntletScript_HasEntry(i, data, count)) {
            count++;
        }
        printf("%lu\n", (unsigned long)count);
        free(data);
    }
    return 0;
}
"""


def script_file(offsets: list[int], end_mark: bool = True, code: bytes = b"") -> bytes:
    """A script file whose entries are the given offsets, each relative to its own end, then the end mark, then code."""
    table = b"".join(struct.pack("<I", offset) for offset in offsets)
    return table + (ENTRIES_END_MARK if end_mark else b"") + code


@unittest.skipUnless(shutil.which("clang"), "needs clang")
class ScriptEntryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.directory = tempfile.TemporaryDirectory()
        build = Path(cls.directory.name)
        (build / "driver.c").write_text(DRIVER)
        cls.program = build / "driver"
        # Quoted includes only: the game has its own stdio.h, which the driver doesn't want
        includes = [arg for d in ("include", "lib/nitro/include", "lib/nnsys/include") for arg in ("-iquote", ROOT / d)]
        result = subprocess.run(["clang", "-std=c99", "-g", "-fsanitize=address", "-Wno-macro-redefined", *includes,
                                 "-o", cls.program, build / "driver.c", SOURCE], capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"compiling the check failed:\n{result.stderr}")

    @classmethod
    def tearDownClass(cls):
        cls.directory.cleanup()

    def counts(self, files: list[bytes]) -> list[int]:
        """How many entries the check finds in each file."""
        paths = []
        for i, data in enumerate(files):
            path = Path(self.directory.name) / f"file_{i}.bin"
            path.write_bytes(data)
            paths.append(str(path))
        return self.counts_of(paths)

    def counts_of(self, paths: list[str]) -> list[int]:
        result = subprocess.run([str(self.program), *paths], capture_output=True, text=True, check=True)
        return [int(line) for line in result.stdout.split()]

    def test_an_empty_script_file_has_no_entry(self):
        self.assertEqual(self.counts([script_file([])]), [0])

    def test_a_file_one_entry_short_lacks_the_next_entry(self):
        # Two scripts, each a VMEnd (2 bytes): the first entry's offset is from the end of the first offset
        code = b"\x02\x00" * 2
        data = script_file([6, 4], code=code)
        self.assertEqual(self.counts([data]), [2])

    def test_a_file_without_the_end_mark_ends_its_entries_where_the_first_script_starts(self):
        # As global_hidden_item.s: two entries, then the scripts at once
        data = script_file([4, 2], end_mark=False, code=b"\x02\x00" * 2)
        self.assertEqual(self.counts([data]), [2])

    def test_a_file_cut_short_has_no_entry_past_its_end(self):
        self.assertEqual(self.counts([b"", b"\x13", struct.pack("<I", 0)[:3]]), [0, 0, 0])

    def test_an_entry_that_points_past_the_file_is_not_an_entry(self):
        self.assertEqual(self.counts([script_file([0x100])]), [0])

    @unittest.skipUnless(ASSEMBLED.is_dir(), "needs a build of b2_us")
    def test_every_assembled_script_file_has_exactly_its_entries(self):
        sources = sorted(p for p in SCRIPTS.glob("*.s")
                         if not p.stem.startswith("init_") and (ASSEMBLED / f"{p.stem}.bin").exists())
        self.assertGreater(len(sources), 600)
        counts = self.counts_of([str(ASSEMBLED / f"{p.stem}.bin") for p in sources])
        for source, count in zip(sources, counts):
            with self.subTest(source.name):
                self.assertEqual(count, len(ENTRY.findall(source.read_text())))


if __name__ == "__main__":
    unittest.main()
