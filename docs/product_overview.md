# AI Assistant for Frappe and ERPNext

**AI Assistant** adds a chat assistant to every Frappe and ERPNext Desk page. It works **as the signed-in user**, so it sees and does only what that user can see and do. It never changes data on its own: every change waits for the user's approval.

---

## Target Audience

- **ERPNext users** who want answers from their data without building reports or filters
- **Operations and sales teams** who make the same updates to many records every week
- **System Managers** who want AI in their ERP with clear limits, costs and an audit trail
- **Frappe partners and consultants** who need an assistant that respects each customer's permissions

---

## Key Features

### 🔎 Ask about your data
Lists, counts, totals, reports and single records, in plain language. Answers link to the records they mention. When a form is open, "this" means that record.

### ✅ Changes you approve
Create, update, submit, cancel, delete, comment, assign, run workflow actions and attach files. Each change appears as a card with the exact values: approve, edit or reject it.
- Change up to 50 records in one card: all of them change, or none do
- Emails are shown in full before they are sent
- The record's timeline notes that AI Assistant made the change for you

### 📎 Files and spreadsheets
Attach images, PDF, Word, Excel, CSV, text and audio files. Ask exact questions about spreadsheets ("total Amount by Region"), and get new Excel or CSV files to download. Your original file never changes.

### 🎙 Voice
Speak instead of typing. Check the transcript, then send it.

### 📚 Knowledge base
Answers "how do I…" questions from your own articles, chosen record types and public web pages, with each user's permissions applied to every result.

### 🤖 Agents and automations
- **Agents:** focused assistants such as "Sales helper", each with its own instructions, tools, knowledge and roles. An agent can do less than the general assistant, never more.
- **Automations:** run the assistant on a schedule or when a record is created, changed, submitted or cancelled, and get the answer as a notification or email.
- **Memory:** the assistant remembers what you ask it to, after you approve each memory.

### 🔌 Your choice of AI provider
Anthropic (Claude), OpenAI, Google Gemini, Mistral, DeepSeek, Moonshot (Kimi), any OpenAI-compatible service such as OpenRouter, Azure OpenAI, Groq or vLLM, or Ollama for models on your own servers.

### 🛡 Built for control
- Daily token limit per user and monthly cost limit per site
- Read-only mode, and record types the assistant may never touch
- AI Audit Log of every action the assistant tried
- AI Usage Summary of tokens and cost by user, model and day
- Evaluations to test a new model before you switch to it

---

## Tech Highlights

- Built for **Frappe v16**; ERPNext is optional
- Uses Frappe's own permission checks for every read and write
- Knowledge base on MariaDB 11.8 native vectors, no extra database
- Optional LangSmith tracing, which can leave out message content
- Open source under the **MIT License**, free to use

---

## About Glascutr Limited

Glascutr Limited builds apps and integrations for Frappe and ERPNext.

- **Website:** [glascutr.com](https://glascutr.com)
- **Email:** [nazmul@glascutr.com](mailto:nazmul@glascutr.com)
- **GitHub:** [GlascutrDev](https://github.com/GlascutrDev)
