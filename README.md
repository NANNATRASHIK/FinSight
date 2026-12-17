# FinSight
### Credit-Risk Screening Assistant for Public Companies

FinSight is an AI-powered credit-risk screening assistant designed to help credit analysts evaluate the financial health and potential distress risk of publicly listed companies.

It combines financial data engineering, machine learning, explainable AI, and retrieval-augmented generation (RAG) to deliver evidence-based financial risk assessments.

## Problem Statement

Evaluating the financial health of a company requires analysing financial statements, calculating financial ratios, identifying trends, and examining lengthy financial filings.

This process can be time-consuming and requires considerable financial and analytical expertise.

FinSight aims to streamline this process by providing:

- Machine-learning-based financial distress prediction.
- Automated financial ratio calculations and trend analysis.
- Explainable predictions with key financial risk drivers.
- AI-powered question answering over SEC financial filings.
- Evidence-backed reports with verifiable numerical values and document citations.

## Core Features

### 1. Credit Distress Prediction
- Predict the probability of financial distress within a 12-month horizon.
- Analyse financial ratios and historical trends.
- Compare machine learning models against traditional financial risk baselines.
- Evaluate predictions using appropriate classification and calibration metrics.

### 2. Financial Analysis
- Extract financial information using SEC EDGAR and XBRL.
- Calculate leverage, liquidity, profitability, and efficiency ratios.
- Identify changes in financial performance over time.
- Provide financial indicators that contribute to risk assessments.

### 3. Explainable AI
- Use SHAP to explain model predictions.
- Identify the most influential financial features.
- Group explanations by financial categories.
- Provide transparent model limitations.

### 4. AI-powered Filing Q&A
- Process company 10-K and 10-Q filings.
- Retrieve relevant financial information from documents.
- Answer questions using retrieval-augmented generation (RAG).
- Provide citations linking answers to their original filing passages.
- Refuse to answer when sufficient evidence is unavailable.

### 5. MCP Integration
- Expose financial capabilities through typed MCP tools.
- Support filing search, financial data retrieval, ratio calculations, and risk scoring.
- Enable reuse through compatible MCP clients.

### 6. Automated Risk Assessment Pipeline
- Combine financial data retrieval, ratio calculations, risk prediction, and document retrieval.
- Verify numerical values and document citations programmatically.
- Compare fixed workflows against agent-based orchestration.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Processing | Pandas, NumPy |
| Financial Data | SEC EDGAR, XBRL |
| Machine Learning | Scikit-learn, XGBoost |
| Explainable AI | SHAP |
| Deep Learning / AI | LLMs, Embeddings |
| RAG | Vector Search, BM25, Reranking |
| Backend | FastAPI, Pydantic |
| AI Integration | Model Context Protocol (MCP) |
| Testing | Pytest |
| Deployment | Docker |
| Engineering | Git, GitHub Actions |

## Data Sources

FinSight will primarily use publicly available financial information from the U.S. Securities and Exchange Commission (SEC).

- SEC EDGAR company filings.
- XBRL financial data.
- 10-K annual reports.
- 10-Q quarterly reports.
- Bankruptcy and financial delisting disclosures for distress-label construction.

Raw datasets will not be committed to the repository.

## Project Architecture

The project will be developed through five major stages:

| Stage | Description |
|---|---|
| v0 | Credit distress prediction and model evaluation |
| v1 | Financial filing Q&A using RAG |
| v2 | MCP server and financial tools |
| v3 | Automated orchestration and deterministic verification |
| Final | FastAPI, Docker, and deployment |

## Development Status

**Current Stage: v0 – Credit Distress Prediction**

The project is currently in its initial development stage. Data collection, distress-label construction, financial feature engineering, and model development are planned next.

Evaluation results and model performance will be published after implementation and testing.

## Responsible Use

FinSight is an educational and research-oriented project intended to demonstrate financial risk analysis and AI engineering.

- It is not a substitute for professional credit assessment.
- Predictions are not guarantees of future financial outcomes.
- Model limitations, data quality, and potential biases must be considered.
- FinSight is a research aid, not investment advice.

## Project Roadmap

The development roadmap follows an approximately 12-week schedule, with progress measured through working implementations, evaluation reports, and documented deliverables.

## License

This project is distributed under the MIT License.

---

**FinSight — Making Financial Risk Analysis More Explainable.**