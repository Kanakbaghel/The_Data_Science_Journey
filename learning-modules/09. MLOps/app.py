"""Prediction API. Run: uvicorn app:app --reload"""
from pathlib import Path
from typing import Literal, Optional

import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field

model = joblib.load(Path(__file__).parent / 'models' / 'model.joblib')  # load only files you created
app = FastAPI(title='Titanic survival model')


class Passenger(BaseModel):
    Pclass: Literal[1, 2, 3]
    Sex: Literal['male', 'female']
    Age: Optional[float] = Field(None, ge=0, le=120)
    SibSp: int = Field(0, ge=0)
    Parch: int = Field(0, ge=0)
    Fare: float = Field(..., ge=0)
    Embarked: Literal['S', 'C', 'Q'] = 'S'


@app.get('/health')
def health():
    return {'status': 'ok'}


@app.post('/predict')
def predict(p: Passenger):
    row = pd.DataFrame([p.model_dump()]).astype({'Age': float})
    probability = float(model.predict_proba(row)[0, 1])
    return {'survived': int(probability >= 0.5), 'probability': round(probability, 3)}
