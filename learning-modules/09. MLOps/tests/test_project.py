import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

import train  # noqa: E402
from monitor import psi  # noqa: E402

metrics = train.main()  # the API needs a saved model

from fastapi.testclient import TestClient  # noqa: E402
from app import app  # noqa: E402

client = TestClient(app)
PASSENGER = {'Pclass': 1, 'Sex': 'female', 'Age': 30, 'Fare': 80}


def test_model_quality():
    assert metrics['test_accuracy'] > 0.75


def test_health():
    assert client.get('/health').json() == {'status': 'ok'}


def test_predict():
    body = client.post('/predict', json=PASSENGER).json()
    assert 0 <= body['probability'] <= 1


def test_missing_age_is_allowed():
    assert client.post('/predict', json={**PASSENGER, 'Age': None}).status_code == 200


def test_bad_input_is_rejected():
    assert client.post('/predict', json={**PASSENGER, 'Sex': 'x'}).status_code == 422


def test_drift_detected():
    assert psi(list(range(100)), list(range(50, 150))) > 0.25
