app_name = "ai_assistant"
app_title = "AI Assistant"
app_publisher = "Glascutr Limited"
app_description = "AI assistant for Frappe and ERPNext: ask about your data, read files and prepare changes you approve, always within your own user permissions."
app_email = "nazmul@glascutr.com"
app_license = "mit"
app_logo_url = "/assets/ai_assistant/images/ai-assistant-logo.svg"

from . import __version__ as app_version

required_apps = []

after_install = "ai_assistant.install.after_install"
after_migrate = "ai_assistant.install.after_migrate"

has_permission = {
	"AI Conversation": "ai_assistant.permissions.conversation_has_permission",
	"AI Message": "ai_assistant.permissions.message_has_permission",
	"AI Attachment": "ai_assistant.permissions.owned_record_has_permission",
	"AI Action Request": "ai_assistant.permissions.owned_record_has_permission",
	"AI Usage Log": "ai_assistant.permissions.owned_record_has_permission",
	"AI Memory": "ai_assistant.permissions.memory_has_permission",
	"AI Feedback": "ai_assistant.permissions.owned_record_has_permission",
	"AI Automation": "ai_assistant.permissions.automation_has_permission",
	"AI Agent": "ai_assistant.permissions.agent_has_permission",
}

permission_query_conditions = {
	"AI Conversation": "ai_assistant.permissions.conversation_query",
	"AI Message": "ai_assistant.permissions.message_query",
	"AI Attachment": "ai_assistant.permissions.attachment_query",
	"AI Action Request": "ai_assistant.permissions.action_request_query",
	"AI Usage Log": "ai_assistant.permissions.usage_log_query",
	"AI Memory": "ai_assistant.permissions.memory_query",
	"AI Feedback": "ai_assistant.permissions.feedback_query",
	"AI Automation": "ai_assistant.permissions.automation_query",
	"AI Agent": "ai_assistant.permissions.agent_query",
}

scheduler_events = {
	"cron": {"* * * * *": ["ai_assistant.tasks.run_due_automations"]},
	"hourly": ["ai_assistant.tasks.expire_action_requests"],
	"daily": [
		"ai_assistant.tasks.purge_old_conversations",
		"ai_assistant.tasks.reindex_changed_sources",
		"ai_assistant.tasks.refresh_knowledge_pages",
	],
}

AUTOMATION_EVENT = "ai_assistant.services.automations.on_doc_event"

doc_events = {
	"*": {
		"after_insert": AUTOMATION_EVENT,
		"on_update": ["ai_assistant.rag.indexer.on_doc_change", AUTOMATION_EVENT],
		"on_submit": AUTOMATION_EVENT,
		"on_cancel": AUTOMATION_EVENT,
		"on_trash": "ai_assistant.rag.indexer.on_doc_trash",
		"after_rename": "ai_assistant.rag.indexer.on_doc_rename",
	}
}

app_include_js = "ai_assistant.bundle.js"
app_include_css = "ai_assistant.bundle.css"

add_to_apps_screen = [
	{
		"name": "ai_assistant",
		"logo": "/assets/ai_assistant/images/ai-assistant-logo.svg",
		"title": "AI Assistant",
		"route": "/desk/ai-hub",
		"has_permission": "ai_assistant.services.access.has_app_permission",
	}
]
