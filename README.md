# FinSight
### Credit-Risk Screening Assistant for Public Companies

**FinSight** is an AI-powered corporate credit-risk screening assistant designed to help credit analysts assess the financial health of publicly listed companies.

It combines financial statement analysis, machine learning, explainable AI (XAI), Retrieval-Augmented Generation (RAG), and structured AI tool integration to identify potential financial distress and provide evidence-backed answers from corporate filings.

> **Core question:** How risky is this company's balance sheet, what changed since last year, and where in its financial filings can we verify it?

---

## Project Overview

Credit analysts need to examine financial statements, identify warning signs, compare financial performance over time, and investigate information disclosed in corporate filings.

FinSight aims to streamline this process through two complementary capabilities:

1. **Credit Distress Screening:** Estimate a company's probability of financial distress within a defined 12-month horizon using historical financial data and machine learning.
2. **Financial Filing Research:** Allow users to ask questions about company filings and receive answers supported by relevant filing passages and verifiable citations.

The system is designed as a research and decision-support tool, not an autonomous credit approval system.

## Key Features

### 1. Corporate Financial Data Collection
- Retrieve public company financial information from SEC EDGAR.
- Extract structured financial statement data using XBRL.
- Build a historical company-level financial dataset.
- Maintain filing-date-aware records for point-in-time analysis.

### 2. Financial Analysis and Feature Engineering
- Calculate liquidity, leverage and profitability ratios.
- Analyse interest coverage, margins and asset turnover.
- Track year-over-year financial changes.
- Build a structured feature dataset for credit-risk modelling.

### 3. Machine Learning-Based Distress Screening
- Develop a model to estimate 12-month financial distress risk.
- Establish Altman Z-Score and Logistic Regression baselines.
- Evaluate models using time-based validation.
- Address class imbalance and probability calibration.
- Examine performance on previously unseen time periods.

### 4. Explainable AI
- Use SHAP to investigate important model features.
- Identify major financial factors contributing to individual risk scores.
- Present understandable explanations alongside model predictions.

### 5. Financial Filing Q&A with RAG
- Retrieve relevant sections from 10-K and 10-Q filings.
- Implement table-aware document processing.
- Explore dense retrieval, hybrid retrieval and reranking.
- Generate answers supported by filing citations.
- Evaluate retrieval quality and answer faithfulness.

### 6. MCP Integration
Develop four structured tools:

- `search_filings`
- `get_financials`
- `compute_ratios`
- `score_risk`

These tools will make FinSight's financial research and screening capabilities accessible through compatible MCP clients.

### 7. AI Orchestration and Verification
- Develop a deterministic financial research pipeline.
- Implement a verifier for financial numbers and citations.
- Test prompt-injection resistance.
- Compare a fixed pipeline against an agent-based approach.
- Evaluate accuracy, latency and cost before selecting the final architecture.

### 8. API and Deployment
- Expose FinSight functionality through FastAPI.
- Containerize the application using Docker.
- Implement automated testing and continuous integration.
- Provide a reproducible deployment and demonstration.

---

## System Architecture

```text
             SEC EDGAR
                 |
                 v
        Financial Data Ingestion
                 |
                 v
          XBRL Data Processing
                 |
                 v
       Financial Feature Engineering
                 |
                 v
        Credit Distress Model
                 |
           +-----+-----+
           |           |
           v           v
       Risk Score   SHAP Analysis
           |           |
           +-----+-----+
                 |
                 v
          FinSight Platform
                 |
        +--------+--------+
        |                 |
        v                 v
    Filing RAG       Financial Tools
        |                 |
        +--------+--------+
                 |
                 v
       Fixed Pipeline / Agent
                 |
                 v
       Deterministic Verifier
                 |
                 v
           FastAPI + Docker
```

## Technology Stack

| Area | Technologies |
|---|---|
| Programming | Python |
| Data processing | Pandas, NumPy |
| Financial data | SEC EDGAR, XBRL |
| Machine learning | Scikit-learn, XGBoost |
| Explainability | SHAP |
| Document processing | Python PDF/document tools |
| Retrieval | Vector search, hybrid retrieval, reranking |
| LLM integration | RAG and LLM APIs |
| Tool integration | Model Context Protocol (MCP) |
| Backend | FastAPI |
| Deployment | Docker |
| Testing | Pytest |
| Version control | Git, GitHub |

*Technologies may be refined as implementation and evaluation progress.*

---

## Development Roadmap

| Stage | Timeline | Main Deliverable |
|---|---|---|
| V0 – Risk Model | Weeks 1–5 | Point-in-time credit-distress model and model card |
| V1 – Filing Q&A | Weeks 6–8 | Evaluated RAG system with cited answers |
| V2 – MCP Server | Week 9 | Four functional financial tools |
| V3 – Orchestration | Weeks 10–11 | Verified pipeline and agent comparison |
| Ship | Week 12 | FastAPI, Docker and public demonstration |

Each stage is designed to deliver a meaningful, independently demonstrable result.

---

## Evaluation and Success Criteria

FinSight will be evaluated using measurable results rather than assumed performance.

**Credit Risk Model**
- Compare against Altman Z-Score and Logistic Regression.
- Report PR-AUC, calibration and class distribution.
- Use an untouched later-period test set.
- Test for point-in-time data leakage.

**RAG System**
- Build a manually labelled evaluation set of 100–150 questions.
- Measure Recall@K, MRR and faithfulness.
- Compare dense, hybrid and reranked retrieval.

**Verification and Security**
- Test financial-number and citation verification.
- Evaluate resistance to prompt injection.
- Report seeded-error detection results.

**AI Orchestration**
- Compare the fixed pipeline and agent variant.
- Measure accuracy, cost and p50/p95 latency.

Actual results will be added as experiments are completed.

---

## Project Scope and Limitations

**In scope**
- Publicly listed US companies.
- Historical financial statement analysis.
- Corporate credit-distress screening.
- SEC filing research and question answering.
- Explainable machine learning.

**Out of scope**
- Trading signals and investment recommendations.
- Private-company credit analysis.
- Real-time financial monitoring.
- Portfolio optimisation.
- Fraud detection.

FinSight is an experimental decision-support system. Its predictions are not guarantees of future financial outcomes and must not replace professional credit assessment.

---

## Repository Structure

```text
FinSight/
│
├── README.md
├── MODEL_CARD.md
├── EVAL_REPORT.md
├── .gitignore
├── requirements.txt
├── pyproject.toml
│
├── docs/
│   ├── architecture.md
│   ├── label_definition.md
│   └── weekly_progress.md
│
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── notebooks/
│
├── src/
│   └── finsight/
│       ├── ingest/
│       ├── features/
│       ├── model/
│       ├── rag/
│       ├── mcp_server/
│       ├── pipeline/
│       ├── verifier/
│       └── api/
│
├── evals/
├── tests/
└── reports/
```

*The structure will evolve as individual stages are implemented.*

## Current Project Status

**Status:** Initial project setup

- [x] Git repository initialized
- [x] GitHub repository created
- [x] Initial project structure established
- [x] Python development environment configured
- [ ] Financial data pipeline
- [ ] Credit-distress model
- [ ] RAG implementation
- [ ] MCP server
- [ ] Orchestration and verification
- [ ] API and deployment

---

## Responsible Use

- Financial data should be traceable to its original source.
- Model predictions must be evaluated against appropriate baselines.
- Every financial answer should provide verifiable evidence.
- Known limitations and model failure cases must be documented.
- No automated credit decision should rely solely on FinSight.

## Future Improvements

Potential extensions will be considered after the core system is completed and evaluated.

---

**FinSight — Making corporate financial risk easier to investigate, understand and verify.**