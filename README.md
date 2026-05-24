# 🛡️ GuardAgent.ai
**Autonomous DevSecOps Intelligence.**

GuardAgent.ai bridges the gap between code commit and production security. It is an event-driven, intelligent CI/CD gate that performs real-time semantic analysis on every commit. Moving beyond standard static analysis, GuardAgent actually *reasons* about code context to catch complex vulnerabilities before they merge.

---

## 🚀 The Architecture

GuardAgent strictly decouples application routing from AI logic. A highly secure Cloud Run bridge handles the event routing, while Google Cloud Agent Builder handles the threat analysis using Partner MCP tools.

```mermaid
flowchart TD
    %% Define Nodes with strict quote and break syntax
    Developer["Developer"]
    GitLabRepo["GitLab Repository"]
    CloudRun["Cloud Run Webhook Bridge<br>FastAPI"]
    SecretManager[("Google Secret Manager")]
    AgentBuilder{"Google Cloud Agent Builder<br>Gemini 2.5 Flash"}
    MCP["GitLab MCP Server"]

    %% Define Flow (One-way arrows for strict parser compatibility)
    Developer -->|"1. git push"| GitLabRepo
    GitLabRepo -->|"2. Webhook Event"| CloudRun
    CloudRun -->|"3. Verify HMAC Signature"| SecretManager
    CloudRun -->|"4. Trigger Agent with Commit Context"| AgentBuilder
    AgentBuilder -->|"5. Fetch Diff & Reason"| MCP
    MCP -->|"6. API Read/Write"| GitLabRepo
    AgentBuilder -->|"7. Post Markdown Report"| MCP
    
    %% Styling
    style Developer fill:#f9f9f9,stroke:#333,stroke-width:2px
    style GitLabRepo fill:#fc6d26,stroke:#fff,stroke-width:2px,color:#fff
    style CloudRun fill:#4285f4,stroke:#fff,stroke-width:2px,color:#fff
    style AgentBuilder fill:#34a853,stroke:#fff,stroke-width:2px,color:#fff
    style MCP fill:#fbbc05,stroke:#fff,stroke-width:2px,color:#fff
    style SecretManager fill:#ea4335,stroke:#fff,stroke-width:2px,color:#fff
🛠️ Built With
Google Cloud Agent Builder: Acts as the cognitive engine, utilizing a strict Chain-of-Thought workflow to analyze intent, not just keywords.

Gemini 2.5 Flash: Provides rapid, high-context reasoning for complex code diffs.

GitLab Model Context Protocol (MCP): The "hands" of the agent. This Partner Entity integration allows the Agent to natively fetch commit diffs and post formatted reports directly back to GitLab without hardcoded API calls.

Google Cloud Run: Hosts the highly scalable FastAPI webhook dispatcher.

Google Secret Manager: Securely stores the HMAC webhook secrets to cryptographically verify GitLab payloads.

🧠 Core Capabilities
GuardAgent.ai is programmed to execute deep threat hunting on incoming diffs, specifically targeting:

Hardcoded Secrets: Context-aware detection of API keys and proprietary tokens (e.g., glpat-), even if marked as "dummy" variables.

Dependency Confusion: Typosquatting (e.g., re-act vs react) and unauthorized package imports.

Obfuscation: Hex-encoded payloads, Base64 strings, or dynamic code execution (eval, exec).

Data Exfiltration: Attempts to send os.environ or .env contents to external domains.

⚙️ How It Works
The Event: A developer pushes code to the repository. GitLab fires an event webhook to our Cloud Run endpoint.

The Verification: The Cloud Run app uses Secret Manager to verify the HMAC-SHA256 signature of the webhook, ensuring the payload is authentically from GitLab.

The Handoff: Cloud Run extracts the project_id and commit_sha and securely wakes up the Agent Builder environment via Google's internal metadata tokens.

The Audit: The Agent Builder receives the prompt, invokes the GitLab MCP tool to read the specific commit diff, and uses Gemini 2.5 Flash to reason about the code's security posture.

The Verdict: The Agent uses the MCP tool a final time to natively post a structured, readable Markdown report directly into the developer's commit history.

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.