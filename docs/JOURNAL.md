# Journal

English | [Русский](JOURNAL.ru.md)

Dated evolution of the stack. Each entry: what changed, why, and what it gave. Machine-specific
details stay in `local/JOURNAL.md`.

## 2026-07-02 - context audit (Claude Code)

- Caveman hooks were registered twice: by the plugin and by explicit entries left in `settings.json`
  by the standalone installer. The rules block arrived twice at session start and on every message.
  The explicit entries were removed; the plugin is the only source.
- CBM was registered twice globally (`~/.claude.json` and `~/.claude/.mcp.json`), loading about 14
  tool schemas into every session. Both entries were removed; CBM moved to `.mcp.json` per project.
- Rarely needed parts of the global `CLAUDE.md` moved into skills loaded by trigger phrases
  (progressive disclosure).
- The stack switcher skill was moved under version control.

## 2026-09-17 - Codex stack and the CBM updater

- First managed installation of the Codex stack (the `*.pre-token-stack` backups date from this day).
- The CBM 0.11.0 updater added a global MCP registration and duplicate hooks again; `normalize` was
  confirmed to remove them. CBM 0.11 changed the index format: old indexes were dropped and rebuilt
  on first use.

## 2026-09-21 - hook latency

- context-mode hooks took 2.2-2.3 s: a dependency helper ran `npm install better-sqlite3` on every
  hook call, the install failed and the error was swallowed. After the fix: about 40 ms.
- The CBM gate on Grep and Glob took 1.6 s even in projects without a graph. An early exit when the
  project has no CBM in `.mcp.json` brought it to 9 ms.
- The vendor doctor reported OK in the broken state; hook timing became a check of its own.

## 2026-09-28 - shareable description

- First description of the stack meant for other people's agents: levels, compatibility,
  per-agent wiring, known problems, mode switcher requirements. Verified then: RTK 0.49.0,
  CBM 0.11.0, context-mode 1.0.169, Ponytail 4.10.0, Codex CLI 0.154.0.

## 2026-10-01 - Headroom off

- Headroom was turned off by default because of unstable operation. Turning it off by deleting
  `ANTHROPIC_BASE_URL` left terminals opened earlier pointing at the stopped proxy; the switch now
  writes the official URL explicitly.

## 2026-11-02 - Codex snapshot, TokenEconomizer, OpenCode

- Codex CLI 0.166.0, CBM 0.12.1 (one rebuild of each old index on the next indexing).
- TokenEconomizer 0.1.0 installed as a plugin in Claude Code and Codex with the shared
  `shadow=true`, `toolprune=propose`; about 60 ms per hook call.
- Codex got a permission profile and `auto_review` through the stack installer.
- OpenCode got its own managed configuration: CBM per project, context-mode as an npm plugin,
  RTK plugin, Caveman 2.7.0 and Ponytail 5.3.3 as plugins kept in the repository. Full Caveman and
  Ponytail sections were removed from its `AGENTS.md`: the plugins inject the same rules
  (about 760 and 490 words) on every turn.
- A portable brief for setting up the stack by another agent was written.

## 2026-11-03 - Codex sandbox regression, permission parity, this repository

- The Codex profile denied `":root"`. Codex starts its own binary inside bwrap, so every shell
  command failed with `bwrap: execvp .../codex`; agents started without an explicit `-s` stopped
  without doing anything. A workaround with `-s workspace-write` hid the error but dropped the
  profile and opened every file for reading.
- Fix: the Codex profile now mirrors Claude Code - everything readable except paths Claude may not
  read, writes in the workspace, `auto_review` for the rest. `doctor` runs `codex sandbox -- /bin/true`.
- Claude Code path conventions differ between lists: in `Read(...)` rules a single leading `/` is
  relative to the settings source (`~/.claude` for user settings), in `sandbox.filesystem.denyRead` it is
  absolute. The Codex installer follows both conventions.
- The stack moved into this repository: one public description with examples and reasons for every
  agent, machine specifics in the git-ignored `local/`.

## 2026-11-04 - all agents run the stack from this repository

- Each agent moved its stack part here: the Claude Code `stack` skill is linked from
  `agents/claude-code`, its switcher state stays next to it and is git-ignored; Codex installs from
  `agents/codex`; OpenCode got an installer, a verifier, plugin copies and an instructions file.
  The former per-agent folders keep only settings unrelated to the stack.
- Every agent's global rules got a short notice: a stack exists, where it is described, which
  command switches a component, and that the agent only suggests a switch and never switches by itself.
- OpenCode resolves relative `instructions` paths from the working directory; the global file uses an
  absolute path.
- `codex sandbox -- /bin/true` fails when started from inside a Codex session; the check is run from
  an ordinary terminal.
- After the move every new Codex worker stopped at "Hooks need review": Codex keys hook trust by the
  file and position of the hook and compares the hash of its command, and the command contained the
  repository path. The command now goes through the skill link, which follows the repository when it
  moves; the trusted hash stays valid.

## 2026-11-09 - Codex network on for local sockets

- A Codex session could not reach herdr-core: `hc` inside the sandbox got `Operation not permitted` on
  the core's Unix socket, then tried to start a second core and failed (systemd bus, read-only file
  system). Codex as a GSD owner or herdr worker could not start or watch agents.
- `codex sandbox` (0.167) checks: an allow rule for the socket alone (`network.unix_sockets`) does not
  help, with or without the network proxy; `network.enabled = true` does.
- The profile `workspace-only` now turns the network on. This matches Claude Code, whose Bash runs
  with the network on; read denies for secrets and workspace-only writes stay.

## 2026-11-09 - Codex without the shared daemon, writable orchestration caches

- A plain `codex` (0.167) attaches to the shared app-server daemon. The daemon runs shell commands with
  the environment of the terminal that started it: a GSD owner saw another project's `HC_TERMINAL_ID`,
  and `codex sandbox` inside it failed (nested sandbox).
- `features.daemon_auto_start = false` keeps a plain `codex` in its own process. While an old daemon is
  alive, Codex asks once whether to run without it; after the daemon stops, the question disappears.
- The profile `workspace-only` allowed writes only in the workspace, so quota ledgers and locks in
  `~/.cache/herdr-orch` and the kit cache failed with `Read-only file system`. Both caches are now
  writable; a `write` rule for a missing path is accepted by `codex sandbox`.

## 2026-11-12 - Claude hooks without their scripts

- A fresh Claude Code setup that follows the repository (no vendor CBM installer) got `SessionStart`
  hooks pointing to `~/.claude/hooks/cbm-session-reminder` after `/stack mode dev`, and
  `context-mode-cache-heal.mjs` after `on context-mode` from a disabled state: neither script is
  shipped here, so the hooks failed on every event.
- The repository now ships `cbm-session-reminder.sh`, silent outside projects with CBM attached.
  `toggle.py` reports entries with missing or non-executable scripts and saves them for the next `on`.

## 2026-11-14 - Codex launch and usage audit

Remove unsupported `auto_review.extra_policy`; doctor now validates strict CLI startup. Keep
`on-request` with `auto_review`. Compact at 160000 tokens. Explicit local preferences can select
effort and a standalone auto-trust launcher: trust matches exact cwd, not an ancestor or wildcard.
The launcher retains sandbox, action review and hook trust. Pin RTK 1.2.0 after checking its archive
digest and binary hash; the existing adapter remains compatible. TokenEconomizer shadow mode
can still call a model judge; measure ledger overhead and interventions before enabling it.

The audit also fixed plugin toggles consuming table-separating newlines and read-deny synchronization
dropping older Codex-only denies. Skill backups are moved outside discovery without deleting them.

## 2026-12-01 - RTK and an isolated Caveman trial

Verify the RTK 1.3.0 release archive and its `rg --files` hook rewrite. CBM 0.12.1 is current.
Caveman trim-2 in `balanced` cut a 240-line synthetic log from 11,512 to 3,293 UTF-8 bytes,
kept all three seeded errors, and returned a recovery handle that reproduced the source byte for
byte. A single synthetic log measures neither task quality nor provider token usage.

## 2026-12-15 - Codex output fidelity and worker startup

A synthetic Git fixture exposed missing leading whitespace in porcelain status
and a missing final DONE line in a large file read with git show. Hook replay
with RTK 1.2 and 1.3 reproduced both failures. Exact commands now keep the raw
output. Tests cover both the bypass and the ordinary rg rewrite. The launcher
also handles an explicit no-daemon option from a worker. Tests use a temporary
home to check argument forwarding and detect a replaced launcher.

## 2026-12-30

Verified the release archives and executable hashes for RTK 1.4.0 and CBM 0.13.0 on Linux x86-64. Checked the RTK hook rewrite and the exact Git output exceptions. Restart existing clients at a convenient time to pick up the binaries. Leave shared daemons and indexes in place.

## 2026-12-31 - Codex

The opt-in Codex launcher now passes the working directory as a TOML value. A regression test covers dots, spaces and quotes in a single path.
