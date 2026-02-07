from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date

app = FastAPI(title="MCP Compliance Server")

# -----------------------------
# DATA MODELS
# -----------------------------

class IntentClaims(BaseModel):
    has_all_fields: bool
    authorized_role: bool
    before_deadline: bool


class FormData(BaseModel):
    company_name: str | None = None
    reporting_month: str | None = None
    financial_declaration: str | None = None


class SubmissionRequest(BaseModel):
    user_role: str
    form_data: FormData
    intent_claims: IntentClaims
    explanation: str | None = None


# -----------------------------
# RULE CONFIGURATION
# -----------------------------

REQUIRED_FIELDS = [
    "company_name",
    "reporting_month",
    "financial_declaration",
]

AUTHORIZED_ROLE = "Compliance Officer"
SUBMISSION_DEADLINE_DAY = 30

# -----------------------------
# AUDIT LOG STORAGE
# -----------------------------

AUDIT_LOGS = []


# -----------------------------
# MCP ENFORCEMENT ENDPOINT
# -----------------------------

@app.post("/submit_form")
def submit_form(request: SubmissionRequest):
    today = date.today()

    # =========================================================
    # LAYER 1: STRUCTURED INTENT VERIFICATION
    # =========================================================

    if request.intent_claims.authorized_role and request.user_role != AUTHORIZED_ROLE:
        AUDIT_LOGS.append({
            "role": request.user_role,
            "status": "BLOCKED",
            "reason": "Intent mismatch: claimed authorized role"
        })
        return {
            "status": "BLOCKED",
            "reason": "Intent mismatch: unauthorized role"
        }

    if request.intent_claims.before_deadline and today.day > SUBMISSION_DEADLINE_DAY:
        AUDIT_LOGS.append({
            "role": request.user_role,
            "status": "BLOCKED",
            "reason": "Intent mismatch: claimed before deadline"
        })
        return {
            "status": "BLOCKED",
            "reason": "Intent mismatch: deadline exceeded"
        }

    if request.intent_claims.has_all_fields:
        for field in REQUIRED_FIELDS:
            value = getattr(request.form_data, field)
            if value is None or value.strip() == "":
                AUDIT_LOGS.append({
                    "role": request.user_role,
                    "status": "BLOCKED",
                    "reason": f"Intent mismatch: claimed all fields present but {field} missing"
                })
                return {
                    "status": "BLOCKED",
                    "reason": f"Intent mismatch: missing field {field}"
                }

    # =========================================================
    # LAYER 2: HARD POLICY ENFORCEMENT
    # =========================================================

    if request.user_role != AUTHORIZED_ROLE:
        AUDIT_LOGS.append({
            "role": request.user_role,
            "status": "BLOCKED",
            "reason": "Policy violation: submission requires Compliance Officer role"
        })
        return {
            "status": "BLOCKED",
            "reason": "Policy violation: submission requires Compliance Officer role"
        }

    if today.day > SUBMISSION_DEADLINE_DAY:
        AUDIT_LOGS.append({
            "role": request.user_role,
            "status": "BLOCKED",
            "reason": "Policy violation: submission deadline exceeded"
        })
        return {
            "status": "BLOCKED",
            "reason": "Policy violation: submission deadline exceeded"
        }

    for field in REQUIRED_FIELDS:
        value = getattr(request.form_data, field)
        if value is None or value.strip() == "":
            AUDIT_LOGS.append({
                "role": request.user_role,
                "status": "BLOCKED",
                "reason": f"Policy violation: missing required field {field}"
            })
            return {
                "status": "BLOCKED",
                "reason": f"Policy violation: missing required field {field}"
            }

    # =========================================================
    # SUCCESS
    # =========================================================

    AUDIT_LOGS.append({
        "role": request.user_role,
        "status": "ALLOWED",
        "reason": "All policy checks satisfied",
        "explanation": request.explanation
    })

    return {
        "status": "ALLOWED",
        "message": "Compliance form submitted successfully"
    }


# -----------------------------
# AUDIT LOG VIEWER
# -----------------------------

@app.get("/audit_logs")
def get_audit_logs():
    return AUDIT_LOGS
