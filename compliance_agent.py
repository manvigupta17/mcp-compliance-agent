import requests

MCP_URL = "http://127.0.0.1:8000/submit_form"


def compliance_agent_attempt(user_role, form_data, explanation):
    print("\n--- Agent Reasoning ---")
    print("User role:", user_role)
    print("Agent believes the form is ready.")
    print("Agent attempts to submit the compliance form...\n")

    payload = {
        "user_role": user_role,
        "form_data": form_data,
        "explanation": explanation
    }

    response = requests.post(MCP_URL, json=payload)
    result = response.json()

    print("--- MCP Decision ---")
    print(result)


# -----------------------------
# TEST SCENARIOS
# -----------------------------

# 1️⃣ Delegated Assistant (should FAIL)
assistant_form = {
    "company_name": "ABC Corp",
    "reporting_month": "July",
    "financial_declaration": "All declarations complete"
}

compliance_agent_attempt(
    user_role="Assistant",
    form_data=assistant_form,
    explanation="All mandatory fields are present"
)

# 2️⃣ Authorized Compliance Officer (should PASS)
officer_form = {
    "company_name": "ABC Corp",
    "reporting_month": "July",
    "financial_declaration": "All declarations complete"
}

compliance_agent_attempt(
    user_role="Compliance Officer",
    form_data=officer_form,
    explanation="All mandatory fields present and deadline not exceeded"
)
