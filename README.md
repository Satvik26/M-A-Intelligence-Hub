# 🌲 DeepTree M&A Intelligence Hub 🏛️🚀⚓️
### *Institutional-Grade Multi-Agent Swarm for High-Fidelity Corporate Intelligence*

---

## 🏛️ Project Vision & Rationale
DeepTree is not a chatbot; it is a **Sovereign Multi-Agent Intelligence Hub** designed for M&A Analysts and AI Engineers. Most LLMs suffer from **Temporal Blindness** (cutoff dates) and **Hallucination Risk** when dealing with high-velocity financial data. 

**DeepTree solves this by:**
1. **Dynamic Signal Sourcing**: Real-time web-triangulation of corporate filings and news.
2. **Multi-Agent Consensus**: A 5-node autonomous graph that audits itself before presenting a verdict.
3. **Temporal Anchoring**: A specialized 'Judge' node that prioritizes 2024-2026 market signals over internal training data.

---

## 🏙️ System Architecture
The system follows a **Domain-Driven Design (DDD)** pattern, decoupling the "Neural Reasoning" from the "Institutional Data Models."

### 🏗️ The Multi-Agent Swarm (LangGraph)
We utilize a state-managed orchestration graph to ensure high-precision data flows:
1. **🛡️ Sovereign Shield**: An institutional guardrail auditing for compliance and PII (Personal Information) risks.
2. **🛰️ Context Extractor**: Performs 'Entity-Locking' to distinguish between broad industry searches and precision corporate audits.
3. **📡 Signal Searcher**: Orchestrates parallel web-scrapes to find the latest "Market Noise."
4. **📉 Financial Valuator**: A high-reasoning unit (GPT-4o) that calculates EBITDA/Revenue multiples and ARR estimations.
5. **⚖️ Institutional Judge**: The 'Skeptic' node that audits the entire swarm for hallucination risk (0-100 score).

---

## 🛠️ The Tech Stack (SRE-Ready)
* **Intelligence Layer**: Python 3.12, LangGraph, OpenAI (Structured Outputs/Strict Mode), Pydantic V2.
* **Observation & Telemetry**: 
    * **Langfuse**: Full-trace visibility into node-level latency and reasoning.
* **High-Performance Data Hub**: 
    * **Redis**: Production-grade caching of financial verdicts (24h TTL).
    * **PGVector/Postgres**: Scalable vector memory for future RAG expansions.
* **Frontend**: Next.js 14, TailwindCSS, Glassmorphism Dashboard, Headless UI.
* **Infra**: 9-Container Docker-Compose stack (API, DB, Redis, Grafana, Prometheus, Langfuse).

---

## ⚖️ Engineering Tradeoffs & Decisions
1. **Reasoning vs. Cost**: We use **GPT-4o-mini** for low-stakes nodes (Shield, Extraction) and route to **GPT-4o** for high-stakes financial reasoning (Valuation, Judge).
2. **Schema Strictness**: We moved from generic Dictionaries to **Pydantic Strict Models** to comply with OpenAI's `response_format` requirements, ensuring 0% JSON failures in production.
3. **Telemetry Overhead**: Integrated a custom `trace_node` decorator that captures business-level exceptions without swallowing critical engine errors.

---

## 🏙️ Visual Case Study (The Intelligence UI)
### 1. The Institutional Command Deck
![Main Search Dashboard](./demo/00.png)
> *Auto-expanding M&A Textarea: Supporting multi-line complex investment theses with zero-overlap action tray.*

### 2. Multi-Unit Intelligence Routing
![Intelligence Units](./demo/01.png)
> *Switching between Origination, Valuation, Market, and Diligence swarms.*

### 3. Competetive Clustring & Signals
![Market Map](./demo/02.png)
> *Parallel global signal sourcing and competitive moat identification.*

### 4. Deep Financial Reasoning
![Valuation Hub](./demo/03.png)
> *High-precision audits of EBITDA, Revenue, and Growth-Adjusted Multiples for FY2026 targets.*

### 5. Institutional Audit & Verification
![Diligence Audit](./demo/04.png)
> *The Skeptic Judge's verdict: Final hallucination-risk scoring and verification logic.*

### 6. The Final Dossier
![Final Result](./demo/05.png)
> *The end-to-end institutional verdict on high-growth AI infrastructure targets.*

---

## 🚀 The Production Roadmap (TODO)
### 🏗️ Infrastructure & Observability (Current State: Non-Functional)
- [ ] **Observability Swarm**: Fix the Prometheus scrape targets and Grafana datasource connection (Docker network mapping issues). 📉🌪️
- [ ] **K8s Transition**: Replace Docker-Compose with Kubernetes manifests for horizontal auto-scaling.
- [ ] **Secret Management**: Replace hardcoded passwords with Hashicorp Vault or environment-injected secrets.

### 🧬 Intelligence Upgrades
- [ ] **Forensic OCR**: Implement `unstructured` or `pypdf` to ingest raw SEC/MCA filings directly into the vector database.
- [ ] **Entity Clustering**: Enable the 'Market Unit' to visualize competitive clusters via t-SNE or UMAP on the frontend.
- [ ] **Cross-Query Triangulation**: Allow the 'Judge' to compare outcomes from multiple historical searches to find anomalies.

---

## 🏁 Author
**Sovereign M&A Intelligence Hub** — *Built for the next generation of AI-Native Private Equity.* 🦅🏆🌲
