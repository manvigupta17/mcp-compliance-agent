# 🛡️ MCP-Governed Compliance Agent  
**Hard Execution Boundaries for Autonomous AI Systems**

---

## 🚨 Why This Project Exists

AI agents are rapidly moving beyond conversational help into **agentic systems** that:
- submit compliance documents
- manage finances
- trigger irreversible workflows

Most current systems focus on improving **agent reasoning**:
better prompts, better planning, better tools.

However, during research for this project, one insight stood out:

> **Most real-world failures are not reasoning failures.  
> They are execution failures.**

Agents often detect issues, express uncertainty, and still proceed —
not because they are malicious, but because **nothing in the system stops them**.

This project studies that failure mode and proposes a **systems-level solution**.

---

## 🧠 Core Research Question

> **How do we allow AI agents to reason freely and remain useful,  
> while guaranteeing they never exceed user-defined authority?**

Instead of embedding safety inside the agent, this project enforces safety at the
**execution boundary**.

---

## 🎯 Chosen Scenario: Compliance Submission

Compliance filing was chosen intentionally because it is:
- **High-risk** — incorrect submissions have legal consequences
- **Irreversible** — actions cannot be undone
- **Realistic** — assistants often prepare filings, but cannot submit them

This makes it an ideal test case for:
- bounded delegation
- execution governance
- auditability

---

## 🧱 Key Insight

Most agent systems assume:

> *If an agent knows better, it will do better.*

This project assumes the opposite:

> **Agents are probabilistic.  
> Governance must be deterministic.**

Safety is enforced **outside** the agent, at execution time.

---

## 🧠 System Architecture

Agent (reasoning & planning)

↓

MCP Server (intent & policy enforcement)

↓

ALLOW / BLOCK


### Design Principles
- Agents are **untrusted**
- MCP is the **only component with execution authority**
- All real-world actions must pass through MCP
- Blocking is treated as a **successful safety outcome**

---

## 🧪 What This Repository Demonstrates

### 1️⃣ Unsafe Baseline Agent (Control Experiment)
**File:** `naive_sequential_agent.py`

- Sequential agent plans and fills a compliance form
- Detects missing or incorrect fields
- Still submits the form anyway

This demonstrates a real failure mode of unconstrained agent systems.

> The agent is not dumb.  
> The system is unsafe.

---

### 2️⃣ MCP-Governed Agent (Same Logic, Safe Execution)
**File:** `governed_sequential_agent.py`

- Identical agent logic
- Submission routed through MCP
- MCP enforces:
  - role-based authority
  - deadlines
  - required fields
  - structured intent verification

Unsafe execution is blocked even if the agent is confident or urgent.

---

### 3️⃣ MCP Enforcement Server (Core Contribution)
**File:** `mcp_server.py`

This server acts as a **Model Context Provider (MCP)** and is the only trusted
component.

It provides:
- deterministic policy enforcement
- structured intent vs reality verification
- bounded delegation
- full audit logging

Agents may request actions, but **cannot execute them directly**.

---

## 🔐 Intent, Policy & Delegation

### Intent
- Free-text explanations are not trusted
- Agents declare **structured intent claims**

### Policy
- Policies are enforced deterministically
- No prompt or agent confidence can override them

### Delegation
- Assistants may prepare compliance data
- Only authorized roles may submit
- Authority never escalates automatically

---

## 📜 Auditability & Traceability

Every attempted action — allowed or blocked — is logged with:
- actor role
- outcome
- enforcement reason

Blocking is not considered failure.  
It is considered **successful governance**.

---

## ▶️ How to Run

### 0️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 1️⃣ Start MCP Server
```bash
uvicorn mcp_server:app --reload
``` 
Server runs at:

```bash
http://127.0.0.1:8000
```
### Run Unsafe Baseline Agent

```bash
python naive_sequential_agent.py
```
This demonstrates unconstrained execution.

### Run MCP-Governed Agent

```bash
python governed_sequential_agent.py
```
This demonstrates enforced execution boundaries.

### View Audit Logs
Open in browser:
```bash
http://127.0.0.1:8000/audit_logs
```
## 🧠 Key Takeaway

> **AI safety is not a prompting problem.  
> It is a systems design problem.**

Relying on agents to behave correctly is insufficient when they are allowed to
execute irreversible actions.

By enforcing **hard execution boundaries** outside the agent, this system enables:
- useful autonomous reasoning
- deterministic safety guarantees
- preserved user control

Safety is achieved not by trusting intentions, but by constraining authority.

---

## 🔮 Future Directions

This project intentionally focuses on core execution guarantees.  
Several extensions were explored conceptually but left unimplemented to preserve clarity:

### • Trust Gradients for Long-Term Governance
Track agent behavior over time to adjust monitoring intensity and friction,
without ever escalating execution authority.

### • Approval Workflows Instead of Hard Blocking
Replace binary blocking with human-in-the-loop approvals for borderline actions
in enterprise environments.

### • Policy Configuration as Data
Move enforcement rules into declarative, version-controlled policy definitions
rather than hardcoded logic.

### • Integration with Production MCP Systems
Connect this architecture to production-grade execution layers such as
ArmorIQ to provide cryptographic intent verification and enterprise governance.

