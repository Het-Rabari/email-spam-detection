from __future__ import annotations

from pathlib import Path
from typing import List

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


class PredictRequest(BaseModel):
    text: str = Field(..., min_length=1, description="Email text to classify")


class PredictResponse(BaseModel):
    label: str
    confidence: float
    probabilities: dict
    spam_signals: list
    ham_signals: list


class SpamModelService:
    def __init__(self, project_root: Path) -> None:
        self.project_root = project_root
        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2),
            min_df=2,
            max_df=0.95,
        )
        self.model = LogisticRegression(max_iter=1000, random_state=42)
        self.label_map = {0: "ham", 1: "spam"}
        self._is_ready = False
        self._train_model()

    @property
    def is_ready(self) -> bool:
        return self._is_ready

    def _train_model(self) -> None:
        data_path = self.project_root / "dataset" / "spam_ham_dataset.csv"
        if not data_path.exists():
            raise FileNotFoundError(f"Dataset not found at {data_path}")

        df = pd.read_csv(data_path)
        text_col_candidates = ["text", "message", "email", "content", "body"]
        label_col_candidates = ["label", "type", "class", "category", "spam"]
        text_col = next((c for c in text_col_candidates if c in df.columns), None)
        label_col = next((c for c in label_col_candidates if c in df.columns), None)

        if text_col is None:
            object_cols = [c for c in df.columns if df[c].dtype == "object"]
            if not object_cols:
                raise ValueError("No text column found in dataset")
            text_col = object_cols[0]

        if label_col is None:
            non_text_cols = [c for c in df.columns if c != text_col]
            if not non_text_cols:
                raise ValueError("No label column found in dataset")
            label_col = non_text_cols[0]

        texts = df[text_col].astype(str).fillna("")
        raw_labels = df[label_col].astype(str).str.lower().str.strip()
        label_to_int = {
            "ham": 0, "not spam": 0, "0": 0, "legit": 0,
            "spam": 1, "1": 1, "junk": 1,
        }
        labels = raw_labels.map(label_to_int)
        if labels.isnull().any():
            unique_values = raw_labels.unique().tolist()
            raise ValueError(
                f"Unsupported label values in dataset: {unique_values}. "
                "Expected values mappable to ham/spam."
            )

        X = self.vectorizer.fit_transform(texts)
        y = labels.astype(int)
        self.model.fit(X, y)
        self._is_ready = True

    def predict(self, text: str) -> PredictResponse:
        if not self._is_ready:
            raise RuntimeError("Model service is not ready")
        text = text.strip()
        if not text:
            raise ValueError("Input text cannot be empty")

        vector = self.vectorizer.transform([text])
        pred = int(self.model.predict(vector)[0])
        probabilities = self.model.predict_proba(vector)[0]
        feature_names = self.vectorizer.get_feature_names_out()
        coefficients = self.model.coef_[0]
        spam_contrib, ham_contrib = [], []

        for index, value in zip(vector.indices, vector.data):
            score = float(value * coefficients[index])
            term = str(feature_names[index])
            if score > 0:
                spam_contrib.append({"term": term, "score": score})
            elif score < 0:
                ham_contrib.append({"term": term, "score": abs(score)})

        spam_contrib = sorted(spam_contrib, key=lambda item: item["score"], reverse=True)[:6]
        ham_contrib = sorted(ham_contrib, key=lambda item: item["score"], reverse=True)[:6]
        ham_prob, spam_prob = float(probabilities[0]), float(probabilities[1])

        return PredictResponse(
            label=self.label_map[pred],
            confidence=max(ham_prob, spam_prob),
            probabilities={"ham": ham_prob, "spam": spam_prob},
            spam_signals=spam_contrib,
            ham_signals=ham_contrib,
        )


PROJECT_ROOT = Path(__file__).resolve().parent.parent
FRONTEND_DIR = PROJECT_ROOT / "frontend"
app = FastAPI(
    title="Spam Classifier API",
    version="1.0.0",
    description="Backend API for the spam email classifier frontend",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
model_service = SpamModelService(PROJECT_ROOT)

if FRONTEND_DIR.exists():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIR), name="assets")


@app.get("/api/health")
def health() -> dict:
    return {
        "status": "ok",
        "model_ready": model_service.is_ready,
        "service": "spam-classifier-api",
    }


@app.get("/api/examples", response_model=List[str])
def examples() -> List[str]:
    return [
        "Congratulations! You have won a free vacation. Click now to claim your prize.",
        "Hi team, attaching the sprint notes and action items from today's meeting.",
        "URGENT: Your account has been suspended. Verify details immediately.",
        "Can we reschedule our 2 PM call to tomorrow afternoon?",
    ]


@app.post("/api/predict", response_model=PredictResponse)
def predict(payload: PredictRequest) -> PredictResponse:
    try:
        return model_service.predict(payload.text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {exc}") from exc


@app.get("/")
def root() -> FileResponse:
    index_file = FRONTEND_DIR / "index.html"
    if not index_file.exists():
        raise HTTPException(status_code=404, detail="Frontend index.html not found")
    return FileResponse(index_file)
