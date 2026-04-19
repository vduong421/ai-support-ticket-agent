# AI Support Ticket Agent

A small Python agent workflow that classifies support tickets, retrieves relevant knowledge-base guidance, drafts a response, and recommends the next action.

## Why It Matches AI Agent Jobs

- Shows agent-style routing: classify, retrieve, draft, escalate
- Uses a lightweight knowledge base and ticket memory
- Produces structured JSON outputs that can feed a dashboard or workflow tool
- Useful for AI-agent startups such as MAI and Pylon

## Features

- Keyword-based ticket classification
- Priority scoring
- Knowledge-base retrieval
- Draft customer response generation
- Escalation recommendation
- JSON report output

## Run

```powershell
python app.py --tickets samples/tickets.json --kb samples/knowledge_base.json
```

## Example Output

The program prints a JSON report with:

- ticket id
- category
- priority
- matched knowledge-base article
- draft response
- recommended next step

## Resume Bullets

- Built a Python support-ticket agent that classifies customer issues, retrieves relevant knowledge-base guidance, drafts responses, and recommends escalation steps.
- Designed a structured agent workflow with classify, retrieve, draft, and route stages, producing JSON outputs for review or dashboard integration.
- Implemented lightweight priority scoring and response generation to demonstrate practical AI-support automation patterns.

## GitHub Reminder

Push this project to GitHub before using it as a resume link.
