# RailMind AI — Automated Test Report

## 1. Overview

This document describes the automated tests performed on the RailMind AI project.

The tests verify alert classification, data quality monitoring, and AI Agent behavior.

Testing framework: **pytest**

## 2. Test Environment

| Item | Configuration |
|---|---|
| Operating System | macOS |
| Programming Language | Python |
| Testing Framework | pytest 9.2.0 |
| Backend Framework | FastAPI |
| Project | RailMind AI |

## 3. Test Files

The project contains three automated test files.

### 3.1 Alert Analysis Tests

File: `tests/test_alert_analysis.py`

Number of tests: 5

Test coverage:

- Railway works classification.
- Service disruption classification.
- Station facility issue classification.
- High impact assessment.
- Complete alert analysis.

### 3.2 Data Quality Tests

File: `tests/test_data_quality.py`

Number of tests: 5

Test coverage:

- Alert completeness validation.
- Fresh data detection.
- Old data detection.
- Missing timestamp handling.
- Data quality report generation.

### 3.3 AI Agent Tests

File: `tests/test_agent.py`

Number of tests: 9

Test coverage:

- Alert intent detection.
- Cancellation intent detection.
- Risk analysis intent detection.
- Railway regulation intent detection.
- General question detection.
- Alert retrieval through Agent tools.
- Cancellation retrieval through Agent tools.
- Regulation search through the RAG API.
- High-impact alert filtering.

External dependencies are mocked in relevant Agent