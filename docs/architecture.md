# Architecture

How AIQuotaBar is put together, and the decisions behind it.

## Layout

`claude_bar.py` is a shim; the code is the `aiquotabar/` package. No build step.

```
aiquotabar/
├── config.py     config + thresholds (~/.claude_bar_config.json), logging
├── theme.py      provider identity: names, brand colours, icons (single source)
├── providers.py  fetchers → UsageData / ProviderData; LimitRow has resets_at + window_secs
├── history.py    burn rate (short-term JSON) + SQLite samples/daily stats + 24h trends
├── viewmodel.py  PURE PYTHON: app state (Snapshot) → JSON for the UI; settings allow-list
├── web/          index.html + app.css + app.js: panel, settings, history, welcome, share card
├── webview.py    WKWebView host, NSPanel, windows, JS↔Python bridge (only WebKit code)
├── ui.py         ClaudeBar(rumps.App): fetch loop, alerts, status title, bridge actions
├── demo.py       deterministic sample data (--demo, screenshots, tests)
├── widget.py / update.py   WidgetKit cache, git auto-update
└── __main__.py   entry: --demo, --history, --version, single-instance lock
```

- The page only renders `AIQ.render(state)` and posts `{action: ...}` messages; Python validates
  every action (`viewmodel.apply_setting` allow-list, `ui._safe_url` host allow-list). Untrusted
  text is rendered with `textContent`, never `innerHTML`.
- If WebKit can't load (or the page never reports `ready`), the app falls back to a text NSMenu.
- Tests: `pip install -r requirements-dev.txt && python3 -m pytest`: view model, providers,
  history, the native shell against fake Cocoa modules (`tests/fake_macos.py`), and the real web
  UI in headless Chromium. README images: `python3 tools/screenshots.py --readme`.

## Widget (optional)

A native macOS WidgetKit widget in `AIQuotaBarWidget/` shows usage on the desktop.

**Data flow:** `claude_bar.py` → `~/Library/Application Support/AIQuotaBar/usage.json` → WidgetKit reads it.

- `_write_widget_cache()` runs after every fetch cycle (atomic write, never crashes main app)
- Widget refreshes every 15 min via `TimelineProvider`
- Shows stale indicator if data is >30 min old
- Small widget: circular gauge (Claude session %). Medium: side-by-side bars
- Requires Xcode 15+ to build; entirely optional: menu bar app works without it

## Key decisions to preserve

- **Session (5-hour) drives the Claude status bar number**, not the max of all limits.
  Weekly limits appear in the panel (a trailing `·` marks a maxed weekly limit). Users can opt into
  more Claude segments (`claude_bar_metrics`: session / weekly / weekly_sonnet, tagged 5h / 7d /
  7d·S only when more than one shows). The share card uses the same number as the bar. The
  panel's hero card, by contrast, shows the *binding* constraint across all providers.
- **The widget can be turned off** (`widget_enabled`). When it's off, or the host app isn't
  installed, the app never runs `open -a AIQuotaBarHost` (that launch is what brings back the
  host's window).
- **Firefox/LibreWolf first** in browser detection order: no Keychain prompt, zero friction.
  Chromium browsers (Arc, Chrome, Brave) come after; they need one-time "Always Allow".
- **API utilization scale is now consistent**: all fields (`five_hour`, `seven_day`,
  `seven_day_sonnet`) return 0–100 percentage. No conversion needed.
- **`rumps.notification` crashes** in dev (missing Info.plist CFBundleIdentifier).
  All notifications go through `_notify()` which swallows the exception silently.
- **Cookies are cached** in `~/.claude_bar_config.json`. Auto-detect runs on first launch
  and on repeated 401/403 failures to silently refresh the session.
- **ChatGPT falls back to the Codex CLI login** (`$CODEX_HOME` or `~/.codex/auth.json`) when no
  browser session is found or the stored one fails. `chatgpt_cookies == "codex-cli"` marks that
  mode. The token is read on every fetch, never copied into our config and never refreshed:
  a refresh rotates Codex's refresh token and signs the Codex CLI out.

## API behaviour (confirmed)

```
GET https://claude.ai/api/organizations/{org_id}/usage
```
Requires Cloudflare bypass: use `curl_cffi` with `impersonate="chrome131"`.

Response fields:
| Field              | Meaning                        | Utilization scale |
|--------------------|--------------------------------|-------------------|
| `five_hour`        | Current session (5-hr limit)   | 0–100 percentage  |
| `seven_day`        | Weekly all-models              | 0–100 percentage  |
| `seven_day_sonnet` | Weekly Sonnet-only             | 0–100 percentage  |
| `extra_usage`      | Overage toggle (null = off)    |:                 |

## Rules

- Do not add a `session_key` field: the app uses full cookie strings, not just the session key.
- Do not multiply utilization values by 100: all fields now return 0–100 percentages directly.
- Do not call `rumps.notification()` directly: always use `_notify()`.
- Do not load remote scripts, fonts or images in `aiquotabar/web/` (CSP blocks them anyway), and
  never put untrusted text into `innerHTML`.
- Do not store cookies in plaintext anywhere other than `~/.claude_bar_config.json` (which is gitignored).
- Do not add Electron, a web server, or any always-on background process beyond the menu bar app itself.
- Do not make the README longer than it already is: trim if anything.
- Do not add features that don't drive stars or retention. Every line of code should serve growth.
