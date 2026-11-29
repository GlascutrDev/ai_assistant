# User Guide

## Installation

On Frappe Cloud, install **AI Assistant** from the Marketplace on your site's Apps tab.

On your own bench:

```bash
cd /path/to/your/bench
bench get-app https://github.com/GlascutrDev/ai_assistant --branch main
bench setup requirements --python
bench --site your-site.com install-app ai_assistant
bench build --app ai_assistant
```

### Prerequisites

- Frappe v16 (ERPNext is optional)
- Python 3.14
- MariaDB 11.8 or later, for the knowledge base
- An API key for at least one AI provider, or a local Ollama server

---

## Setting Up (System Manager)

### Step 1: Add a provider

Open **AI Assistant Settings** → **Models** tab. In **Providers**, add a row:

| Field | Description |
| --- | --- |
| **Provider** | Anthropic, OpenAI, Moonshot, Gemini, DeepSeek, Mistral, Ollama or OpenAI Compatible |
| **Label** | A unique name for this account, for example "OpenAI prod" |
| **Api Key** | The provider's API key (stored encrypted; not needed for Ollama) |
| **Base URL** | Required for OpenAI Compatible services; otherwise leave empty |

### Step 2: Add models

In **Models**, add one row per model:

| Field | Description |
| --- | --- |
| **Profile ID** | A short name, for example `claude-main` |
| **Provider Label** | The Label of the provider row from step 1 |
| **Model Name** | The model's name at the provider |
| **Model Type** | Chat, Embedding or Speech-to-text |
| **Supports Tools** | Must be on for the chat model that answers users |

### Step 3: Choose models and turn it on

1. Under **Model Choice**, pick the **Main Model**. Pick an **Embedding Model** for the knowledge base and a **Speech Model** for voice if you want them.
2. Click **Actions → Test Connection**.
3. On the **General** tab, turn on **Enabled**.
4. Give users the **AI Assistant User** role, or add their roles to **Allowed Roles**.

Every field is explained in the [Settings Reference](?page=settings).

---

## Using the Assistant

### Chat

1. Click the round button at the bottom right of any Desk page, or press **Ctrl+I**.
2. Type a question, for example "How many open Sales Orders do we have this month?"
3. For a larger view and your conversation list, open **AI Assistant** from the apps screen.

### Approving changes

The assistant never changes data on its own. It shows a card with the change:

1. **Approve** runs the change as you.
2. **Edit** lets you correct the values first.
3. **Reject** cancels it. You can say why, and the assistant will adjust.

Open approvals expire after the time set in Settings.

### Files and voice

1. Click the paperclip, drag files onto the chat, or paste an image. Wait until each file shows as ready, then send.
2. Click the microphone and speak. Recording stops after 3 seconds of silence. Check the text, then press **Send**.

---

## Managing Conversations and Memories

### Conversations

Open the full page to see your conversations. Archive one you no longer need. Conversations older than the retention period in Settings are deleted automatically.

### Memories

Open **AI Memory** to see, change or delete what the assistant remembers about you. Only you see your own memories.

---

## Troubleshooting

| Issue | Possible Cause | Solution |
| --- | --- | --- |
| No chat button | Assistant not enabled, or user has no access | Turn on **Enabled** and give the user the **AI Assistant User** role |
| "The AI provider is not responding" | Wrong key, model name or base URL | Run **Actions → Test Connection**, then check the Error Log |
| Replies appear only when complete | Realtime (socket.io) not reachable | Check that socket.io runs and is proxied, then hard-refresh |
| Knowledge search returns nothing | Index stale after an embedding model change | Run **Actions → Rebuild Knowledge Index** |
| Microphone does not start | Page not opened over HTTPS | Open the site over HTTPS |

---

## FAQ

**Q: Can the assistant see data the user cannot?** A: No. Every read and write uses the signed-in user's permissions.

**Q: Where does my data go?** A: To the AI provider you choose in Settings. With Ollama, it stays on your servers. See the [Privacy Policy](?page=privacy).

**Q: Does it need ERPNext?** A: No. It works on any Frappe v16 site, and with ERPNext, HRMS and other apps.

**Q: What does it cost?** A: The app is free. You pay your AI provider for the models you use.

---

## API Reference

The chat UI uses whitelisted methods under `ai_assistant.api.chat` and `ai_assistant.api.settings`. They are internal to the app and may change between versions; there is no public API.

---

## Support

For issues, feature requests, or professional support:

- 📧 **Email:** [nazmul@glascutr.com](mailto:nazmul@glascutr.com)
- 🐞 **GitHub Issues:** [Submit an issue](https://github.com/GlascutrDev/ai_assistant/issues)
- 🌟 **Contribute:** Star the repo and submit pull requests
