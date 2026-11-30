# 01: The `gauntlet` branch builds and opens a Black 2 ROM

**What to build:** A long-lived `gauntlet` branch, cut from `main`, on which one command builds a Gauntlet ROM of
Black 2 and opens it in the emulator at the title screen, with no vanilla save loaded. The game still plays as vanilla
at this point: this ticket is the place to build, not a change to the game. `AGENTS.md` on the branch says which of
the repository's rules apply there, and the planning documents live on the branch. `main` is not changed and still
builds both ROMs byte for byte. See the spec (`../spec.md`) and `docs/adr/0001-gauntlet-on-a-long-lived-branch.md`.

Other sessions work in the main checkout at the same time, so cut and work the branch in its own worktree and do not
switch the main checkout's branch.

**Blocked by:** None (can start immediately).

**Status:** ready-for-agent

- [ ] A `gauntlet` branch exists, cut from `main`, and is pushed to `origin gauntlet`.
- [ ] On the branch, the build compiles Black 2 only and has no SHA1 or module matching checks.
- [ ] On the branch, one command builds the ROM and opens it in the emulator without copying a vanilla save beside it.
- [ ] `AGENTS.md` on the branch says that the matching rules do not apply there (both SHA1s, overlay claims, pushing
      to `main`), that the code standards, English names and clang-format do, and that commits push to
      `origin gauntlet`.
- [ ] The planning documents (`BRAINSTORM.md`, `GLOSSARY.md`, the ADR, this spec and its tickets, and the `AGENTS.md`
      summary of the Memory Shard) are committed on the branch.
- [ ] Nothing uncommitted in the main checkout is discarded without asking the user: it holds their own uncommitted
      changes to `AGENTS.md` and `docs/agents/` beside the planning files.
- [ ] `main` is unchanged, and it still builds with both SHA1s matching.

**For the user to confirm in the emulator:**

- [ ] The command opens the ROM at the title screen, with New Game and no Continue.
- [ ] A new game plays the vanilla opening, as before.
