#!/bin/zsh
# Builds a ROM with configure.py's flags and opens it in melonDS.
#
#   ./melon-run.sh [FLAG...] [--black] [--save SAVE.sav | --keep-save]
#   ./melon-run.sh ROM.nds [SAVE.sav | -]
#
# The first form runs `configure.py w2_us FLAG...` (b2_us with --black), builds just that ROM with ninja and opens it,
# so `./melon-run.sh --hex` plays build/pokewhite2_us-hex.nds and `./melon-run.sh` the plain ROM. FLAGs are whatever the
# current branch's configure.py takes (--hex, --follow, --bugfix, --shift 0x100...); it rejects any it doesn't know.
# The build.ninja it leaves behind is for that ROM alone: run `python3 configure.py && ninja` to go back to checking
# both SHA1s. The second form opens a ROM that is already built.
#
# melonDS loads the .sav next to the ROM with the same base name. Unless told otherwise, the save in Downloads is
# copied there first, so each run starts from it; --keep-save (or "-") keeps the ROM's own .sav, and --save (or a
# second argument) copies another one. What was there is kept as .sav.bak.
set -e
cd "${0:A:h}"

melon="$HOME/Downloads/melonDS.app/Contents/MacOS/melonDS"
save="$HOME/Downloads/Pokemon Black 2 S&#9.sav"
version=w2_us
prefix=pokewhite2_us
rom=""
flags=()

if [[ "$1" == *.nds ]]; then
    rom="$1"
    [ $# -ge 2 ] && save="$2"
else
    while [ $# -gt 0 ]; do
        case "$1" in
            --black) version=b2_us; prefix=pokeblack2_us ;;
            --keep-save) save="-" ;;
            --save) [ $# -ge 2 ] || { echo "--save needs a file" >&2; exit 1; }; save="$2"; shift ;;
            -h|--help) sed -n '2,15p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
            *) flags+=("$1") ;;
        esac
        shift
    done

    python3 configure.py "$version" "${flags[@]}"
    # configure.py names the ROM after the flags it was given (pokewhite2_us-hex.nds...), and build.ninja has its rule
    rom=$(grep -oE "^build build/${prefix}[^/ :]*\.nds" build.ninja | head -1 | cut -d' ' -f2)
    [ -n "$rom" ] || { echo "no ROM for $version in build.ninja" >&2; exit 1; }
    ninja "$rom"
fi

[ -f "$rom" ] || { echo "no ROM: $rom" >&2; exit 1; }
[ -x "$melon" ] || { echo "melonDS not found at $melon" >&2; exit 1; }

# A running melonDS would write its own save over the copy below when it closes, so it goes first
if pkill -x melonDS 2>/dev/null; then
    # melonDS may not quit on the polite signal: it is forced after 3 seconds
    for i in {1..15}; do pgrep -x melonDS >/dev/null || break; sleep 0.2; done
    pkill -9 -x melonDS 2>/dev/null || true
    while pgrep -x melonDS >/dev/null; do sleep 0.2; done
fi
if [ "$save" != "-" ]; then
    [ -f "$save" ] || { echo "no save: $save" >&2; exit 1; }
    target="${rom%.nds}.sav"
    [ -f "$target" ] && cp "$target" "$target.bak"
    cp "$save" "$target"
fi
echo "Opening $rom"
exec "$melon" "$rom"
