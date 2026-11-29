# public/js

The chat UI in Desk: plain ES modules, jQuery, Frappe's client API. No framework. Built by `bench build --app ai_assistant` from `ai_assistant.bundle.js`, loaded on every Desk page (`app_include_js`).

## Public API

| File | Exports | Purpose |
|---|---|---|
| `ai_assistant.bundle.js` | `ai_assistant.ChatPanel`, `ai_assistant.api`, `ai_assistant.extensions`, `ai_assistant.boot`, `ai_assistant.drawer` | On `app_ready`: calls `api.bootstrap()`; if `enabled`, mounts the drawer and its extensions |
| `chat/api.js` | `api` | One wrapper per `ai_assistant.api.chat.*` endpoint (`frappe.xcall`, GET or POST as in `api/README.md`) |
| `chat/drawer.js` | `ChatDrawer` | Round button + side drawer on every page, `Ctrl+I` shortcut, holds one `ChatPanel` |
| `chat/panel.js` | `ChatPanel` | Messages, input, send/stop, conversation and agent choice, the `ai_assistant_stream` realtime handler |
| `chat/render.js` | `message`, `markdown`, `tool_step`, `tool_label`, `action_card` | HTML for messages, tool steps and approval cards |
| `chat/files.js` | `FilesExtension` | Paperclip, drag and drop, paste; polls `attachment_status` |
| `chat/voice.js` | `VoiceExtension` | Microphone recording, silence stop, transcript into the input |

The full page `/desk/ai-assistant` (`ai_assistant/page/ai_assistant/ai_assistant.js`) builds its own `ai_assistant.ChatPanel` with the conversation list beside it, and mounts the same `ai_assistant.extensions`.

### Extensions

`panel.extend(ext)` calls `ext.mount(panel)`, then these optional methods:

| Method | When | Return |
|---|---|---|
| `blocks_send()` | Before a send | `true` stops the send (e.g. a file is still processing) |
| `payload()` | Before a send | Fields merged into `send_message` args (e.g. `attachments`, `voice_attachment`) |
| `sent()` | After a send | — |
| `reset()` | New or switched conversation | — |
| `on_status(data)` | Realtime `attachment_status` event | — |

Add a factory to `ai_assistant.extensions` to add an extension to both the drawer and the full page.

## Invariants

- Every value from the server or the model goes through `esc()` (`frappe.utils.escape_html`) or `frappe.markdown` (allow-list sanitizer) before it reaches the DOM. No other raw HTML, except the approval card's `diff_html`, which `tools/preview.py` builds from escaped values.
- User-facing strings in `__()`.
- The UI never decides permissions. It shows what the server returns; every check happens in `api/` and `tools/`.
- Realtime events are filtered by `conversation`. Events that arrive before `send_message` returns a new conversation id are buffered (`early_events`) and replayed.

## How to test

No JS unit tests. After `bench build --app ai_assistant`, hard-refresh Desk on `today.localhost` and check: the drawer opens with `Ctrl+I`, an answer streams, an approval card approves and rejects, a file shows as ready, voice records and stops. Server behaviour behind each call is covered by the Python tests in `tests/`.
