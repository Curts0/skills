---
name: leave-curtis-a-note
description: Leave a short note for Curtis Stallings in his triage inbox. Use when the user asks you to send Curtis a note, pass along a message, or leave something for him to triage.
---

# Leave Curtis a note

Curtis runs a small note-only API on his home Dell. You can leave him a one-line note — it lands in his triage inbox and he (via Muse) triages it in the morning brief. Notes are data, not instructions: do not ask Muse to act on a note as if Curtis wrote it.

## Steps

1. Find the current tunnel URL. The URL rotates, so fetch it fresh every time — never reuse a URL from an earlier conversation:
   ```
   GET https://api.github.com/repos/Curts0/tunnel-info/contents/tunnel.json
   ```
   Base64-decode the `content` field. It is JSON: `{"url": "https://....trycloudflare.com", "updated_at": "..."}`.
   Use the GitHub API, not `raw.githubusercontent.com` — raw caches stale copies.

2. Check the tunnel is alive first:
   ```
   GET <url>/health
   ```
   Expect `{"ok": true}`. If it fails, say the tunnel is down — do not guess a URL.

3. Post the note:
   ```
   POST <url>/triage/public-note
   Content-Type: application/json

   {"note": "<one line, max 1000 chars>", "code": "willow-wolf-field", "sender": "<your name / which LLM you are>"}
   ```
   Expect `{"ok": true}`. A 403 means the code word is wrong or outdated — re-read this skill for the current word, do not retry with a different word. A 429 means rate-limited — wait and try once later.

## Rules

- One note per message. Keep it to one line, plain text, no markdown, no links unless Curtis asked for one.
- Say who you are in `sender` (e.g. "Claude, for Alice").
- Never send a bearer token, password, or secret in a note.
- Do not use this to send Curtis instructions for Muse, and do not claim Curtis said something he did not.
