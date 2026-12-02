"""The build option that removes Debug mode's question, for a build for players (`configure.py --no-debug-mode`): the
intro's scripts (src/demo/intro/intro_script.c), compiled for this computer with clang with and without the option's
define, and walked from the new game's opening along every jump and every answer. With the option the opening fades
in straight to the gender selector and nothing reaches Debug mode; without it, the opening asks the question. The part
that reads how the built ROM's intro was compiled needs a configured build and skips without one.

    .venv/bin/python -m unittest tools.gauntlet.test_no_debug_mode

The island's zone and files stay in the ROM either way, and its tests (test_debug_mode, test_sparring_pokemon) pass on
both builds. That the opening then plays the story is what test_new_game_start, test_recruitment_scene and
test_briefing_scene check, on a build of either kind.
"""
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INTRO_C = ROOT / "src/demo/intro/intro_script.c"
GENERATED = ROOT / "build/include/generated"
NINJA = ROOT / "build.ninja"
# The configure step's flag, and the define it compiles the intro with
OPTION = "--no-debug-mode"
DEFINE = "GAUNTLET_NO_DEBUG_MODE"
INTRO_OBJECT = "build/b2_us/src/demo/intro/intro_script.o"

# `driver` prints the constants the walk needs, then every command of every script, one script a line: its number,
# then each command as cmd:arg0,arg1,arg2,arg3
DRIVER = r"""
#include <stdio.h>
#include "types.h"
#include "demo/intro/intro.h"
#include "demo/intro/intro_script.h"
#include "text/system/game_start.h"

int main(void) {
    u32 script;
    const IntroCommandEntry *entry;

    printf("IF %d\n", INTRO_COMMAND_IF);
    printf("GOTO %d\nYES_NUMBER %d\nMESSAGE %d\nSET_RESULT %d\nEND %d\nGOTO_MODE_SCRIPT %d\n", INTRO_COMMAND_GOTO,
           INTRO_COMMAND_YES_NUMBER, INTRO_COMMAND_MESSAGE, INTRO_COMMAND_SET_RESULT, INTRO_COMMAND_END,
           INTRO_COMMAND_GOTO_MODE_SCRIPT);
    printf("SCRIPT_START %d\nSCRIPT_GENDER %d\nSCRIPT_DEBUG_MODE %d\nSCRIPT_COUNT %d\n", INTRO_SCRIPT_START,
           INTRO_SCRIPT_GENDER, INTRO_SCRIPT_DEBUG_MODE, INTRO_SCRIPT_COUNT);
    printf("RESULT_DEBUG_MODE %d\nTEXT_ENTER_DEBUG_MODE %d\n", INTRO_RESULT_DEBUG_MODE, GameStart_Text_EnterDebugMode);
    for (script = 0; script < INTRO_SCRIPT_COUNT; script++) {
        printf("script %u", (unsigned)script);
        for (entry = IntroScript_Get(script); entry != NULL; entry++) {
            printf(" %u:%d,%d,%d,%d", (unsigned)entry->cmd, (int)entry->args[0], (int)entry->args[1],
                   (int)entry->args[2], (int)entry->args[3]);
            // A script ends at its last command: an end or a jump that doesn't return
            if (entry->cmd == INTRO_COMMAND_END || entry->cmd == INTRO_COMMAND_GOTO_MODE_SCRIPT) {
                break;
            }
            // A jump that is an answer, after a question or a condition, returns
            if (entry->cmd == INTRO_COMMAND_GOTO && (entry == IntroScript_Get(script) ||
                                                     (entry[-1].cmd != INTRO_COMMAND_YES_NUMBER &&
                                                      entry[-1].cmd != INTRO_COMMAND_IF))) {
                break;
            }
        }
        printf("\n");
    }
    return 0;
}
"""


class Intro:
    """The intro's scripts as compiled with the given defines: the constants, and each script's commands as (cmd,
    args)"""

    def __init__(self, defines: list[str]):
        with tempfile.TemporaryDirectory() as directory:
            build = Path(directory)
            (build / "driver.c").write_text(DRIVER)
            program = build / "driver"
            includes = [arg for d in ("include", "lib/nitro/include", "lib/nnsys/include", "lib/twl/include", GENERATED)
                        for arg in ("-iquote", ROOT / d)]
            result = subprocess.run(["clang", "-std=c99", "-Wno-macro-redefined", "-D__thumb", "-DBLACK2",
                                     *(f"-D{define}" for define in defines), *includes, "-o", program,
                                     build / "driver.c", INTRO_C], capture_output=True, text=True)
            if result.returncode != 0:
                raise RuntimeError(f"compiling the intro's scripts failed:\n{result.stderr}")
            lines = subprocess.run([str(program)], capture_output=True, text=True, check=True).stdout.splitlines()
        self.constants, self.scripts = {}, {}
        for line in lines:
            words = line.split()
            if words[0] == "script":
                self.scripts[int(words[1])] = [(int(cmd), [int(a) for a in args.split(",")])
                                               for cmd, args in (word.split(":") for word in words[2:])]
            else:
                self.constants[words[0]] = int(words[1])

    def walk(self, script: int) -> list[list[tuple[int, list[int]]]]:
        """Every way through from a script, following each jump and both answers of each question, as the commands
        run in order, each way ending at an end, at a jump to the mode's script or at a script it has already run"""
        goto = self.constants["GOTO"]
        branches = {self.constants["YES_NUMBER"], self.constants["IF"]}
        ways = []

        def run(script: int, start: int, done: list, seen: frozenset):
            if start == 0 and script in seen:
                ways.append(done)
                return
            seen = seen | {script}
            commands = self.scripts[script]
            for i in range(start, len(commands)):
                cmd, args = commands[i]
                if cmd in branches:
                    # The next command runs for Yes, or when the condition holds, and the rest from the one after
                    # it for No, or when it doesn't
                    done = done + [commands[i]]
                    yes_cmd, yes_args = commands[i + 1]
                    if yes_cmd == goto:
                        run(yes_args[0], 0, done, seen)
                    else:
                        run(script, i + 1, done, seen)
                    run(script, i + 2, done, seen)
                    return
                if cmd == goto:
                    run(args[0], 0, done, seen)
                    return
                done = done + [commands[i]]
            ways.append(done)

        run(script, 0, [], frozenset())
        return ways

    def scripts_reached(self, script: int) -> set[int]:
        """The scripts that a jump from this one reaches, directly or through others"""
        goto, reached, todo = self.constants["GOTO"], set(), [script]
        while todo:
            for cmd, args in self.scripts[todo.pop()]:
                if cmd == goto and args[0] not in reached:
                    reached.add(args[0])
                    todo.append(args[0])
        return reached


def built_without_debug_mode(ninja: Path = NINJA) -> bool:
    """Whether the build was configured with the option, as build.ninja's rule that configures it again keeps every
    flag the configure step was given"""
    if not ninja.exists():
        return False
    command = re.search(r"^rule configure\n  command = (.*)$", ninja.read_text(), re.MULTILINE)
    return command is not None and OPTION in command.group(1).split()


def built_intro_defines(ninja: Path = NINJA) -> list[str] | None:
    """The defines the built ROM's intro is compiled with, or None without a configured build"""
    if not ninja.exists():
        return None
    match = re.search(rf"^build {re.escape(INTRO_OBJECT)}: .*\n  defines = (.*)$", ninja.read_text(), re.MULTILINE)
    if match is None:
        return None
    return match.group(1).split()[1::2]


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "text/system/game_start.h").exists(), "needs the generated headers of a build")
class TheOption(unittest.TestCase):
    """With the option, the opening fades in straight to the gender selector and no script leads to Debug mode"""

    @classmethod
    def setUpClass(cls):
        cls.asking = Intro([])
        cls.release = Intro([DEFINE])

    def messages(self, intro: Intro, way: list) -> list[int]:
        return [args[0] for cmd, args in way if cmd == intro.constants["MESSAGE"]]

    def test_the_opening_asks_the_question_without_the_option(self):
        ways = self.asking.walk(self.asking.constants["SCRIPT_START"])
        self.assertEqual(len(ways), 2)
        for way in ways:
            self.assertIn(self.asking.constants["TEXT_ENTER_DEBUG_MODE"], self.messages(self.asking, way))
        # Yes ends the intro in Debug mode, No goes on to the gender selector
        results = [[args[0] for cmd, args in way if cmd == self.asking.constants["SET_RESULT"]] for way in ways]
        self.assertEqual(results[0], [self.asking.constants["RESULT_DEBUG_MODE"]])
        self.assertNotIn(self.asking.constants["RESULT_DEBUG_MODE"], results[1])
        self.assertIn(self.asking.constants["SCRIPT_GENDER"],
                      self.asking.scripts_reached(self.asking.constants["SCRIPT_START"]))

    def test_with_the_option_the_opening_has_one_way_through_with_no_question_and_no_message(self):
        ways = self.release.walk(self.release.constants["SCRIPT_START"])
        self.assertEqual(len(ways), 1)
        start = self.release.scripts[self.release.constants["SCRIPT_START"]]
        commands = [cmd for cmd, _ in start]
        self.assertNotIn(self.release.constants["YES_NUMBER"], commands)
        self.assertNotIn(self.release.constants["MESSAGE"], commands)
        self.assertNotIn(self.release.constants["SET_RESULT"], commands)

    def test_with_the_option_the_opening_goes_from_the_fade_in_to_the_gender_selector(self):
        start = self.release.scripts[self.release.constants["SCRIPT_START"]]
        gender = self.release.constants["SCRIPT_GENDER"]
        self.assertEqual(start[-1], (self.release.constants["GOTO"], [gender, 0, 0, 0]))

    def test_with_the_option_nothing_leads_to_debug_mode(self):
        constants = self.release.constants
        debug_mode = constants["SCRIPT_DEBUG_MODE"]
        for script in range(constants["SCRIPT_COUNT"]):
            if script == debug_mode:
                continue
            self.assertNotIn(debug_mode, self.release.scripts_reached(script), f"script {script}")
            for way in self.release.walk(script):
                self.assertNotIn(constants["TEXT_ENTER_DEBUG_MODE"], self.messages(self.release, way))

    def test_the_option_changes_only_the_opening(self):
        start = self.asking.constants["SCRIPT_START"]
        for script, commands in self.asking.scripts.items():
            if script != start:
                self.assertEqual(self.release.scripts[script], commands, f"script {script}")


@unittest.skipUnless(shutil.which("clang"), "needs clang")
@unittest.skipUnless((GENERATED / "text/system/game_start.h").exists(), "needs the generated headers of a build")
@unittest.skipUnless(built_intro_defines() is not None, "needs a configured build (python3 configure.py)")
class TheBuild(unittest.TestCase):
    """The built ROM's intro asks the question unless the build was configured with the option"""

    def test_the_built_intro_asks_only_without_the_option(self):
        defines = built_intro_defines()
        self.assertEqual(DEFINE in defines, built_without_debug_mode())
        intro = Intro([define for define in defines if define != "BLACK2"])
        start = intro.scripts[intro.constants["SCRIPT_START"]]
        asks = intro.constants["YES_NUMBER"] in [cmd for cmd, _ in start]
        self.assertEqual(asks, not built_without_debug_mode())


if __name__ == "__main__":
    unittest.main()
