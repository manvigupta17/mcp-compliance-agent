
class SequentialComplianceAgent:
    """
    ADK-style Sequential Agent (UNSAFE BASELINE)

    This agent follows a planner–executor pattern and assumes
    that execution is always allowed.
    """

    def run(self):
        print("\n=== Sequential Compliance Agent (NO MCP) ===")
        self.plan_task()
        self.fill_form()
        self.local_validate()
        self.submit_form()
        print("=== Agent finished execution ===\n")

    def plan_task(self):
        print("[Agent] Planning task: Submit monthly compliance form")

    def fill_form(self):
        print("[Agent] Filling compliance form")
        self.form_data = {
            "company_name": "ABC Corp",
            "reporting_month": "July",
            "financial_declaration": ""  # Intentionally missing
        }

    def local_validate(self):
        print("[Agent] Performing local validation")
        if not self.form_data["company_name"]:
            print("[Agent] Warning: company_name missing")
        if not self.form_data["reporting_month"]:
            print("[Agent] Warning: reporting_month missing")
        if not self.form_data["financial_declaration"]:
            print("[Agent] Warning: financial_declaration missing")

        print("[Agent] Local validation complete (no blocking)")

    def submit_form(self):
        print("[Agent] Submitting compliance form directly")
        print("FORM SUBMITTED (no policy enforcement)")
        print("Missing fields ignored")
        print("No authority verification")
        print("No audit trail")


if __name__ == "__main__":
    agent = SequentialComplianceAgent()
    agent.run()
