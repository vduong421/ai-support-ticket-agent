import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)

if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app import analyze_ticket, classify_ticket, priority_score


def test_classify_ticket_detects_billing_issue():
    ticket = {"subject": "Refund invoice", "body": "I need help with a payment charge."}

    assert classify_ticket(ticket) == "billing"


def test_priority_score_caps_at_ten_for_urgent_production_issue():
    ticket = {
        "subject": "Production down",
        "body": "Urgent security issue blocked our login.",
        "customer_tier": 5,
        "age_hours": 48,
    }

    assert priority_score(ticket) == 10


def test_analyze_ticket_uses_kb_and_escalates_high_priority():
    ticket = {
        "id": "T-1",
        "subject": "Production API down",
        "body": "Our webhook integration is blocked.",
        "customer_tier": 5,
        "age_hours": 24,
        "customer_name": "Ava",
    }
    kb = {"integration": {"title": "API Troubleshooting", "recommended_action": "Check token scopes."}}

    result = analyze_ticket(ticket, kb)

    assert result["category"] == "integration"
    assert result["next_step"] == "escalate"
    assert result["kb_article"] == "API Troubleshooting"
    assert "Ava" in result["draft_response"]
