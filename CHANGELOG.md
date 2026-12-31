# Changelog

## 0.3.5 - 2027-01-01

- Route reproducible problems in covered repositories to a configured Agent Kit maintainer from global Codex, Claude Code and OpenCode instructions. Keep publication authority separate from incident reports.

## 0.3.4 - 2026-12-31

- Pass exact project paths in a TOML value for the opt-in Codex trust launcher. Dots and quotes in checkout names now survive CLI parsing. Keep existing sandbox and approval settings.

## 0.3.3 - 2026-12-30

- Pin RTK 1.4.0 and codebase-memory-mcp 0.13.0 for Codex on Linux x86-64 with verified executable hashes. Keep existing switches and shared indexes.

## 0.3.2 - 2026-12-15

- Codex preserves exact Git checks, structured output flags and compound commands.
  Prefix a search with `command` to skip the RTK preview.
- Accept Herdr's explicit `--no-daemon` in the optional launcher and detect launcher drift.
- Support explicit `persistent` effort in local preferences on compatible installations.

## 0.3.1 - 2026-12-01

- Document the upstream contribution checklist and require user authorization before publication.
- Claude Code: `hooks/cbm-session-reminder.sh`, the second script `/stack on cbm` registers; it was
  produced only by the forbidden CBM installer.
- Claude Code: `toggle.py on` defers CBM and context-mode hook entries whose scripts are unavailable
  or lack execute permission. Run `on` again after fixing the scripts.

- Pin RTK 1.3.0 with a verified executable SHA-256 and verify the Codex hook rewrite.
- Document an isolated, reversible evaluation of Caveman trim-2 5.1.0.

## 0.3.0 - 2026-11-14

- Codex: compact history at 160000 tokens instead of waiting for the model's context limit.
- Codex: optional local reasoning effort, additional read denies and a standalone auto-trust
  launcher. The launcher keeps Auto-review, the sandbox and separate hook trust, supports `-C` /
  `--cd`, and always selects `--no-daemon`.
- Codex: remove unsupported `auto_review.extra_policy`; doctor validates strict CLI startup.
- Codex: fix plugin toggles consuming newlines before the next TOML table; preserve comments.
- Codex: retain existing read denies and move skill backups outside active skill discovery.
- RTK: pin 1.2.0 with verified binary SHA-256; keep the trusted hook command stable.
- Document TokenEconomizer's model-judge overhead in shadow mode and distinguish raw usage,
  cached input and fallback-weighted estimates. Installation preserves the plugin's enabled state.

## 0.2.3 - 2026-11-09

- Codex: `features.daemon_auto_start = false`; a plain `codex` no longer runs commands in the shared
  app-server daemon with another terminal's environment.
- Codex: the profile `workspace-only` allows writes to the shared orchestration caches
  `~/.cache/herdr-orch` and `~/.cache/herdr-agent-kit`.

## 0.2.2 - 2026-11-09

- Codex: the permission profile `workspace-only` turns the network on, as for Claude Code Bash;
  without it commands cannot reach local Unix sockets (herdr-core `hc`, Docker).

## 0.2.1 - 2026-11-04

- Codex: the RTK hook command goes through the skill link `~/.agents/skills/token-stack`; moving the
  repository no longer makes Codex ask to review hooks again.

## 0.2.0 - 2026-11-04

- OpenCode: `install.sh`, `verify.sh`, plugin copies (RTK, Caveman, Ponytail), Caveman skill and
  `AGENTS.stack.md` loaded through `instructions`.
- Global rules of every agent carry a short stack notice; agents suggest switches, the person runs them.
- Claude Code `RULES.md`: structural read rule, Ponytail and GSD rules.
- Troubleshooting: `codex sandbox` inside a Codex session, relative OpenCode `instructions`.

## 0.1.0 - 2026-11-03

- First public version: stack description, setup and update procedures, decisions, journal,
  troubleshooting, Claude Code, Codex and OpenCode configuration examples with rationale.
- Codex installer (`manage.py`): permission profile mirrors Claude Code read denies (no `":root"` deny),
  `doctor` checks `codex sandbox -- /bin/true`, local rules from `local/codex/AGENTS.md` are appended
  to the global `AGENTS.md`.
- Claude Code switcher (`toggle.py`) and both installers without machine-specific paths.
- `scripts/self-check.sh`: installer tests, privacy and typography checks.
