#!/usr/bin/env python3
"""AI-assisted alert triage with a local Ollama model.

Reads a Wazuh alert (JSON), masks personal data, and asks a local LLM to
summarize the alert, map it to MITRE ATT&CK, suggest investigation questions
and a priority - or draft a full triage report with --report.

Usage:
    python triage_assist.py alert.json [--report] [--model llama3.1:8b]
"""
import argparse
import json
import re
from pathlib import Path

import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
PROMPT_DIR = Path(__file__).parent / "prompts"
MAX_ALERT_CHARS = 6000

USER_FIELDS = ("targetUserName", "subjectUserName", "user", "dstuser", "srcuser")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")


def mask_pii(alert: dict) -> dict:
    """Replace usernames and email addresses with stable placeholders."""
    mapping: dict[str, str] = {}

    def placeholder(value: str) -> str:
        if value not in mapping:
            mapping[value] = f"USER_{len(mapping) + 1}"
        return mapping[value]

    def walk(node):
        if isinstance(node, dict):
            return {
                k: placeholder(v) if k in USER_FIELDS and isinstance(v, str) and v else walk(v)
                for k, v in node.items()
            }
        if isinstance(node, list):
            return [walk(x) for x in node]
        if isinstance(node, str):
            return EMAIL_RE.sub(lambda m: placeholder(m.group()), node)
        return node

    return walk(alert)


def build_prompt(alert: dict, report: bool) -> str:
    template = (PROMPT_DIR / ("triage_report.txt" if report else "triage_summary.txt")).read_text()
    return template.replace("{alert}", json.dumps(alert, indent=1)[:MAX_ALERT_CHARS])


def ask_ollama(prompt: str, model: str) -> str:
    resp = requests.post(
        OLLAMA_URL,
        json={"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.2}},
        timeout=180,
    )
    resp.raise_for_status()
    return resp.json()["response"].strip()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("alert_file", type=Path)
    parser.add_argument("--report", action="store_true", help="draft a full triage report")
    parser.add_argument("--model", default="llama3.1:8b")
    args = parser.parse_args()

    alert = mask_pii(json.loads(args.alert_file.read_text()))
    answer = ask_ollama(build_prompt(alert, args.report), args.model)
    print("=== AI-DRAFT - analyst must verify before use ===\n")
    print(answer)


if __name__ == "__main__":
    main()
