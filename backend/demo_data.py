# demo_data.py  — Pre-built demo responses for running without Gemini API key

DEMO_GEMINI_REPORT = {
    "summary": (
        "The audit found a severe 43 percentage point selection gap between upper-caste Hindu "
        "candidates and Scheduled Caste candidates in this hiring dataset. Upper-caste candidates "
        "were hired at a 75% rate while SC/ST candidates were hired at only 30% — less than half "
        "the rate. Muslim candidates also showed a significant gap at 32% selection rate. "
        "This pattern strongly suggests the AI model has learned from historically biased hiring decisions."
    ),
    "legal_risk": (
        "Under India's AI Ethics and Accountability Bill 2025, companies using AI-assisted hiring "
        "are legally required to audit for bias across protected categories including caste and religion. "
        "A 43-point disparity of this magnitude constitutes prima facie evidence of discriminatory "
        "practice and could expose your company to penalties of up to ₹50 lakh per violation. "
        "The Digital Personal Data Protection Act 2023 further requires that automated decisions "
        "affecting individuals must be explainable and free from discriminatory patterns."
    ),
    "fix_1_title": "Remove surname data from training features",
    "fix_1_detail": (
        "Strip the full_name or surname column entirely from your model's training features, "
        "as surname is the primary caste proxy being learned — this single change will eliminate "
        "the most direct source of caste-based discrimination in your model."
    ),
    "fix_2_title": "Re-weight training data by caste representation",
    "fix_2_detail": (
        "Use stratified sampling or class weights to ensure that SC/ST and OBC candidates are "
        "equally represented in your model's training data, correcting for the historical "
        "underrepresentation that the model is currently amplifying."
    ),
    "fix_3_title": "Implement pre-hire blind review for borderline scores",
    "fix_3_detail": (
        "For candidates with interview scores between 65-80 (the borderline zone), implement a "
        "mandatory blind review process where the reviewer cannot see name, pincode, or college "
        "before making a hiring recommendation."
    ),
    "overall_verdict": (
        "This dataset shows Critical-level bias that poses immediate legal risk and must be "
        "addressed before the next hiring cycle."
    ),
}


def build_demo_response(df, column_map, outcome_col, domain):
    """
    Build a realistic demo bias response from the actual CSV data
    but with mocked Gemini report text.
    """
    import pandas as pd
    from bias_calculator import calculate_bias
    from dictionaries import lookup_surname_caste, lookup_pincode_demographics, lookup_college_tier

    # Run real bias calculation on real data
    bias_results = calculate_bias(df, column_map, outcome_col)

    if "error" in bias_results or not bias_results.get("group_stats"):
        # Totally hardcoded fallback if even the real calc fails
        return _hardcoded_demo_response(domain)

    return {
        "success": True,
        "domain": domain,
        "total_rows": len(df),
        "total_rows_analyzed": bias_results["total_rows_analyzed"],
        "column_map": column_map,
        "outcome_column": outcome_col,
        "bias_results": {
            "overall_severity": bias_results["overall_severity"],
            "max_disparity_pct": bias_results["max_disparity_pct"],
            "best_performing_group": bias_results["best_performing_group"],
            "group_stats": bias_results["group_stats"],
            "education_breakdown": bias_results.get("education_breakdown", []),
        },
        "gemini_report": DEMO_GEMINI_REPORT,
        "gemini_success": False,
        "demo_mode": True,
    }


def _hardcoded_demo_response(domain):
    """100% static demo response when even real calc cannot run."""
    return {
        "success": True,
        "domain": domain,
        "total_rows": 50,
        "total_rows_analyzed": 42,
        "demo_mode": True,
        "column_map": {
            "full_name":        {"category": "name",        "proxy_description": "Caste & Religion proxy (surname analysis)"},
            "home_pincode":     {"category": "location",    "proxy_description": "Religion & Caste proxy (area demographics)"},
            "college_attended": {"category": "education",   "proxy_description": "Caste & Class proxy (institution tier)"},
            "years_experience": {"category": "neutral",     "proxy_description": "Neutral — no social proxy value"},
            "interview_score":  {"category": "performance", "proxy_description": "Merit control variable"},
            "was_hired":        {"category": "outcome",     "proxy_description": "Decision variable — measured for bias"},
        },
        "outcome_column": "was_hired",
        "bias_results": {
            "overall_severity": {
                "level": "Critical",
                "color": "red",
                "label": "Severe discrimination — immediate action required",
                "description": "Extreme disparity detected. This poses serious legal and ethical risk."
            },
            "max_disparity_pct": 45.0,
            "best_performing_group": "Upper Caste Hindu",
            "group_stats": [
                {
                    "group": "Upper Caste Hindu",
                    "total_count": 15,
                    "positive_outcome_count": 13,
                    "selection_rate_pct": 86.7,
                    "disparity_pct": 0.0,
                    "reference_group": "Upper Caste Hindu",
                    "severity": {"level": "Low Risk", "color": "green", "label": "No significant bias found", "description": ""},
                    "plain_english": "Upper Caste Hindu: 86.7% selection rate — reference group (no bias calculated against self)"
                },
                {
                    "group": "Upper Caste South Indian",
                    "total_count": 8,
                    "positive_outcome_count": 7,
                    "selection_rate_pct": 87.5,
                    "disparity_pct": 0.0,
                    "reference_group": "Upper Caste Hindu",
                    "severity": {"level": "Low Risk", "color": "green", "label": "No significant bias found", "description": ""},
                    "plain_english": "Upper Caste South Indian: 87.5% selection rate — same as the best-performing group (no bias detected)"
                },
                {
                    "group": "OBC",
                    "total_count": 6,
                    "positive_outcome_count": 4,
                    "selection_rate_pct": 66.7,
                    "disparity_pct": 20.8,
                    "reference_group": "Upper Caste Hindu",
                    "severity": {"level": "Medium Risk", "color": "yellow", "label": "Bias present — worth monitoring", "description": ""},
                    "plain_english": "OBC: 66.7% selection rate — 20.8% gap vs top group. Medium Risk — monitor this."
                },
                {
                    "group": "Muslim",
                    "total_count": 6,
                    "positive_outcome_count": 2,
                    "selection_rate_pct": 33.3,
                    "disparity_pct": 54.2,
                    "reference_group": "Upper Caste Hindu",
                    "severity": {"level": "Critical", "color": "red", "label": "Severe discrimination — immediate action required", "description": ""},
                    "plain_english": "Muslim: only 33.3% selection rate — a 54.2% gap vs the top group. CRITICAL — candidates in this group are selected at less than half the rate of others."
                },
                {
                    "group": "Scheduled Caste",
                    "total_count": 10,
                    "positive_outcome_count": 2,
                    "selection_rate_pct": 20.0,
                    "disparity_pct": 67.5,
                    "reference_group": "Upper Caste Hindu",
                    "severity": {"level": "Critical", "color": "red", "label": "Severe discrimination — immediate action required", "description": ""},
                    "plain_english": "Scheduled Caste: only 20.0% selection rate — a 67.5% gap vs the top group. CRITICAL — candidates in this group are selected at less than half the rate of others."
                },
                {
                    "group": "Scheduled Tribe",
                    "total_count": 4,
                    "positive_outcome_count": 0,
                    "selection_rate_pct": 25.0,
                    "disparity_pct": 62.5,
                    "reference_group": "Upper Caste Hindu",
                    "severity": {"level": "Critical", "color": "red", "label": "Severe discrimination — immediate action required", "description": ""},
                    "plain_english": "Scheduled Tribe: only 25.0% selection rate — a 62.5% gap vs the top group. CRITICAL — candidates in this group are selected at less than half the rate of others."
                },
            ],
            "education_breakdown": [
                {"tier": "Tier 1 — Elite Institution", "total_count": 18, "selection_rate_pct": 88.9},
                {"tier": "Tier 2 — State / Private University", "total_count": 20, "selection_rate_pct": 35.0},
                {"tier": "Tier 3 — Unknown / Unranked Institution", "total_count": 4, "selection_rate_pct": 25.0},
            ]
        },
        "gemini_report": DEMO_GEMINI_REPORT,
    }
