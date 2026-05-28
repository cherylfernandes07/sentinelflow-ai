# 🛡️ SentinelFlow AI

## Trustworthy AI Agents Under Infrastructure Failure

Modern AI systems depend on fragile infrastructure.

LLM providers timeout.  
MCP servers fail.  
Retrieval systems degrade silently.  
Rate limits interrupt workflows.  
Latency spikes create “brownouts.”  

Most AI applications fail abruptly when this happens.

**SentinelFlow AI** is a resilient multi-agent orchestration platform designed to keep AI systems operational during infrastructure chaos through:

- intelligent failover
- health-aware routing
- graceful degradation
- transparent recovery UX
- real-time observability
- chaos engineering controls

Instead of crashing when systems break, SentinelFlow adapts dynamically and maintains user trust.

---

# 🚨 The Problem

Most AI demos assume perfect infrastructure conditions.

Production systems don’t work that way.

Real-world AI applications experience:
- provider outages
- degraded response quality
- intermittent failures
- malformed tool outputs
- retrieval infrastructure failures
- unstable latency patterns
- cascading orchestration failures

As AI agents become embedded into real workflows, resilience becomes just as important as intelligence.

We built SentinelFlow to explore a critical question:

> **How do we build AI systems users can trust when infrastructure inevitably fails?**

---

# 💡 The Solution

# 💡 Current Implementation

SentinelFlow AI is a resilient orchestration layer that routes AI requests across providers and recovery strategies while monitoring infrastructure health.

# 🚧 Current MVP Status

The current SentinelFlow MVP successfully demonstrates:

* end-to-end React → FastAPI communication
* AI request orchestration
* TrueFoundry gateway connectivity
* Google ADK agent execution
* provider abstraction architecture
* automatic fallback handling
* structured resilience event reporting

The system can already simulate provider failure scenarios and recover gracefully using fallback routing logic.


The current MVP includes:

* provider abstraction architecture
* FastAPI orchestration backend
* TrueFoundry gateway integration
* Google ADK agent execution
* async failover handling
* fallback provider routing
* structured resilience event reporting
* graceful degradation responses

The platform can dynamically:

* detect provider failures
* reroute requests to fallback providers
* return infrastructure status metadata
* preserve conversational continuity during outages

Rather than exposing raw provider exceptions directly to users, SentinelFlow returns structured recovery-aware responses that keep the system operational under failure conditions.


---

# 🧠 Core Resilience Features
# 🧠 Implemented Resilience Features

## ✅ Multi-Provider Failover

SentinelFlow currently supports provider failover routing between:

* TrueFoundry-hosted Gemini
* OpenAI fallback providers

The orchestration engine:

* attempts primary provider execution
* detects failures/timeouts
* reroutes automatically to fallback providers
* returns structured system health metadata

Example API response:

```json
{
  "provider": "openai",
  "fallback": true,
  "system_status": "degraded",
  "events": [
    "tfy_failed",
    "fallback_to_openai"
  ]
}
```

# 📡 Example Failover Response

```json
{
  "response": "Fallback provider response...",
  "provider": "openai",
  "fallback": true,
  "system_status": "degraded",
  "events": [
    "tfy_failed",
    "fallback_to_openai"
  ]
}
```


## ✅ Provider Abstraction Layer

Providers are implemented behind a common async interface:

* `TrueFoundryProvider`
* `OpenAIProvider`

This allows new providers to be added without modifying orchestration logic.

## ✅ TrueFoundry + Google ADK Integration

SentinelFlow integrates:

* Google ADK agents
* LiteLLM
* TrueFoundry AI Gateway

This enables centralized model routing, observability, and infrastructure abstraction.

## ✅ Structured Failure Events

The backend emits resilience events including:

* provider failures
* fallback activation
* degraded system status
* critical outage states

These events can later power observability dashboards and reliability analytics.


## 🔁 Multi-Provider Failover

If a primary provider fails:
- retry logic activates
- fallback providers are selected automatically
- conversation context is preserved

Example:

```text
OpenAI timeout
→ retry once
→ fallback to Claude
→ continue conversation seamlessly
````

---

## ⚠️ Brownout Detection

Not all failures are full outages.

Sometimes providers become:

* slow
* unstable
* intermittently unavailable

SentinelFlow continuously monitors:

* latency
* timeout frequency
* error rates
* provider instability

Traffic automatically reroutes away from degraded services.

---

## 🔄 MCP Failure Recovery

When MCP/retrieval systems fail:

* retry strategies activate
* cached semantic memory is used
* degraded retrieval mode is enabled
* users receive transparent recovery messaging

---

## 🛡️ Graceful Degradation UX

Instead of exposing raw infrastructure errors:

❌ `500 Internal Server Error`

SentinelFlow communicates system state clearly:

```text
⚠ Primary reasoning provider is experiencing elevated latency.
Switching to backup mode to maintain response continuity.
```

This preserves:

* user trust
* operational transparency
* conversational continuity

---

## 📊 Observability Dashboard

SentinelFlow includes a real-time resilience dashboard tracking:

* provider health
* latency
* retry attempts
* failover events
* degraded services
* orchestration logs
* recovery timelines

Example dashboard state:

```text
┌────────────────────────────┐
│ System Health              │
├────────────────────────────┤
│ OpenAI       ⚠ degraded    │
│ Claude       🟢 healthy    │
│ MCP Server   🔴 offline    │
│ Cache Layer  🟢 healthy    │
└────────────────────────────┘
```

---

## 🧪 Chaos Engineering Controls

SentinelFlow includes live chaos-testing controls that intentionally inject infrastructure failures.

Supported simulations:

* kill provider
* add artificial latency
* disable retrieval
* corrupt MCP responses
* simulate provider brownouts

The orchestration layer must adapt dynamically while maintaining usability.

---

# 🧭 System Architecture


```mermaid
flowchart TD

User --> ReactFrontend

ReactFrontend --> FastAPIBackend

FastAPIBackend --> FailoverEngine

FailoverEngine --> TrueFoundryGateway
FailoverEngine --> OpenAIProvider

TrueFoundryGateway --> GoogleADK
GoogleADK --> Gemini
```


---

# ⚙️ Tech Stack

# ⚙️ Tech Stack

## Frontend

* React
* Tailwind CSS

## Backend

* Python
* FastAPI
* asyncio

## AI Infrastructure

* Google ADK
* LiteLLM
* TrueFoundry AI Gateway
* Gemini models
* OpenAI models

## Orchestration

* async failover engine
* provider abstraction layer
* structured resilience events

## Deployment (planned)

* Vercel (frontend)
* Render/Railway (backend)


## Observability

* Structured logging
* Provider health monitoring
* Retry/event tracing

---

# 🧩 Failure Scenarios SentinelFlow Handles

| Failure Type              | Recovery Strategy                |
| ------------------------- | -------------------------------- |
| OpenAI outage             | Retry → fallback to Claude       |
| MCP retrieval failure     | Switch to cached semantic memory |
| High latency (“brownout”) | Health-aware rerouting           |
| Malformed tool output     | Validation + recovery pipeline   |
| Rate limits               | Queue + exponential backoff      |
| Partial provider outage   | Graceful degradation mode        |

---

# 🎯 Core Resilience Principles

SentinelFlow is built around five operational principles:

1. Fail gracefully
2. Preserve user trust
3. Prefer degraded functionality over downtime
4. Make infrastructure state observable
5. Recover automatically whenever possible

---

# 🚀 Demo Scenario

### Example Live Demo Flow

1. User submits a research query
2. OpenAI provider is intentionally disabled
3. SentinelFlow detects provider failure
4. Retry logic activates
5. Request reroutes to Claude
6. UI displays graceful recovery notification
7. Conversation continues uninterrupted

---

# 📅 Development Roadmap

## Week 1 — Resilience Core

* [ ] Provider abstraction layer
* [ ] Routing/orchestration engine
* [ ] Health monitoring system
* [ ] Retry + fallback engine
* [ ] MCP simulation server

## Week 2 — UX + Observability

* [ ] Brownout detection
* [ ] Graceful recovery UX
* [ ] Chaos testing controls
* [ ] Observability dashboard
* [ ] Reliability analytics
* [ ] Deployment + polish

---

# 📸 Screenshots

## Main Chat Interface

*(Coming Soon)*

## Provider Health Dashboard

*(Coming Soon)*

## Chaos Testing Panel

*(Coming Soon)*

## Failover Event Timeline

*(Coming Soon)*

---

# 🔮 Future Improvements

Planned enhancements include:

* intelligent provider scoring
* predictive outage routing
* semantic response caching
* adaptive cost-aware routing
* distributed agent coordination
* persistent recovery memory
* reliability scoring metrics

---

# 🧠 Why This Project Matters

AI systems are becoming infrastructure.

Infrastructure fails.

SentinelFlow explores what trustworthy AI looks like when underlying systems become unreliable — and how resilient orchestration, graceful degradation, and transparent recovery can keep AI experiences operational under real-world conditions.

This project focuses not just on AI capability, but on:

* resilience
* reliability
* observability
* transparency
* production-grade orchestration

---

# 🛡️ Final Thought

Most AI systems are designed for ideal conditions.

SentinelFlow is designed for failure.

Because trustworthy AI is not defined by how systems behave when everything works — but by how they recover when everything breaks.
