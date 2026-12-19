# Troubleshooting: "account not detected"

AIQuotaBar reads the sign-in cookies from your browser. If it says an account isn't detected, work through these steps.

## 1. Quick checks

1. Sign in to the service in your browser: claude.ai, chatgpt.com, cursor.com, or github.com (used for Copilot).
2. In AIQuotaBar, click **Detect accounts**, or click **Detect** / **Reconnect** on that account's card.
3. Wait a moment. The app also retries detection automatically about every 30 minutes for accounts that are missing or signed out.

## 2. Browsers

AIQuotaBar checks these browsers: Firefox, LibreWolf, Chrome, Arc, Brave, Edge, Chromium, Opera, Vivaldi, and Safari. You only need to be signed in on one of them.

- **Firefox and LibreWolf** are checked first and don't show a macOS Keychain prompt.
- **Chromium-based browsers** (Chrome, Arc, Brave and others) need access to your Keychain. macOS shows a prompt once: click **Always Allow** so it doesn't ask again.

If a browser holds an old or expired session, that's fine. The app tries each one and uses the first that works.

## 3. Read the log

The app writes a log to `~/.claude_bar.log`. To see the last lines:

```
tail -50 ~/.claude_bar.log
```

The log file is capped at 5 MB and keeps three older copies (`.claude_bar.log.1` to `.3`).

Look for lines that start with `cookie-detect`:

- `cookie-detect rc=0 out='[]'` means the search ran fine but found no matching cookie in any browser. Sign in to the service in a supported browser and detect again.
- A non-zero `rc` means the search itself failed. Check the `err=` part of the line.

Two more Claude messages:

- `claude cookie candidate rejected` means a cookie was found but didn't work.
- `no claude cookie candidate validated; using best-ranked` means none of the found cookies worked, so you probably need to sign in to claude.ai again.

**Before sharing log lines in an issue, remove any cookie values.**

## 4. By service

| Service | Site | Cookie it looks for |
|---|---|---|
| Claude | claude.ai | `sessionKey` |
| ChatGPT | chatgpt.com | `__Secure-next-auth.session-token` |
| Copilot | github.com | `user_session` |
| Cursor | cursor.com | `WorkosCursorSessionToken` |

If no ChatGPT browser session is found, the app falls back to your Codex CLI login, if you have one.

## 5. Claude: paste a cookie manually

If detection keeps failing, in the Claude account section click **Paste a Claude cookie manually…**. Then:

1. Open claude.ai/settings/usage in your browser.
2. Open Developer Tools and go to the Network tab.
3. Click any request and copy the `cookie` header.
4. Paste it into the box and save.

Treat this value like a password. Never post it in an issue or a screenshot.

## 6. Start fresh

Cookies and settings are stored in `~/.claude_bar_config.json`. To reset, quit AIQuotaBar, delete that file, then reopen the app and click **Detect accounts**.