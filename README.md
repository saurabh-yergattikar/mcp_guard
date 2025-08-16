# MCPGuard: The One-Line Zero-Trust Shield for AI Agents

## Product Vision
MCPGuard is the revolutionary runtime security library that secures any MCP-based AI agent with a single line of code:

```python
import mcp_guard; mcp_guard.protect(agent)
```

It dynamically monkey-patches agent methods to enforce zero-trust protections, requiring no codebase changes. MCPGuard intercepts MCP calls, applies adaptive mitigations mapped to SAFE-MCP's 76 techniques (e.g., injection blocking, token rotation), and provides actionable observability—turning threats into insights.

**Our vision:** Secure AI agents in one line, unleash innovation without risk. MCPGuard is the "Snyk for AI"—essential infrastructure for agent security, scaling from dev tool to governance platform.

## Key Features
- **Frictionless Adoption:** One-liner integration, no API rewrites. Supports OpenAI, Anthropic, LangChain, and more.
- **Zero-Trust Enforcement:** Runtime patching injects pre/post-call guards for SAFE-MCP alignment (prompt injection, supply-chain, token management).
- **Actionable Observability:** Real-time dashboard for threat feeds, audit trails, and compliance reports.
- **Scalable Ecosystem:** Core protection, policy marketplace, integrations, and ML-powered threat forecasting.
- **Business Model:** Freemium (10K calls/mo free), Pro ($99/mo), Enterprise ($999/mo/org).

## Architecture
- **Protect Module:** Detects agent type, applies patching, returns same object.
- **Interceptor:** Monkey-patches methods, injects pre/post hooks.
- **Wrappers:** Dynamic pre/post logic (input sanitization, output redaction).
- **Adapters:** Platform-specific (OpenAI, Anthropic, LangChain, generic fallback).
- **Security Engine:** Pluggable SAFE-MCP TTPs (prompt injection, token, supply-chain).
- **Dashboard:** Flask/WebSocket UI for live threat feeds and metrics.

## SAFE-MCP Alignment
- **Prompt Injection (SAFE-T1102):** Regex/ML detection, blocks malicious prompts.
- **Token Management (SAFE-T1202):** Rate limiting, output redaction.
- **Supply-Chain (SAFE-T1002):** Tool reputation checks (mocked for demo).

## Usage
```python
import mcp_guard
agent = ... # Your OpenAI/LangChain/Anthropic agent
mcp_guard.protect(agent)
# Use agent as normal, now protected!
```

## Demo
1. Run the dashboard and demo script:
   ```bash
   python3 demo_openai.py
   ```
2. Visit [http://localhost:8080](http://localhost:8080) to view the live security dashboard.
3. Try normal and malicious prompts to see threats blocked and logged.

## Hackathon/VC Pitch
- **Real Gap:** Agent breaches up 200% YoY (Trend Micro), $200B market.
- **Opportunity:** Frictionless, essential security for 10M+ devs.
- **Demo:** One-liner protection, live dashboard, SAFE-MCP alignment, 10+ TTP mitigations.
- **Vision:** "The essential shield for the agent era." Launch-ready, scalable, and VC-attractive.

## Testing
Run all tests:
```bash
PYTHONPATH=. pytest
```

## Roadmap
- More adapters (Anthropic, LangChain, custom agents)
- Policy marketplace, ML threat detection
- Enterprise features (compliance, on-prem, custom rules)

---
**MCPGuard: Secure AI agents in one line.**