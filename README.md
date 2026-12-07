# Email Spam Detection System

A machine-learning project that classifies email text as **spam** or **ham (not spam)**. This repository contains the FastAPI backend and browser-based interface.

## Features
- Text preprocessing and TF-IDF feature extraction.
- Model experiments in the original project: Naive Bayes, SVM, Logistic Regression, Random Forest, LSTM, and Bi-LSTM.
- FastAPI prediction endpoint and interactive web interface.
- Confidence probabilities and word-level signals that influence predictions.

## Tech Stack
Python, Pandas, NumPy, Scikit-learn, TensorFlow/Keras, FastAPI, HTML, CSS, JavaScript.

## Project Structure
```
.
├── backend/
│   └── main.py
├── frontend/
│   ├── app.js
│   ├── index.html
│   └── style.css
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset
The original project uses a CSV dataset containing 5,171 email records. The dataset is not included because its redistribution licence has not been verified. Obtain the dataset from its original source and place it at:

`dataset/spam_ham_dataset.csv`

The CSV should contain email text and a spam/ham label. The backend looks for common column names such as `text` and `label`.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/Het-Rabari/email-spam-detection.git
   cd email-spam-detection
   ```
2. Create and activate a Python virtual environment (recommended).
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Add the dataset at `dataset/spam_ham_dataset.csv`.

## Run the Web Application
From the repository root:
```bash
uvicorn backend.main:app --reload
```

Open:
- Web app: http://127.0.0.1:8000
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/api/health

The API trains a TF-IDF + Logistic Regression classifier from the dataset when the server starts.

## API Endpoints
- `GET /api/health` — service and model status.
- `GET /api/examples` — sample email texts.
- `POST /api/predict` — classify an email.

Example request:
```json
{
  "text": "Congratulations! You have won a prize. Click here to claim."
}
```

## Original Model Experiments
The source project compared four classical machine-learning models (Naive Bayes, SVM, Logistic Regression, Random Forest) and two deep-learning models (LSTM and Bi-LSTM). Reproduce evaluation metrics in your own environment before quoting them; results depend on the data split and software versions.

## Notes
- The web application trains its own Logistic Regression model at startup; saved model artefacts from the original training run are not required for this API path.
- This is an educational project and is not intended to replace production email security controls.

## Author
Het Rabari
