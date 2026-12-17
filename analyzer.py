import json
from pathlib import Path
from datetime import date
from llm import generate_response

PROMPT_DIR = Path(__file__).parent / "prompts"

TECHNIQUES = {
    "Zero-shot": "zero_shot.txt",
    "Role Prompting": "role_prompt.txt",
    "Few-shot": "few_shot.txt",
    "Optimize Edilmiş Prompt": "optimized.txt",
    "Optimize Edilmiş Prompt V2": "optimized_v2.txt",
    "Structured Output": "structured.txt",
    "Structured Output V2": "structured_v2.txt",
    "Prompt Chaining": "chain_review.txt"
}

LIST_TYPE = {
    "type": "array",
    "items": {"type": "string"}
}

SCHEMA = {
    "type": "object",
    "properties": {
        "requirements": LIST_TYPE,
        "deliverables": LIST_TYPE,
        "deadline": {"type": "string"},
        "submission_method": {"type": "string"},
        "plan": LIST_TYPE,
        "ambiguities": LIST_TYPE,
        "checklist": LIST_TYPE
    },
    "required": [
        "requirements",
        "deliverables",
        "deadline",
        "submission_method",
        "plan",
        "ambiguities",
        "checklist"
    ],
    "additionalProperties": False
}


def load_prompt(filename):
    return (PROMPT_DIR / filename).read_text(encoding="utf-8")


def analyze_assignment(assignment, technique, reference_date=None):

    if reference_date is None:
        reference_date = date.today()

    user_content = (
        f"Bugünün tarihi: {reference_date}\n\n"
        f"Ödev yönergesi:\n{assignment}"
    )

    if technique == "Prompt Chaining":

        first_result = analyze_assignment(
            assignment,
            "Optimize Edilmiş Prompt",
            reference_date
        )

        return generate_response([
            {
                "role": "system",
                "content": load_prompt("chain_review.txt")
            },
            {
                "role": "user",
                "content": (
                    f"{user_content}\n\n"
                    f"İlk analiz:\n{first_result}"
                )
            }
        ])

    messages = [
        {
            "role": "system",
            "content": load_prompt(TECHNIQUES[technique])
        },
        {
            "role": "user",
            "content": user_content
        }
    ]

    if technique.startswith("Structured Output"):
        result = generate_response(
            messages,
            response_format=SCHEMA
        )

        return json.dumps(
            json.loads(result),
            ensure_ascii=False,
            indent=2
        )

    return generate_response(messages)