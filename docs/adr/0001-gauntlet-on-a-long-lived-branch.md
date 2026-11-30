# Gauntlet lives on a long-lived branch that edits the game in place

`main` must build both ROMs byte for byte, and Gauntlet rewrites most of the game's zones, trainers and moves. We
decided that Gauntlet lives on a long-lived `gauntlet` branch, which changes the game's files directly, builds only
Black 2, drops the matching checks and merges `main` in regularly. Gauntlet's own code goes in new files with thin hooks
in the game's code, so that the merges touch as little as possible.

## Considered Options

- **A `--gauntlet` flag on `main`, with `#ifdef GAUNTLET`**, as the `following` experiment did with `--follow`. Renames
  on `main` would reach the hack's code by themselves. Rejected because the data is JSON and script files, which cannot
  be guarded, so every zone, trainer and move Gauntlet changes would exist twice, and the guards would spread through
  the battle code.
- **A separate repository.** Rejected because Gauntlet depends on the decompilation's names and tools, which still
  change daily; a branch gets them with a merge.

## Consequences

- A merge from `main` that renames a symbol can break Gauntlet code that uses the old name without a conflict.
  `config/names.txt` records every rename, so the fix is mechanical.
- The matching rules of `AGENTS.md` (both SHA1s, overlay claims, pushing to `main`) do not apply on `gauntlet`. The
  code standards, English names and clang-format do. Commits go to `origin gauntlet`.
- Gauntlet's design documents (`BRAINSTORM.md`, `GLOSSARY.md`, `docs/adr/`, `.scratch/`) are edited only on `gauntlet`.
- The experiment branches (`flight`, `following`, `sandbox`, `world`, `chunk`, `hex-status`) predate `main`'s move out
  of `src/ovNNN/` and are not part of `gauntlet`. `flight` gets ported when Fly is reached.
