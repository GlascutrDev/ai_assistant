# AI Assistant Settings: what each field does

AI Assistant Settings is a single record for the whole site. Every provider, model, API key and limit the assistant uses comes from here. None of them is fixed in the code.

## 1. General tab

| Field | What it does | Why you would change it |
|---|---|---|
| **Enabled** | Turns the whole assistant on or off | When it is off, no part of the assistant works. Keep it off until setup is finished. |
| **Assistant Name** | The name the chat shows (default "AI Assistant") | To use your own brand name |
| **Allowed Roles** | Users with these roles can also use the assistant | Users with the **AI Assistant User** role and System Managers always can. Add a role such as "Sales User" to give a whole team access without giving each person a new role. |
| **Extra Instructions** | Text added to the assistant's instructions | To teach it your company's terms, language or rules, for example "Always show amounts in BDT" |

## 2. Models tab

### Providers (table: AI Provider Credential)

Each row is one account with an AI provider.

| Field | What it does |
|---|---|
| **Provider** | Anthropic, OpenAI, Moonshot, Gemini, DeepSeek, Mistral, Ollama or OpenAI Compatible |
| **Label** | A unique name for this account, for example "OpenAI prod". Model rows use this name to pick the account. |
| **Api Key** | Stored encrypted. It is used only on the server and is never sent to the browser. |
| **Base URL** | Leave empty to use the provider's default address. Required for OpenAI Compatible services such as OpenRouter, vLLM or Groq. |
| **Organization** | OpenAI only, optional |
| **Enabled** | Whether this account is used |

### Models (table: AI Model Profile)

Each row describes one model.

| Field | What it does |
|---|---|
| **Profile ID** | A short unique name, for example `claude-main`. You pick models by this name under Model Choice. |
| **Provider Label** | Which provider account (by its Label) to use |
| **Model Name** | The model's name at the provider |
| **Model Type** | Chat, Embedding or Speech-to-text |
| **Max Output Tokens, Context Window** | How long an answer can be, and how much text the model can take in |
| **Temperature / Use Default Temperature** | How varied the answers are. Some models (Claude Opus 5.5, Sonnet 5.5, Fable) do not accept a temperature: turn on **Use Default Temperature** for them. |
| **Timeout Seconds** | How long to wait for the provider before giving up |
| **Dimensions** | Embedding models only: the size of each vector |
| **Supports Tools / Images / PDF / Audio** | What the model can handle. The main model must have **Supports Tools** on. With **Supports PDF** on, PDFs go to the model as they are; otherwise their text is extracted and sent. |
| **Input / Output Cost per 1M Tokens, Cost Per Audio Minute** | Prices used for the AI Usage Log and the monthly cost limit |

### Model Choice

| Field | What it does |
|---|---|
| **Main Model** | Answers every user's questions |
| **Test/Evaluation Model** | Only grades the main model's answers in evaluation runs. It never answers users. Pick a model from a different provider, so a model never grades its own answers. |
| **Embedding Model** | Turns text into vectors, to search the knowledge base and large files |
| **Speech Model** | Turns voice recordings and audio files into text |

## 3. Limits and Safety tab

| Field | Default | What it does |
|---|---|---|
| **Max Model Calls Per Turn** | 12 | How many times the model may be called for one question. Stops endless loops and extra cost. |
| **Max Tool Calls Per Turn** | 20 | How many tools may run for one question |
| **Max Rows Per Read** | 100 | How many records one read can return. The app never returns more than 500, whatever you set. |
| **Max Tool Result Chars** | 12000 | Longer tool results are shortened, so the conversation does not fill up |
| **Summarize After Tokens** | 60000 | When a conversation grows past this, its older part is summarised |
| **User Daily Token Limit** | 200000 | How many tokens one user may use per day (0 = no limit) |
| **Site Monthly Cost Limit** | 0 | The most the whole site may spend per month (0 = no limit) |
| **Read Only Mode** | Off | When on, the assistant cannot change anything |
| **Action Request TTL (Minutes)** | 60 | A change that waits this long for Approve or Reject expires |
| **Blocked DocTypes** | — | One DocType per line that the assistant never reads or writes, for example Salary Slip. The assistant's own AI DocTypes are always blocked. |

## 4. Knowledge tab

| Field | What it does |
|---|---|
| **RAG Enabled** | Lets the assistant search the knowledge base |
| **Index Stale** | Set by the app, not by you. It turns on when you change the embedding model, and knowledge search stays off until you run **Actions → Rebuild Knowledge Index**, because old and new vectors do not match. |
| **Knowledge Sources** | Which DocTypes' records are added to the knowledge base. Each row has a **Source Doctype**, **Content Fields** (empty = all text fields), **Filters (JSON)** (for example `{"docstatus": 1}`) and **Enabled**. |
| **Chunk Size** (1200) | Text is split into pieces of about this many characters |
| **Chunk Overlap** (150) | How many characters neighbouring pieces share, so a sentence split in two keeps its meaning |
| **Top K** (6) | How many of the closest pieces one search returns |

## 5. Voice and Files tab

| Field | What it does |
|---|---|
| **Voice Enabled** | Shows the microphone button |
| **Max Voice Seconds** (120) | The longest recording allowed |
| **Voice Auto Send** | When on, the transcript is sent at once. When off (the default), the user checks and corrects it, then presses Send. |
| **Attachments Enabled** | Turns on the paperclip, drag and drop, and paste |
| **Allowed File Types** | Which file extensions are allowed. The app also checks each file's real type from its content, so renaming a file does not get around this. |
| **Max File Size (MB)** (20) | The largest file allowed |
| **Max Files Per Message** (5) | How many files one message can carry |
| **Max Attachment Text Chars** (30000) | Files with more text than this are not sent to the model whole. They are split up and searched instead. |

## 6. LangSmith tab

| Field | What it does |
|---|---|
| **LangSmith Enabled** | Records each answer as a trace in LangSmith, for debugging and quality checks |
| **LangSmith API Key** | Stored encrypted. Each site can have its own key. |
| **LangSmith Project** | Empty = `ai_assistant-<site>` |
| **LangSmith Endpoint** | Empty = LangSmith's hosted service. Enter your own address if you host LangSmith yourself. |
| **Hide Inputs and Outputs** (on) | Traces leave out the text of messages and keep only their structure, so your business data does not leave the site |

### Evaluation

| Field | What it does |
|---|---|
| **Evaluation Dataset** | The name of the LangSmith dataset that holds the test questions |
| **Evaluation User** | The user the assistant acts as during an evaluation. It cannot be Administrator or a System Manager, so the permission checks are real. |
| **Min Correctness** (80%) · **Min Groundedness** (90%) | Pass marks. Do not make a model the Main Model if it scores below them. |
| **Evaluation Max Concurrency** (2) | Not used yet: evaluations always run one question at a time. |

### Retention

| Field | What it does |
|---|---|
| **Conversation Retention Days** (180) | A daily job deletes conversations older than this, with their messages and files (0 = keep them) |

## Minimum setup

1. Add a provider.
2. Add at least one Chat model, with **Supports Tools** on.
3. Choose it as the **Main Model**.
4. Run **Actions → Test Connection**.
5. Turn on **Enabled**.

Knowledge, voice, files and LangSmith are optional. Turn them on when you need them.
