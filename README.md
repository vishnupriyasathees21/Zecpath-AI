# Zecpath AI

## Overview

Zecpath AI is an AI-powered recruitment platform for:

- Resume Parsing
- ATS Matching
- Candidate Screening
- Interview Intelligence
- Candidate Scoring

## Project Structure

- data/
- parsers/
- ats_engine/
- screening_ai/
- interview_ai/
- scoring/
- utils/
- tests/
- logs/

## Setup

```bash
python -m venv venv
```

```bash
.\venv\Scripts\Activate.ps1
```

```bash
pip install -r requirements.txt
```

## Run

```bash
python app.py
```

## Run Tests

```bash
python -m unittest discover tests
```