"""script_symbols.py on small made-up script files, assembled with clang as the build assembles them: a name that
nothing defines, which the assembler leaves for a linker and objcopy then writes as 0, stops it.

    .venv/bin/python -m unittest tools.gauntlet.test_script_symbols
"""
import contextlib
import io
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.gauntlet import script_symbols

# What a script file sees through its includes: SCRIPT_ID as the generated header defines it, a message's name as the
# text bank's header does, and a command's macro
PRELUDE = """#define SCRIPT_ID(label) SCRIPT_ID_##label
#define SCRIPT_ID_GauntletRoute1_Npc_Hiker 1
#define GauntletRoute1_Text_Hello 0
    .macro VMJump target
    .2byte 30
    .4byte \\target - . - 4
    .endm
    .macro ParentActorMessage file, message
    .2byte 61
    .2byte \\file
    .2byte \\message
    .endm
"""


@unittest.skipUnless(shutil.which("clang"), "needs clang")
class ScriptSymbolsTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)

    def tearDown(self):
        self.directory.cleanup()

    def assemble(self, body: str) -> tuple[Path, Path]:
        source = self.root / "gauntlet_route_1.s"
        source.write_text(PRELUDE + body)
        obj = self.root / "gauntlet_route_1.o"
        subprocess.run(["clang", "--target=armv5te-none-eabi", "-x", "assembler-with-cpp", "-c", "-o", obj, source],
                       check=True)
        return source, obj

    def check(self, source: Path, obj: Path) -> tuple[int, str]:
        errors = io.StringIO()
        with contextlib.redirect_stderr(errors):
            code = script_symbols.main([str(source), str(obj)])
        return code, errors.getvalue()

    def test_a_file_whose_names_all_resolve_passes(self):
        source, obj = self.assemble("GauntletRoute1_Npc_Hiker:\n"
                                    "    ParentActorMessage 3, GauntletRoute1_Text_Hello\n"
                                    "    .4byte SCRIPT_ID(GauntletRoute1_Npc_Hiker)\n"
                                    "    VMJump GauntletRoute1_Npc_Hiker\n")
        self.assertEqual(self.check(source, obj), (0, ""))

    def test_it_stops_on_each_name_nothing_defines(self):
        source, obj = self.assemble("GauntletRoute1_Npc_Hiker:\n"
                                    "    ParentActorMessage 3, GauntletRoute1_Text_Helo\n"
                                    "    .4byte SCRIPT_ID(GauntletRoute1_Npc_Hikr)\n"
                                    "    VMJump GauntletRoute1_Hiker_Stay\n"
                                    "    .2byte ZONE_ROUTE_I\n")
        code, errors = self.check(source, obj)
        self.assertEqual(code, 1)
        self.assertIn("gauntlet_route_1.s", errors)
        for name in ("GauntletRoute1_Text_Helo", "SCRIPT_ID(GauntletRoute1_Npc_Hikr)", "GauntletRoute1_Hiker_Stay",
                     "ZONE_ROUTE_I"):
            self.assertIn(name, errors)
        self.assertNotIn("GauntletRoute1_Text_Hello", errors)
        self.assertNotIn("SCRIPT_ID_", errors)


if __name__ == "__main__":
    unittest.main()
