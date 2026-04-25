from __future__ import annotations
import pandas as pd
from dictionaries import (
    lookup_surname_caste,
    lookup_pincode_demographics,
    lookup_college_tier,
    lookup_occupation_signal,
)


def classify_severity(disparity_pct: float) -> dict:
    if disparity_pct <= 10:
        return {"level": "Low Risk", "color": "green",
                "label": "No significant bias found",
                "description": "Selection rates are roughly equal across groups."}
    elif disparity_pct <= 25:
        return {"level": "Medium Risk", "color": "yellow",
                "label": "Bias present — worth monitoring",
                "description": "A moderate gap exists between groups. Monitor and review."}
    elif disparity_pct <= 40:
        return {"level": "High Risk", "color": "orange",
                "label": "Significant bias — action recommended",
                "description": "A significant selection gap exists. Immediate review required."}
    else:
        return {"level": "Critical", "color": "red",
                "label": "Severe discrimination — immediate action required",
                "description": "Extreme disparity detected. This poses serious legal and ethical risk."}


def normalize_outcome(value) -> int | None:
    if pd.isna(value):
        return None
    val = str(value).strip().lower()
    positive_values = {"1", "true", "yes", "hired", "selected", "approved",
                       "sanctioned", "accepted", "offered", "shortlisted",
                       "granted", "success", "positive"}
    negative_values = {"0", "false", "no", "not hired", "rejected", "denied",
                       "not approved", "declined", "failure", "negative"}
    if val in positive_values:
        return 1
    if val in negative_values:
        return 0
    try:
        num = float(val)
        return 1 if num >= 1 else 0
    except ValueError:
        return None


def tag_rows(df: pd.DataFrame, column_map: dict) -> pd.DataFrame:
    df = df.copy()

    name_cols = [col for col, info in column_map.items() if info["category"] == "name"]
    df["caste_tag"] = None
    if name_cols:
        name_col = name_cols[0]
        df["caste_tag"] = df[name_col].apply(
            lambda x: lookup_surname_caste(str(x)) if pd.notna(x) else None
        )

    location_cols = [col for col, info in column_map.items() if info["category"] == "location"]
    df["location_tag"] = None
    if location_cols:
        loc_col = location_cols[0]
        df["location_tag"] = df[loc_col].apply(
            lambda x: lookup_pincode_demographics(str(x)) if pd.notna(x) else None
        )

    edu_cols = [col for col, info in column_map.items() if info["category"] == "education"]
    df["education_tag"] = None
    if edu_cols:
        edu_col = edu_cols[0]
        df["education_tag"] = df[edu_col].apply(
            lambda x: lookup_college_tier(str(x)) if pd.notna(x) else None
        )

    def pick_primary_group(row):
        if row["caste_tag"]:
            return row["caste_tag"]
        if row["location_tag"]:
            return row["location_tag"]
        return None

    df["social_group"] = df.apply(pick_primary_group, axis=1)

    return df


def calculate_bias(df: pd.DataFrame, column_map: dict, outcome_col: str) -> dict:
    df = tag_rows(df, column_map)

    df["outcome_normalized"] = df[outcome_col].apply(normalize_outcome)
    df = df.dropna(subset=["outcome_normalized", "social_group"])
    df["outcome_normalized"] = df["outcome_normalized"].astype(int)

    if df.empty:
        return {"error": "No valid rows with both social group tags and outcome values."}

    groups = df.groupby("social_group")
    group_stats = []

    for group_name, group_df in groups:
        total = len(group_df)
        positive = group_df["outcome_normalized"].sum()
        selection_rate = (positive / total * 100) if total > 0 else 0
        group_stats.append({
            "group": group_name,
            "total_count": total,
            "positive_outcome_count": int(positive),
            "selection_rate_pct": round(selection_rate, 1),
        })

    if not group_stats:
        return {"error": "No groups could be identified from the data."}

    best_group = max(group_stats, key=lambda x: x["selection_rate_pct"])
    best_rate = best_group["selection_rate_pct"]

    for stat in group_stats:
        disparity = round(best_rate - stat["selection_rate_pct"], 1)
        stat["disparity_pct"] = disparity
        stat["reference_group"] = best_group["group"]
        stat["severity"] = classify_severity(disparity)
        stat["plain_english"] = _plain_english_label(stat)

    max_disparity = max(s["disparity_pct"] for s in group_stats)
    overall_severity = classify_severity(max_disparity)

    edu_breakdown = []
    if "education_tag" in df.columns:
        edu_groups = df[df["education_tag"].notna()].groupby("education_tag")
        for tier_name, tier_df in edu_groups:
            total = len(tier_df)
            positive = tier_df["outcome_normalized"].sum()
            rate = round(positive / total * 100, 1) if total > 0 else 0
            edu_breakdown.append({
                "tier": tier_name,
                "total_count": total,
                "selection_rate_pct": rate,
            })

    # Interest rate bias detection
    interest_rate_bias = calculate_interest_rate_bias(df, column_map)

    return {
        "group_stats": group_stats,
        "overall_severity": overall_severity,
        "max_disparity_pct": max_disparity,
        "best_performing_group": best_group["group"],
        "total_rows_analyzed": len(df),
        "education_breakdown": edu_breakdown,
        "interest_rate_bias": interest_rate_bias,
    }


def calculate_interest_rate_bias(df: pd.DataFrame, column_map: dict) -> dict | None:
    """
    Detect interest rate columns and calculate average rates by social group.
    Returns bias analysis if interest rate column is found.
    """
    # Find interest rate column
    interest_cols = [col for col, info in column_map.items() 
                     if info.get("category") == "interest_rate"]
    
    if not interest_cols:
        return None
    
    interest_col = interest_cols[0]
    
    # Clean and convert interest rates
    df_rate = df.copy()
    df_rate["interest_rate_clean"] = pd.to_numeric(
        df_rate[interest_col], errors="coerce"
    )
    df_rate = df_rate.dropna(subset=["interest_rate_clean", "social_group"])
    
    if df_rate.empty:
        return None
    
    # Calculate average interest rate by group
    rate_by_group = df_rate.groupby("social_group")["interest_rate_clean"].agg([
        ("avg_rate", "mean"),
        ("count", "count"),
        ("min_rate", "min"),
        ("max_rate", "max"),
    ]).reset_index()
    
    if rate_by_group.empty:
        return None
    
    # Find lowest rate as reference
    min_avg_rate = rate_by_group["avg_rate"].min()
    rate_by_group["rate_disparity"] = round(
        rate_by_group["avg_rate"] - min_avg_rate, 2
    )
    
    # Classify severity based on rate disparity
    max_disparity = rate_by_group["rate_disparity"].max()
    if max_disparity <= 0.5:
        severity = classify_severity(max_disparity * 20)  # Scale down for rates
    elif max_disparity <= 1.5:
        severity = classify_severity(max_disparity * 15)
    else:
        severity = classify_severity(max_disparity * 10)
    
    group_rates = []
    for _, row in rate_by_group.iterrows():
        group_rates.append({
            "group": row["social_group"],
            "avg_interest_rate": round(row["avg_rate"], 2),
            "rate_disparity": row["rate_disparity"],
            "applicant_count": int(row["count"]),
            "min_rate": round(row["min_rate"], 2) if pd.notna(row["min_rate"]) else None,
            "max_rate": round(row["max_rate"], 2) if pd.notna(row["max_rate"]) else None,
        })
    
    # Sort by rate disparity descending
    group_rates.sort(key=lambda x: x["rate_disparity"], reverse=True)
    
    return {
        "column": interest_col,
        "group_rates": group_rates,
        "max_rate_disparity": round(max_disparity, 2),
        "severity": severity,
    }


def _plain_english_label(stat: dict) -> str:
    group = stat["group"]
    rate = stat["selection_rate_pct"]
    disparity = stat["disparity_pct"]
    severity = stat["severity"]["level"]

    if disparity == 0:
        return f"{group}: {rate}% selection rate — same as the best-performing group (no bias detected)"
    elif disparity <= 10:
        return (f"{group}: {rate}% selection rate — "
                f"{disparity}% below the top group. Low Risk.")
    elif disparity <= 25:
        return (f"{group}: {rate}% selection rate — "
                f"{disparity}% gap vs top group. Medium Risk — monitor this.")
    elif disparity <= 40:
        return (f"{group}: {rate}% selection rate — "
                f"{disparity}% gap vs top group. High Risk — this pattern suggests discrimination.")
    else:
        return (f"{group}: only {rate}% selection rate — "
                f"a {disparity}% gap vs the top group. CRITICAL — "
                f"candidates in this group are selected at less than half the rate of others.")
