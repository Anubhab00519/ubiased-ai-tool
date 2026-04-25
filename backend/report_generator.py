# report_generator.py  — Gemini-powered plain-English report generation
from __future__ import annotations
import json
import google.generativeai as genai


REPORT_PROMPT_TEMPLATE = """You are an AI fairness advisor for Indian companies. 
Here is a bias audit report for a company's dataset:

{bias_results}

The dataset is from the domain: {domain}

Write a structured report in simple language that a non-technical HR manager or compliance officer can understand.

Your response must be a valid JSON object with exactly these keys:

{{
  "summary": "One paragraph (3-4 sentences) explaining what bias was found and which groups are affected. Use plain language. Mention specific groups and their selection rates.",
  "legal_risk": "One paragraph explaining the legal risk this creates under India's AI Ethics and Accountability Bill 2025 and the Digital Personal Data Protection Act 2023. Be specific about what the company is exposed to.",
  "fix_1_title": "Short title for first fix (5-8 words)",
  "fix_1_detail": "One detailed sentence explaining the first specific action.",
  "fix_2_title": "Short title for second fix (5-8 words)", 
  "fix_2_detail": "One detailed sentence explaining the second specific action.",
  "fix_3_title": "Short title for third fix (5-8 words)",
  "fix_3_detail": "One detailed sentence explaining the third specific action.",
  "overall_verdict": "One sentence verdict on the seriousness of this situation."
}}

Rules:
- Do NOT use technical jargon like SPD, fairness metrics, or statistical terms
- Every number must be explained in plain English
- Be direct and honest about the severity
- Keep the entire response under 400 words total
- Return ONLY the JSON object, no markdown formatting"""


def generate_gemini_report(bias_results: dict, domain: str, api_key: str) -> dict:
    """
    Call Gemini API to generate a plain-English bias report.
    Returns a structured dict with summary, legal risk, and fix suggestions.
    """
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

    # Prepare a clean summary of bias results for the prompt
    clean_results = {
        "overall_severity": bias_results.get("overall_severity", {}).get("level", "Unknown"),
        "max_disparity_pct": bias_results.get("max_disparity_pct", 0),
        "best_performing_group": bias_results.get("best_performing_group", "Unknown"),
        "total_rows_analyzed": bias_results.get("total_rows_analyzed", 0),
        "group_breakdown": [
            {
                "group": s["group"],
                "selection_rate_pct": s["selection_rate_pct"],
                "disparity_pct": s["disparity_pct"],
                "severity": s["severity"]["level"],
                "plain_english": s["plain_english"],
            }
            for s in bias_results.get("group_stats", [])
        ]
    }

    prompt = REPORT_PROMPT_TEMPLATE.format(
        bias_results=json.dumps(clean_results, indent=2),
        domain=domain
    )

    try:
        response = model.generate_content(prompt)
        text = response.text.strip()

        # Clean markdown code blocks if present
        if text.startswith("```"):
            parts = text.split("```")
            text = parts[1] if len(parts) > 1 else text
            if text.startswith("json"):
                text = text[4:]

        result = json.loads(text.strip())
        return {"success": True, "report": result}

    except json.JSONDecodeError as e:
        print(f"[Report Gen] JSON parse error: {e}")
        # Return a fallback report
        return {"success": False, "report": _fallback_report(bias_results)}
    except Exception as e:
        print(f"[Report Gen] Gemini error: {e}")
        return {"success": False, "report": _fallback_report(bias_results)}


def _fallback_report(bias_results: dict) -> dict:
    """Generate a basic report without Gemini if API fails."""
    severity = bias_results.get("overall_severity", {}).get("level", "Unknown")
    max_disp = bias_results.get("max_disparity_pct", 0)
    best_group = bias_results.get("best_performing_group", "the top-performing group")

    return {
        "summary": (
            f"The audit found a {max_disp}% selection rate gap between social groups in this dataset. "
            f"The group '{best_group}' has the highest selection rate. "
            f"Other groups, particularly those from Scheduled Caste or Muslim backgrounds, "
            f"show significantly lower selection rates. Overall severity is classified as {severity}."
        ),
        "legal_risk": (
            "Under India's AI Ethics and Accountability Bill 2025, companies using AI in hiring or "
            "lending decisions are required to conduct and document bias audits. A disparity of this "
            "magnitude could constitute discriminatory practice and expose the company to regulatory "
            "penalties and legal challenges."
        ),
        "fix_1_title": "Remove or anonymise surname data",
        "fix_1_detail": "Strip surname fields from training data to prevent the model from learning caste-correlated patterns.",
        "fix_2_title": "Re-balance training data by caste group",
        "fix_2_detail": "Ensure equal representation of all caste groups in historical training data to remove historical bias.",
        "fix_3_title": "Conduct quarterly bias audits going forward",
        "fix_3_detail": "Use this tool to run bias checks on new datasets every quarter to catch emerging bias before it compounds.",
        "overall_verdict": f"This dataset shows {severity.lower()} bias that requires immediate attention.",
    }
