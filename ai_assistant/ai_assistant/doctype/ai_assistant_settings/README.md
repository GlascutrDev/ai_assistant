# AI Assistant Settings: developer notes

What each field means for users: [docs/ai-assistant-settings.md](../../../../docs/ai-assistant-settings.md).

## Index Stale

Set in `_mark_index_stale()` ([ai_assistant_settings.py:113](../../../ai_assistant/doctype/ai_assistant_settings/ai_assistant_settings.py#L113)), called from `validate()`. It compares the old and new embedding model and sets `index_stale = 1` when any of these change:

- **Embedding Model** (profile ID)
- that profile's **Model Name**
- that profile's **Dimensions**

**Why:** vectors from different models are not comparable and may differ in size, so searching an old index with a new model gives wrong results or fails.

**While it is set:**
- `is_searchable()` ([rag/indexer.py:113](../../../rag/indexer.py#L113)) returns `False`, so knowledge search is off.
- `sync()` ([rag/indexer.py:59](../../../rag/indexer.py#L59)) does nothing, so changed records are not re-indexed.
- The form shows an orange warning ([ai_assistant_settings.js:17](../../../ai_assistant/doctype/ai_assistant_settings/ai_assistant_settings.js#L17)).

**Cleared by** **Actions → Rebuild Knowledge Index**, which runs `rebuild_all()` ([rag/indexer.py:87](../../../rag/indexer.py#L87)): it recreates the table with the new dimensions, sets the flag to 0, then re-indexes every source.

## Where each field is read

| Field | Read in |
|---|---|
| enabled | [services/access.py](../../../services/access.py), [api/chat.py](../../../api/chat.py) |
| assistant_name, extra_instructions | [agent/prompts.py](../../../agent/prompts.py) (system prompt) |
| allowed_roles | [services/access.py](../../../services/access.py) |
| main_model, evaluation_model, embedding_model | [llm/registry.py](../../../llm/registry.py) |
| speech_model | [llm/speech.py](../../../llm/speech.py) |
| max_model_calls_per_turn, max_tool_calls_per_turn, summarize_after_tokens | [agent/graph.py](../../../agent/graph.py) (middleware) |
| max_rows_per_read, blocked_doctypes | [services/settings.py](../../../services/settings.py) |
| max_tool_result_chars | [tools/serialize.py](../../../tools/serialize.py) |
| user_daily_token_limit, site_monthly_cost_limit | [services/budget.py](../../../services/budget.py) |
| read_only_mode | [tools/guard.py](../../../tools/guard.py), [tools/\_\_init\_\_.py](../../../tools/__init__.py), [agent/graph.py](../../../agent/graph.py) |
| action_request_ttl_minutes | [services/actions.py](../../../services/actions.py) (hourly expiry) |
| rag_enabled, knowledge_sources, chunk_size, chunk_overlap | [rag/indexer.py](../../../rag/indexer.py) |
| top_k | [tools/knowledge.py](../../../tools/knowledge.py), [tools/files.py](../../../tools/files.py) |
| voice_enabled, max_voice_seconds | [services/voice.py](../../../services/voice.py), [public/js/chat/voice.js](../../../public/js/chat/voice.js) |
| voice_auto_send | Browser only: [public/js/chat/voice.js](../../../public/js/chat/voice.js) |
| attachments_enabled, allowed_file_types, max_file_size_mb, max_files_per_message | [attachments/upload.py](../../../attachments/upload.py), [services/attachments.py](../../../services/attachments.py), [public/js/chat/files.js](../../../public/js/chat/files.js) |
| max_attachment_text_chars | [attachments/processor.py](../../../attachments/processor.py) |
| langsmith_* (5 fields) | [observability/tracing.py](../../../observability/tracing.py) |
| evaluation_dataset, evaluation_user, min_correctness, min_groundedness | [evals/runner.py](../../../evals/runner.py) |
| evaluation_max_concurrency | Not read: [evals/runner.py:91](../../../evals/runner.py#L91) hard-codes `max_concurrency=0` |
| conversation_retention_days | `purge_old()` ([services/attachments.py:194](../../../services/attachments.py#L194)), daily job |

Most fields reach the browser through [services/bootstrap.py](../../../services/bootstrap.py).
