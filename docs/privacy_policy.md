# Privacy Policy

**Effective date:** 29 November 2026

AI Assistant runs inside your own Frappe or ERPNext site. Glascutr Limited does not receive, store or see the data you use with it. This policy explains what the app stores, where it sends data, and who is responsible for it.

## 1. Who we are

AI Assistant ("the app") is published by Glascutr Limited ("Glascutr", "we", "us"). Contact us at [nazmul@glascutr.com](mailto:nazmul@glascutr.com).

## 2. Our role and yours

The app is software that you install on a Frappe site you control, either on your own servers or on Frappe Cloud. You (the organisation that installs the app) decide what data the app processes and which AI provider receives it. Under data protection laws such as the GDPR, you are the controller of that data. Glascutr does not process it on your behalf.

The app does not send usage data, analytics or any other information to Glascutr.

## 3. What the app stores in your site

The app stores the following in your site's own database and file storage:

- conversations and messages between users and the assistant
- files users attach, and text extracted from them
- memories and feedback that users approve or give
- pending and completed change requests, with their values
- usage records: tokens, cost, model and user
- an audit log of the actions the assistant tried and their outcome, without document content
- a knowledge index built from the knowledge documents and record types your administrator chooses
- the AI provider API keys your administrator enters, stored as encrypted password fields

The assistant reads other records in your site only as the signed-in user, within that user's existing permissions.

## 4. Where the app sends data

To answer a question, the app sends data from your site to outside services that your administrator configures:

| Service | What is sent | When |
| --- | --- | --- |
| The AI provider you choose (for example Anthropic, OpenAI, Google, Mistral, DeepSeek, Moonshot, or an OpenAI-compatible service) | The user's messages, conversation history, the records and files the assistant reads to answer, audio for speech-to-text, and text for the knowledge index | Each time the assistant answers, transcribes or indexes |
| LangSmith | Traces of the assistant's work, with or without message content, as your administrator chooses | Only if your administrator turns tracing on |
| Public web pages | A request to fetch the page | When your administrator adds a web page as knowledge, and daily after that |
| Email recipients | The email a user approves | Only when a user approves sending an email, through your site's own email account |

If you use Ollama or another model on your own servers, no data leaves your infrastructure for answers.

Each AI provider handles the data it receives under its own terms and privacy policy. Check those terms, including whether the provider keeps or trains on your data, before you enable it.

## 5. Retention

Your administrator sets how many days conversations are kept. Each day the app deletes conversations older than that, with their messages and attachments. If the setting is 0, conversations are kept until someone deletes them. Users can see, change and delete their own memories at any time.

## 6. Security

The app relies on Frappe's own login and permission system. Every change the assistant proposes waits for the user's approval and runs with that user's permissions. You are responsible for securing your site, its server and its backups.

## 7. Data we receive directly

If you contact us for support, we receive the information you send us, such as your name, email address and the details of your request. We use this information only to answer you, and we keep it only as long as we need it to handle your request.

## 8. Your rights

For data stored in a site that uses the app, contact the organisation that runs that site, because they control it. For information you sent to Glascutr directly, you can ask us to access, correct or delete it at [nazmul@glascutr.com](mailto:nazmul@glascutr.com).

## 9. Children

The app is a business tool and is not meant for children under 16.

## 10. Changes to this policy

We will post changes on this page and update the effective date. If a change is significant, we will also note it in the app's release notes.

## 11. Contact

Glascutr Limited, [nazmul@glascutr.com](mailto:nazmul@glascutr.com)
