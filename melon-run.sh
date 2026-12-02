#!/bin/zsh
# Builds the Gauntlet ROM and opens it in melonDS at a new game.
#
#   ./melon-run.sh [FLAG...] [--keep-save | --save SAVE.sav]
#   ./melon-run.sh ROM.nds [SAVE.sav | -]
#
# The first form runs `configure.py FLAG...`, builds the Black 2 ROM with ninja and opens it. FLAGs are whatever
# configure.py takes (--bugfix, --shift 0x100...); it rejects any it doesn't know. The second form opens a ROM that is
# already built.
#
# --skip-recruitment-scene, the designer's switch, builds a ROM whose new game starts past the Recruitment scene, in
# the bedroom with control and in the state the scene leaves, to try a change without sitting through the scene.
# Without it, a new game plays the scene: each run configures again with the flags it is given and no others.
# --no-debug-mode builds a ROM for players, whose intro asks no "Enter debug mode?"; the two are independent.
#
# melonDS loads the .sav next to the ROM with the same base name. By default the ROM's own .sav is moved aside, to a
# dated .sav.bak, and nothing takes its place, so the game opens at the title with New Game and no Continue.
# --keep-save (or "-") keeps the ROM's .sav, to continue a Gauntlet game, and --save (or a second argument) copies
# another one.
set -e
cd "${0:A:h}"

melon="$HOME/Downloads/melonDS.app/Contents/MacOS/melonDS"
save=""
rom=""
flags=()

if [[ "$1" == *.nds ]]; then
    rom="$1"
    [ $# -ge 2 ] && save="$2"
else
    while [ $# -gt 0 ]; do
        case "$1" in
            --keep-save) save="-" ;;
            --save) [ $# -ge 2 ] || { echo "--save needs a file" >&2; exit 1; }; save="$2"; shift ;;
            -h|--help) sed -n '2,19p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
            *) flags+=("$1") ;;
        esac
        shift
    done

    python3 configure.py "${flags[@]}"
    rom=$(grep -oE "^build build/pokeblack2_us[^/ :]*\.nds" build.ninja | head -1 | cut -d' ' -f2)
    [ -n "$rom" ] || { echo "no Black 2 ROM in build.ninja" >&2; exit 1; }
    ninja "$rom"
fi

[ -f "$rom" ] || { echo "no ROM: $rom" >&2; exit 1; }
[ -x "$melon" ] || { echo "melonDS not found at $melon" >&2; exit 1; }

# A running melonDS would write its own save over the ROM's when it closes, so it goes first
if pkill -x melonDS 2>/dev/null; then
    # melonDS may not quit on the polite signal: it is forced after 3 seconds
    for i in {1..15}; do pgrep -x melonDS >/dev/null || break; sleep 0.2; done
    pkill -9 -x melonDS 2>/dev/null || true
    while pgrep -x melonDS >/dev/null; do sleep 0.2; done
fi
target="${rom%.nds}.sav"
# Each run keeps the save it replaces under its own name, so that no earlier game is lost
backup="${target%.sav}-$(date +%Y%m%d-%H%M%S).sav.bak"
if [ -z "$save" ]; then
    # A new game: the ROM starts with no save beside it
    [ -f "$target" ] && mv "$target" "$backup" && echo "Kept the last save as $backup"
elif [ "$save" != "-" ]; then
    [ -f "$save" ] || { echo "no save: $save" >&2; exit 1; }
    [ -f "$target" ] && cp "$target" "$backup" && echo "Kept the last save as $backup"
    cp "$save" "$target"
fi
echo "Opening $rom"
exec "$melon" "$rom"
