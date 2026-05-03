import argparse
import json
from pathlib import Path
import sys

SHARED = Path(__file__).resolve().parents[1] / "_shared_project_workbench"
if str(SHARED) not in sys.path:
    sys.path.insert(0, str(SHARED))

try:
    from local_llm import chat_json
except Exception:
    def chat_json(prompt, model="google/gemma-4-e4b"):
        return {
            "executive_summary": "Local LLM helper was not found, so this fallback returned deterministic-only guidance.",
            "customer_risk": "unknown",
            "recommended_owner": "support",
            "suggested_next_action": "Review the deterministic triage output and knowledge-base match.",
            "improved_response": "Thanks for the details. I am reviewing the issue and will follow up with the next step."
        }


CATEGORY_KEYWORDS = {
    "billing": ["invoice", "payment", "refund", "charge", "billing"],
    "login": ["login", "password", "locked", "mfa", "account"],
    "integration": ["api", "webhook", "integration", "token", "sync"],
    "bug": ["error", "crash", "broken", "failed", "bug"],
}

HIGH_PRIORITY_WORDS = ["production", "blocked", "urgent", "down", "security", "lost"]


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def classify_ticket(ticket):
    text = f"{ticket.get('subject', '')} {ticket.get('body', '')}".lower()
    scores = {
        category: sum(1 for keyword in keywords if keyword in text)
        for category, keywords in CATEGORY_KEYWORDS.items()
    }
    category, score = max(scores.items(), key=lambda item: item[1])
    return category if score else "general"


def priority_score(ticket):
    text = f"{ticket.get('subject', '')} {ticket.get('body', '')}".lower()
    base = int(ticket.get("customer_tier", 1))
    urgency = sum(2 for word in HIGH_PRIORITY_WORDS if word in text)
    age = min(int(ticket.get("age_hours", 0)) // 12, 3)
    return min(base + urgency + age, 10)


def retrieve_article(category, kb):
    return kb.get(category) or kb.get("general", {})


def draft_response(ticket, category, article, score):
    greeting = f"Hi {ticket.get('customer_name', 'there')},"
    action = article.get("recommended_action", "I am checking this with the team.")
    if score >= 7:
        action += " I am also escalating this because of the impact and priority."
    return (
        f"{greeting}\n\n"
        f"Thanks for the details. I classified this as a {category} issue. "
        f"{action}\n\n"
        "I will keep the ticket updated with the next step."
    )


def analyze_ticket(ticket, kb):
    category = classify_ticket(ticket)
    score = priority_score(ticket)
    article = retrieve_article(category, kb)
    return {
        "ticket_id": ticket.get("id") or ticket.get("ticket_id"),
        "category": category,
        "priority_score": score,
        "kb_article": article.get("title", "General Support"),
        "next_step": "escalate" if score >= 7 else "respond",
        "draft_response": draft_response(ticket, category, article, score),
    }


def ai_ticket_copilot(ticket, deterministic, article, model):
    prompt = f"""You are a support-operations AI copilot.

Use the structured ticket analysis below to improve triage quality.
Return only valid JSON with keys:
- executive_summary
- customer_risk
- recommended_owner
- suggested_next_action
- improved_response

Rules:
- stay grounded in the ticket and KB article
- do not invent product facts
- keep executive_summary to 2 sentences max
- improved_response should sound professional and concise

Ticket:
{json.dumps(ticket, indent=2)}

Deterministic analysis:
{json.dumps(deterministic, indent=2)}

Knowledge article:
{json.dumps(article, indent=2)}
"""
    return chat_json(prompt, model=model)


def main():
    parser = argparse.ArgumentParser(description="Classify support tickets and draft agent responses.")
    parser.add_argument("--tickets", required=True)
    parser.add_argument("--kb", required=True)
    parser.add_argument("--use-ai", action="store_true", help="Call the local LM Studio model for deeper triage guidance.")
    parser.add_argument("--model", default="google/gemma-4-e4b")
    args = parser.parse_args()

    tickets = load_json(args.tickets)
    kb = load_json(args.kb)
    report = []
    for ticket in tickets:
        deterministic = analyze_ticket(ticket, kb)
        if args.use_ai:
            article = retrieve_article(deterministic["category"], kb)
            ai_result = ai_ticket_copilot(ticket, deterministic, article, args.model)
            deterministic["ai_copilot"] = ai_result
        report.append(deterministic)
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

