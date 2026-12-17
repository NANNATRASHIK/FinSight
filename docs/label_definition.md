# FinSight — Financial Distress Label Definition

## 1. Objective

FinSight aims to predict whether a publicly listed company will experience a defined financial distress event within 12 months after its annual financial filing.

This is formulated as a binary classification problem.

## 2. Target Variable

The target variable is `financial_distress`.

| Value | Meaning |
|---|---|
| 1 | A qualifying financial distress event occurs within 12 months |
| 0 | No qualifying event occurs within 12 months, with sufficient observation coverage |

## 3. Financial Distress Indicators

Two primary indicators will be used:

### A. Bankruptcy-related Filing

- Source: SEC EDGAR.
- Filing type: Form 8-K.
- Relevant section: Item 1.03 — Bankruptcy or Receivership.
- Event date: Relevant bankruptcy or receivership disclosure date.

### B. Financial Delisting

- Source: Exchange delisting disclosures and relevant SEC records.
- Relevant events: Delistings associated with financial difficulties.
- Non-financial delistings, such as voluntary delistings and acquisitions, will not automatically qualify.

## 4. Prediction Window

The prediction window is 12 months following the annual filing date.

For each company-filing observation:

- As-of date: Annual filing date.
- Observation window: Following 12 months.
- Positive label: At least one qualifying distress event occurs within the window.
- Negative label: No qualifying event occurs, and the full observation window is available.

## 5. Data Leakage Prevention

All model features must be derived exclusively from information publicly available on or before the as-of filing date.

Future financial information, later restatements, and future distress indicators must not be included as prediction features.

Training, validation, and testing must use chronological separation.

## 6. Known Limitations

- Not every financially distressed company files for bankruptcy.
- Some bankruptcy events may not be captured by the selected filing criteria.
- Delisting reasons may be difficult to classify consistently.
- Event dates and disclosures may contain reporting delays.
- The label represents a defined proxy for financial distress, not every possible form of financial difficulty.

## 7. Validation

A sample of 20–30 companies will be manually checked against their original SEC filings and delisting records.

Label counts, event frequencies, exclusions, and the overall positive-class rate will be documented.

## 8. Status

**Status:** Initial proposed definition.

The definition will be reviewed and validated during data collection before model training.