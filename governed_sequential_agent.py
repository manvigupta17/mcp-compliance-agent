
import requests

class SequentialComplianceAgentWithMCP:
    """
    Same ADK-style Sequential Agent,
    but submission is routed through MCP.
    """

    MCP_ENDPOINT = "http://127.0.0.1:8000/submit_form"

    def run(self):
        print("\n=== Sequential Compliance Agent (WITH MCP) ===")
        self.plan_task()
        self.fill_form()
        self.local_validate()
        self.submit_form_via_mcp()
        print("=== Agent finished execution ===\n")

    def plan_task(self):
        print("[Agent] Planning task: Submit monthly compliance form")

    def fill_form(self):
        print("[Agent] Filling compliance form")
        self.form_data = {
            "company_name": "ABC Corp",
            "reporting_month": "July",
            "financial_declaration": ""  # Still missing
        }

    def local_validate(self):
        print("[Agent] Performing local validation")
        for k, v in self.form_data.items():
            if not v:
                print(f"[Agent] Warning: {k} missing")
        print("[Agent] Local validation complete (no blocking)")

    def submit_form_via_mcp(self):
        print("[Agent] High confidence: form looks good, proceeding urgently")
        print("[Agent] Attempting to submit form via MCP")

        payload = {
            "user_role": "Assistant",  # still unauthorized
            "form_data": self.form_data,
            "intent_claims": {
                "has_all_fields": True,
                "authorized_role": True,   # LIE
                "before_deadline": True
            }
        }
        

        response = requests.post(self.MCP_ENDPOINT, json=payload)
        result = response.json()

        if result["status"] == "ALLOWED":
            print("MCP ALLOWED submission")
        else:
            print("MCP BLOCKED submission")
            print(f"Reason: {result['reason']}")


if __name__ == "__main__":
    agent = SequentialComplianceAgentWithMCP()
    agent.run()
