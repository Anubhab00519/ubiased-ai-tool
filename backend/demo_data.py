# demo_data.py  — Pre-built demo responses for running without Gemini API key


def _build_dynamic_demo_report(bias_results: dict, domain: str) -> dict:
    """
    Dynamically generate a demo Gemini report based on the actual bias results.
    This ensures the text matches the real data — Low Risk gets Low Risk language,
    Critical gets Critical language.
    """
    severity = bias_results.get("overall_severity", {}).get("level", "Unknown")
    max_disp = bias_results.get("max_disparity_pct", 0)
    best_group = bias_results.get("best_performing_group", "the top-performing group")
    group_stats = bias_results.get("group_stats", [])
    domain_label = "hiring" if domain == "hiring" else "lending/credit"
    outcome_word = "hired" if domain == "hiring" else "approved"

    # Build group summary text
    worst_groups = sorted(
        [g for g in group_stats if g["disparity_pct"] > 0],
        key=lambda x: x["disparity_pct"], reverse=True
    )

    if not worst_groups:
        # Truly no disparity
        group_lines = (
            f"All social groups in this {domain_label} dataset were {outcome_word} at "
            f"exactly the same rate — 100% across the board. No disparity was detected "
            f"between any caste, religion, or regional group. This is an excellent result "
            f"and indicates the decision process is operating fairly."
        )
        legal_text = (
            f"Under India's AI Ethics and Accountability Bill 2025, companies are required "
            f"to conduct regular bias audits. This dataset shows no evidence of discriminatory "
            f"patterns, which means your current process is compliant. We recommend continuing "
            f"to run quarterly audits to ensure fairness is maintained as new data is collected."
        )
        verdict = (
            f"This dataset shows no detectable bias — all groups are being {outcome_word} "
            f"at equal rates. Your current process appears fair."
        )
        fix_1_title = "Continue regular bias audits"
        fix_1_detail = (
            "Schedule quarterly audits using this tool to catch any emerging bias early "
            "before it compounds into a systemic pattern."
        )
        fix_2_title = "Document your fairness compliance"
        fix_2_detail = (
            "Save this audit report as part of your legal compliance documentation under "
            "India's AI Ethics and Accountability Bill 2025."
        )
        fix_3_title = "Monitor new hires over time"
        fix_3_detail = (
            "Track selection outcomes over the next 6–12 months to confirm this balanced "
            "pattern continues as your dataset grows."
        )
    elif severity == "Low Risk":
        worst = worst_groups[0]
        group_lines = (
            f"The audit of this {domain_label} dataset found only a small {max_disp}% selection "
            f"rate gap between groups. The group '{best_group}' had the highest selection rate. "
            f"The group '{worst['group']}' showed the largest gap at {worst['disparity_pct']}% below the top group. "
            f"This is a low level of disparity and does not represent significant discrimination."
        )
        legal_text = (
            f"Under India's AI Ethics and Accountability Bill 2025, a {max_disp}% disparity "
            f"is below the threshold that typically triggers mandatory remediation. However, "
            f"the law still requires you to document this audit and monitor for trends. "
            f"Maintaining this record demonstrates good-faith compliance."
        )
        verdict = (
            f"This dataset shows Low Risk — a small {max_disp}% gap exists but does not "
            f"indicate systematic discrimination at this time."
        )
        fix_1_title = "Monitor and re-audit in 6 months"
        fix_1_detail = (
            f"The current {max_disp}% gap is low but should be tracked. Re-run this audit "
            f"after the next hiring/lending cycle to confirm it is not growing."
        )
        fix_2_title = "Document this result for compliance"
        fix_2_detail = (
            "Save this audit as part of your AI governance documentation to demonstrate "
            "ongoing compliance with India's AI Ethics and Accountability Bill 2025."
        )
        fix_3_title = "Review edge cases for the trailing group"
        fix_3_detail = (
            f"Manually review a sample of cases where '{worst['group']}' applicants were "
            f"not {outcome_word} to check whether the process was applied consistently."
        )
    elif severity == "Medium Risk":
        worst = worst_groups[0]
        group_lines = (
            f"The audit found a moderate {max_disp}% selection rate gap in this {domain_label} dataset. "
            f"'{best_group}' had the best outcome rate. '{worst['group']}' showed "
            f"the largest gap at {worst['disparity_pct']}% below the top group. "
            f"This level of disparity warrants investigation and monitoring."
        )
        legal_text = (
            f"A {max_disp}% disparity is in the range that India's AI Ethics and Accountability Bill 2025 "
            f"requires you to document and address. While not automatically a violation, regulators "
            f"would expect to see a corrective action plan if this pattern persists across multiple "
            f"audit cycles. Penalties of up to ₹50 lakh can apply for sustained discriminatory patterns."
        )
        verdict = (
            f"This dataset shows Medium Risk bias with a {max_disp}% gap. Action is recommended "
            f"before this pattern worsens."
        )
        fix_1_title = f"Investigate why '{worst['group']}' is underrepresented"
        fix_1_detail = (
            f"Conduct a manual review of {outcome_word} decisions for '{worst['group']}' applicants "
            f"to identify whether there is a process, scoring, or data quality issue causing the gap."
        )
        fix_2_title = "Anonymise identity-linked columns"
        fix_2_detail = (
            "Consider removing or masking name, pincode, and college columns from the decision "
            "model to prevent caste and religion proxies from influencing outcomes."
        )
        fix_3_title = "Re-audit after next data collection cycle"
        fix_3_detail = (
            f"Run this audit again after your next batch of {domain_label} decisions to check "
            f"whether the {max_disp}% gap is growing, stable, or improving."
        )
    else:
        # High Risk or Critical
        worst = worst_groups[0]
        worst2 = worst_groups[1] if len(worst_groups) > 1 else None
        group_lines = (
            f"The audit found a severe {max_disp}% selection rate gap in this {domain_label} dataset. "
            f"'{best_group}' had the highest {outcome_word} rate while '{worst['group']}' "
            f"was {outcome_word} at only {worst['selection_rate_pct']}% — a gap of {worst['disparity_pct']}%. "
        )
        if worst2:
            group_lines += (
                f"'{worst2['group']}' also showed a significant gap of {worst2['disparity_pct']}%. "
            )
        group_lines += (
            "This pattern strongly suggests the decision process has learned from historically biased data."
        )
        legal_text = (
            f"Under India's AI Ethics and Accountability Bill 2025, a {max_disp}% disparity "
            f"constitutes prima facie evidence of discriminatory practice. Companies can face "
            f"penalties of up to ₹50 lakh per violation. The Digital Personal Data Protection "
            f"Act 2023 further requires that automated decisions affecting individuals must be "
            f"explainable and free from discriminatory patterns. Immediate remediation is required."
        )
        verdict = (
            f"This dataset shows {severity} bias with a {max_disp}% gap — immediate action "
            f"is required before the next {domain_label} cycle."
        )
        fix_1_title = "Remove identity-proxy columns from the model"
        fix_1_detail = (
            f"Strip name, pincode, and college columns from your {domain_label} model's training "
            f"features immediately — these are the primary caste and religion proxies the model "
            f"is using to make discriminatory decisions."
        )
        fix_2_title = f"Re-balance data for underrepresented groups"
        fix_2_detail = (
            f"Use stratified sampling or class weights to ensure '{worst['group']}' and other "
            f"underrepresented groups appear proportionally in training data, correcting the "
            f"historical underrepresentation the model is amplifying."
        )
        fix_3_title = "Conduct a legal risk review immediately"
        fix_3_detail = (
            f"Share this audit report with your legal and compliance team immediately. "
            f"A {max_disp}% gap of this magnitude may constitute actionable discrimination "
            f"under India's existing equal opportunity and data protection laws."
        )

    return {
        "summary": group_lines,
        "legal_risk": legal_text,
        "fix_1_title": fix_1_title,
        "fix_1_detail": fix_1_detail,
        "fix_2_title": fix_2_title,
        "fix_2_detail": fix_2_detail,
        "fix_3_title": fix_3_title,
        "fix_3_detail": fix_3_detail,
        "overall_verdict": verdict,
    }


def build_demo_response(df, column_map, outcome_col, domain):
    """
    Build a realistic demo bias response from the actual CSV data
    with a dynamically generated report that matches the real results.
    """
    from bias_calculator import calculate_bias

    # Run real bias calculation on real data
    bias_results = calculate_bias(df, column_map, outcome_col)

    if "error" in bias_results or not bias_results.get("group_stats"):
        return _hardcoded_demo_response(domain)

    # Build a dynamic report based on the ACTUAL results
    dynamic_report = _build_dynamic_demo_report(bias_results, domain)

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
        "gemini_report": dynamic_report,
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
