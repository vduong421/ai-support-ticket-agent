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

With local AI copilot enabled:

```powershell
python app.py --tickets samples/tickets.json --kb samples/knowledge_base.json --use-ai
```

## Example Output

The program prints a JSON report with:

- ticket id
- category
- priority
- matched knowledge-base article
- draft response
- recommended next step
- optional `ai_copilot` section with executive summary, risk level, recommended owner, and improved response

## Engineering Impact
- Built a Python support-ticket agent that classifies customer issues, retrieves relevant knowledge-base guidance, drafts responses, and recommends escalation steps.
- Designed a structured agent workflow with classify, retrieve, draft, and route stages, producing JSON outputs for review or dashboard integration.
- Implemented lightweight priority scoring and response generation to demonstrate practical AI-support automation patterns.

## Project Workbench

Launch the production-style desktop workbench with:

```powershell
launch-workbench.bat
```

What it adds:

- Local-first AI copilot using `google/gemma-4-e4b` by default
- Operator-focused workbench for reviewing real project inputs and outputs
- System design, production-impact, and operational brief generation on demand
- Grounded responses based on this project's README, sample files, and deterministic outputs

