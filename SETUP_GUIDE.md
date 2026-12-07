# Setup Guide

## Requirements
- Python 3.8 or newer
- pip

## 1. Get the dataset
The dataset file is not committed to this repository because redistribution permission has not been verified. Obtain it from the original dataset provider and place it at:

`dataset/spam_ham_dataset.csv`

The CSV should include email text and a spam/ham label. The backend expects columns such as `text` and `label`.

## 2. Install dependencies
From the repository root:

```bash
python -m venv .venv
```

Activate the environment, then run:

```bash
pip install -r requirements.txt
```

## 3. Start the API and web interface

```bash
uvicorn backend.main:app --reload
```

Visit `http://127.0.0.1:8000` for the interface and `http://127.0.0.1:8000/docs` for API documentation.

## 4. Run notebooks
The original project archive included exploratory-analysis and model-training Jupyter notebooks. Those notebooks and the original saved model binaries have not been added to this GitHub repository in this initial source-code upload.
