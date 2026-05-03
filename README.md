# AI Support Ticket Agent

AI Support Ticket Agent is a local support-operations tool that classifies customer tickets, retrieves the most relevant knowledge-base article, drafts a first response, and recommends whether the issue should be answered, escalated, or debugged further.

## Product Screenshot

![Product screenshot](assets/product-screenshot.png)

The system combines deterministic routing logic with a local AI analyst so teams can keep rule-based results reproducible while using AI to explain risk, ownership, and next steps in plain language.

## What It Does

- Loads support tickets and knowledge-base articles from local JSON files.
- Classifies each ticket into billing, login, integration, bug, or general support categories.
- Scores operational priority from customer impact, severity, keywords, and account context.
- Retrieves the best matching knowledge-base article for the ticket category.
- Drafts a customer-ready response and recommended next step.
- Adds an AI analyst layer that summarizes customer risk, recommended owner, and response improvements.

## AI Features

- Local AI analyst for ticket risk summaries and escalation reasoning.
- AI-generated response critique grounded in the deterministic classification result.
- Structured JSON output so the AI result can be used by dashboards or workflow tools.
- Browser UI panel that displays ticket output and AI insight side by side.

The AI layer is optional. If LM Studio or the local model is unavailable, the deterministic workflow still runs.

## Architecture

```text
samples/tickets.json
        |
        v
Deterministic ticket classifier -> priority scorer -> KB retrieval -> response draft
        |
        v
Local AI analyst endpoint -> executive summary, risk, owner, improved response
        |
        v
Browser UI / JSON output
```

## Run

```powershell
run.bat
```

Then open the local browser URL printed by the script.

## Local AI Setup

The app is designed for a local OpenAI-compatible server such as LM Studio.

- Default endpoint: `http://127.0.0.1:1234/v1/chat/completions`
- Default model used in the project: `google/gemma-4-e4b`

## Main Files

- `app.py` - ticket classification, priority scoring, KB retrieval, and AI analyst prompt.
- `server.py` - local web API for the browser UI.
- `web/index.html` - operator-facing interface.
- `samples/tickets.json` - example ticket queue.
- `samples/knowledge_base.json` - category-specific support guidance.

## Example Output

The output includes ticket category, priority score, knowledge article, next step, drafted response, and an optional `ai_copilot` section with executive summary, risk level, recommended owner, and response improvement.
