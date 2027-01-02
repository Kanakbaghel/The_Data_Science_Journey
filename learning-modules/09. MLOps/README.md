# MLOps: from notebook to service

A small end-to-end project using the Titanic data.

| Step | File |
|---|---|
| Reproducible training and experiment log | `train.py` |
| Serving the model as an API | `app.py` |
| Automated tests | `tests/test_project.py` |
| Data drift check | `monitor.py` |
| Container | `Dockerfile` |
| CI on every push | `.github/workflows/mlops.yml` |

## Run

```bash
pip install -r requirements-dev.txt
python train.py
pytest
uvicorn app:app --reload   # then open http://127.0.0.1:8000/docs
```

With Docker: `docker build -t titanic-api .` then `docker run -p 8000:8000 titanic-api`.

## Next steps
- Track experiments with MLflow.
- Version data with DVC.
- Deploy the container to a cloud service and log predictions for monitoring.
