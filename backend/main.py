from __future__ import annotations
import os
import io
import json
import pandas as pd
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from dotenv import load_dotenv

from detector import build_column_map
from bias_calculator import calculate_bias
from report_generator import generate_gemini_report
from demo_data import build_demo_response

load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env'), override=True)

app = FastAPI(
    title="UnbiasedAI — Indian Bias Detection API",
    description="Detects caste, religion, and regional bias in Indian company datasets",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
DEMO_MODE = not GEMINI_API_KEY or GEMINI_API_KEY == "your_gemini_api_key_here"


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "UnbiasedAI Backend",
        "demo_mode": DEMO_MODE,
        "gemini_ready": not DEMO_MODE,
    }


@app.post("/audit")
async def audit_dataset(
    file: UploadFile = File(...),
    domain: str = Form(default="hiring")
):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are supported.")

    contents = await file.read()
    try:
        df = pd.read_csv(io.StringIO(contents.decode("utf-8")))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Could not parse CSV: {str(e)}")

    if df.empty:
        raise HTTPException(status_code=400, detail="The uploaded CSV is empty.")

    if len(df.columns) < 2:
        raise HTTPException(status_code=400, detail="CSV must have at least 2 columns.")

    column_names = list(df.columns)
    detection_result = build_column_map(column_names, GEMINI_API_KEY, df)
    column_map = detection_result["column_map"]
    outcome_col = detection_result["outcome_col"]

    has_proxy = detection_result["has_name"] or detection_result["has_location"]
    if not outcome_col:
        return JSONResponse(
            status_code=422,
            content={
                "error": "no_outcome_column",
                "message": (
                    "We could not detect an outcome column (hired/approved/sanctioned etc.) "
                    "in your dataset. Bias calculation requires knowing who was selected."
                ),
                "column_map": column_map,
            }
        )
    if not has_proxy:
        return JSONResponse(
            status_code=422,
            content={
                "error": "insufficient_proxies",
                "message": (
                    "We could not detect enough Indian proxy indicators in your dataset to run "
                    "a full analysis. Please ensure your data includes at least one of: "
                    "applicant name, pincode or location, or institution name."
                ),
                "column_map": column_map,
            }
        )

    bias_results = calculate_bias(df, column_map, outcome_col)

    if "error" in bias_results:
        return JSONResponse(
            status_code=422,
            content={
                "error": "calculation_failed",
                "message": bias_results["error"],
                "column_map": column_map,
            }
        )

    if not bias_results.get("group_stats"):
        return JSONResponse(
            status_code=422,
            content={
                "error": "no_groups_identified",
                "message": (
                    "We found the right columns, but could not identify enough known Indian "
                    "surnames or pincodes in your data. Consider downloading our sample dataset "
                    "to see the expected data format."
                ),
                "column_map": column_map,
            }
        )

    if DEMO_MODE:
        response = build_demo_response(df, column_map, outcome_col, domain)
        return JSONResponse(content=response)

    gemini_result = generate_gemini_report(bias_results, domain, GEMINI_API_KEY)

    response = {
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
        "gemini_report": gemini_result["report"],
        "gemini_success": gemini_result["success"],
        "demo_mode": False,
    }

    return JSONResponse(content=response)


@app.get("/sample-info")
def sample_info():
    return {
        "columns": [
            "full_name", "home_pincode", "college_attended",
            "years_experience", "interview_score", "was_hired"
        ],
        "description": "Sample hiring dataset with Indian names across caste groups",
        "download_hint": "Download sample_dataset.csv from the frontend's public folder"
    }