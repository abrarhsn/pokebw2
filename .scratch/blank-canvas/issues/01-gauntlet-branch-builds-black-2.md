# 01: The `gauntlet` branch builds and opens a Black 2 ROM

**What to build:** A long-lived `gauntlet` branch, cut from `main`, on which one command builds a Gauntlet ROM of
Black 2 and opens it in the emulator at the title screen, with no vanilla save loaded. The game still plays as vanilla
at this point: this ticket is the place to build, not a change to the game. `AGENTS.md` on the branch says which of
the repository's rules apply there, and the planning documents live on the branch. `main` is not changed and still
builds both ROMs byte for byte. See the spec (`../spec.md`) and `docs/adr/0001-gauntlet-on-a-long-lived-branch.md`.

Other sessions work in the main checkout at the same time, so cut and work the branch in its own worktree and do not
switch the main checkout's branch.

**Blocked by:** None (can start immediately).

**Status:** resolved

- [x] A `gauntlet` branch exists, cut from `main`, and is pushed to `origin gauntlet`.
- [x] On the branch, the build compiles Black 2 only and has no SHA1 or module matching checks.
- [x] On the branch, one command builds the ROM and opens it in the emulator without copying a vanilla save beside it.
- [x] `AGENTS.md` on the branch says that the matching rules do not apply there (both SHA1s, overlay claims, pushing
      to `main`), that the code standards, English names and clang-format do, and that commits push to
      `origin gauntlet`.
- [x] The planning documents (`BRAINSTORM.md`, `GLOSSARY.md`, the ADR, this spec and its tickets, and the `AGENTS.md`
      summary of the Memory Shard) are committed on the branch.
- [x] Nothing uncommitted in the main checkout is discarded without asking the user: it holds their own uncommitted
      changes to `AGENTS.md` and `docs/agents/` beside the planning files.
- [x] `main` is unchanged, and it still builds with both SHA1s matching.

**For the user to confirm in the emulator:**

- [x] The command opens the ROM at the title screen, with New Game and no Continue.
- [x] A new game plays the vanilla opening, as before.

## Comments

**2026-11-30, agent.** Done on `gauntlet`, in the worktree `.claude/worktrees/gauntlet`, and pushed to
`origin gauntlet`. The branch was cut from the local `main` (`dc6238e020`), which was two commits ahead of
`origin/main` (the brainstorm and `melon-run.sh`), so it carries them too.

- `configure.py` builds `b2_us` only (`GAUNTLET_VERSIONS`), rejects `w2_us`, and sets `matching = False`: no `sha1`
  or `check_modules` edge, no comparison of the archives with the original. The base ROM's own SHA1 check stays, since
  the build extracts the vanilla files from it. The branches for a matching build are kept, unreachable, to keep
  merges from `main` small. With the game still vanilla, the ROM it builds has vanilla Black 2's SHA1.
- `./melon-run.sh` builds that ROM and opens it with no save beside it: the ROM's own `.sav` is moved to a dated
  `.sav.bak`, and no save is copied in. `--keep-save` continues the last Gauntlet game.
- `AGENTS.md` and `CONTRIBUTING.md` say which rules apply on the branch. CI does not run on pushes to `gauntlet`.
- The planning files were copied from the main checkout's working tree, not moved: they are still there, uncommitted,
  until the user says whether to remove them. `docs/agents/` and the "Agent skills" section of `AGENTS.md` came along,
  since they describe the `.scratch/` tracker that lives on this branch.
- Left for the user: the two emulator checks below.

**2026-11-30, agent.** As the spec says, the planning files moved with the branch. All 17 of them in the main
checkout were first checked to be byte-identical to `a9786a2f66` on `origin/gauntlet`. Then `AGENTS.md` and
`BRAINSTORM.md` were restored to `main`'s commit there, and the untracked copies (`.scratch/`, `GLOSSARY.md`,
`docs/adr/`, `docs/agents/`) were removed. The main checkout is clean on `main` at `dc6238e020`. `./melon-run.sh` opened
the ROM in melonDS with no save beside it.

**2026-11-30, user.** Confirmed in the emulator: the ROM opens at New Game with no Continue, and a new game plays the
vanilla opening.
