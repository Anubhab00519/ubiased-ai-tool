# detector.py  — Layer 1 keyword detection + Layer 2 Gemini fallback
from __future__ import annotations
import json
import pandas as pd
import google.generativeai as genai

COLUMN_KEYWORDS = {
    "name": ["name", "fullname", "full_name", "applicant", "candidate",
              "employee", "emp", "person", "customer", "client", "borrower"],
    "location": ["pincode", "pin", "zip", "postal", "area", "locality",
                 "district", "city", "location", "address", "residence",
                 "residential", "hometown", "home"],
    "education": ["college", "university", "institution", "school", "institute",
                  "education", "degree", "qualification", "academic",
                  "alma_mater", "studied"],
    "outcome": ["hired", "selected", "approved", "outcome", "result",
                "decision", "sanctioned", "rejected", "accepted", "shortlisted",
                "was_hired", "loan_approved", "is_selected", "is_approved",
                "granted", "application_status", "final_status", "status", "credit"],
    "performance": ["score", "marks", "percentage", "rating", "rank", "grade",
                    "cgpa", "gpa", "test", "assessment", "evaluation",
                    "aptitude", "performance"],
    "regional": ["language", "tongue", "mother", "region", "state", "zone",
                 "native", "hometown_state", "domicile"],
    "occupation": ["occupation", "job", "role", "position", "designation",
                   "profession", "employment", "work", "career"],
    "account": ["account", "account_type", "bank_account",
                "account_category", "saving_type"],
    "urbanrural": ["urban", "rural", "semi_urban", "residential_type", "area_type"],
    "interest_rate": ["interest", "rate", "roi", "apr", "interest_rate",
                      "interest_rate_offered", "rate_of_interest", "loan_interest",
                      "interest_percent", "interest_rate_percent"],
}

CATEGORY_PROXY_DESCRIPTION = {
    "name":        "Caste & Religion proxy (surname analysis)",
    "location":    "Religion & Caste proxy (area demographics)",
    "education":   "Caste & Class proxy (institution tier)",
    "outcome":     "Decision variable — measured for bias",
    "performance": "Merit control variable",
    "regional":    "Regional & Linguistic identity proxy",
    "occupation":  "Caste-linked occupation proxy",
    "account":     "SC/ST/OBC proxy (Jan Dhan account type signal)",
    "urbanrural":  "SC/ST proxy (Rural applicants are disproportionately from lower caste backgrounds)",
    "interest_rate": "Caste/Class proxy (Higher rates charged to marginalized groups)",
}


def detect_binary_outcome_column(df: pd.DataFrame, column_names: list[str]) -> str | None:
    """
    Pre-check: Find any column that contains ONLY binary values (0 and 1).
    If exactly one such column exists, return its name as the outcome column.
    If multiple exist, prefer the one whose name matches outcome keywords.
    """
    binary_columns = []
    outcome_keywords = ["hired", "approved", "selected", "sanctioned", "loan", "granted", "was", "is_"]

    for col in column_names:
        try:
            unique_values = df[col].dropna().unique()
            if len(unique_values) == 2:
                unique_set = set(unique_values)
                # Accept 0/1, 0.0/1.0, or yes/no (case-insensitive)
                if unique_set == {0, 1} or unique_set == {0.0, 1.0}:
                    binary_columns.append(col)
                elif all(str(v).strip().lower() in {"yes", "no"} for v in unique_set):
                    binary_columns.append(col)
        except Exception:
            continue

    if not binary_columns:
        return None

    if len(binary_columns) == 1:
        return binary_columns[0]

    # Multiple binary columns - prefer the one matching outcome keywords
    for col in binary_columns:
        col_lower = col.lower()
        if any(kw in col_lower for kw in outcome_keywords):
            return col

    # Default to first one if no keyword match
    return binary_columns[0]


def detect_columns_layer1(column_names: list[str]) -> dict:
    """
    Layer 1: Keyword matching.
    Returns:
        matched   — {col_name: category}
        unmatched — [col_name, ...]
    """
    matched = {}
    unmatched = []

    for col in column_names:
        col_lower = col.lower().replace(" ", "_")
        found = False
        for category, keywords in COLUMN_KEYWORDS.items():
            if any(kw in col_lower for kw in keywords):
                # Outcome column: only one allowed — keep first found
                if category == "outcome" and "outcome" in matched.values():
                    continue
                matched[col] = category
                found = True
                break
        if not found:
            unmatched.append(col)

    return {"matched": matched, "unmatched": unmatched}


def detect_columns_layer2(unmatched_cols: list[str], api_key: str) -> dict:
    """
    Layer 2: Gemini API fallback for unrecognised column names.
    Returns {col_name: category_or_none}
    """
    if not unmatched_cols:
        return {}

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

    prompt = f"""Here are unrecognised column names from an Indian company's dataset: {unmatched_cols}.

For each column, tell me if it could be a proxy for caste, religion, region, or social identity in the Indian context.
Map each column to exactly one of these categories if applicable:
- "name" (if it could contain personal names)
- "location" (if it relates to geographic location/area)
- "education" (if it relates to educational background)
- "outcome" (if it represents a decision or result)
- "performance" (if it measures scores, ratings, or merit)
- "regional" (if it indicates regional/linguistic identity)
- "occupation" (if it indicates profession or job type)
- "neutral" (if it has no proxy value for social identity)

Return ONLY a valid JSON object with column name as key and category as value.
Example: {{"emp_district_code": "location", "monthly_income": "neutral", "institution_tier": "education"}}"""

    try:
        response = model.generate_content(prompt)
        text = response.text.strip()
        # Clean markdown code blocks if present
        if text.startswith("```"):
            text = text.split("```")[1]
            if text.startswith("json"):
                text = text[4:]
        result = json.loads(text.strip())

        return {k: v for k, v in result.items() if v != "neutral"}
    except Exception as e:
        print(f"[Layer 2] Gemini fallback error: {e}")
        return {}


def build_column_map(column_names: list[str], api_key: str, df: pd.DataFrame = None) -> dict:
    """
    Step 1: Binary pre-check for outcome column.
    Step 2: Layer 1 keyword matching (excluding outcome if already set).
    Step 3: Layer 2 Gemini fallback (excluding outcome if already set).
    Returns:
        column_map  — {col_name: {category, proxy_description}}
        outcome_col — str or None
        has_name    — bool
        has_location — bool
        has_education — bool
    """
    matched = {}
    outcome_col = None
    binary_columns = []
    outcome_keywords_priority = [
        "approved", "hired", "selected", "sanctioned", "granted", "result", "outcome", "decision"
    ]
    # Step 1: Binary pre-check
    if df is not None:
        for col in column_names:
            try:
                unique = set(df[col].dropna().unique())
                if not unique:
                    continue
                if unique.issubset({0, 1}) or unique.issubset({0.0, 1.0}):
                    binary_columns.append(col)
                elif all(str(v).strip().lower() in {"yes", "no", "true", "false", "1", "0"} for v in unique):
                    binary_columns.append(col)
            except Exception:
                continue
        if binary_columns:
            if len(binary_columns) == 1:
                outcome_col = binary_columns[0]
            else:
                # Priority keyword match
                found = None
                for kw in outcome_keywords_priority:
                    for col in binary_columns:
                        if kw in col.lower():
                            found = col
                            break
                    if found:
                        break
                outcome_col = found if found else binary_columns[-1]
            matched[outcome_col] = "outcome"
    # Step 2: Layer 1 keyword matching (skip outcome if already set)
    layer1_cols = [col for col in column_names if col != outcome_col]
    for col in layer1_cols:
        col_lower = col.lower().replace(" ", "_")
        found = False
        for category, keywords in COLUMN_KEYWORDS.items():
            if category == "outcome":
                continue  # skip outcome category in Layer 1
            if any(kw in col_lower for kw in keywords):
                matched[col] = category
                found = True
                break
        if not found:
            continue
    # Step 3: Layer 2 Gemini fallback (skip outcome if already set)
    unmatched = [col for col in column_names if col not in matched]
    layer2 = detect_columns_layer2(unmatched, api_key)
    for col, category in layer2.items():
        if category == "outcome":
            continue  # skip outcome category in Gemini fallback
        matched[col] = category
    # Build column_map
    column_map = {}
    for col, cat in matched.items():
        column_map[col] = {
            "category": cat,
            "proxy_description": CATEGORY_PROXY_DESCRIPTION.get(cat, "Unknown"),
        }
    # Find outcome_col if not set
    if not outcome_col:
        for col, info in column_map.items():
            if info["category"] == "outcome":
                outcome_col = col
                break
    return {
        "column_map": column_map,
        "outcome_col": outcome_col,
        "has_name": any(v["category"] == "name" for v in column_map.values()),
        "has_location": any(v["category"] == "location" for v in column_map.values()),
        "has_education": any(v["category"] == "education" for v in column_map.values()),
    }
