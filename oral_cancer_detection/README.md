# Archived OralVision interface

This folder retains the early browser interface for local reference. Its old result was a hard-coded placeholder, not an output from a model. The page no longer accepts images, and the old prediction endpoint returns HTTP 410 without performing analysis. Do not deploy this interface or use it for diagnosis.

To inspect the static reference locally, use Python 3.11 in a disposable virtual environment:

```sh
python -m pip install -r requirements.txt
python run.py
```

It binds only to [127.0.0.1:5001](http://127.0.0.1:5001/). It does not load a checkpoint, configure a database, or store images. The maintained React and FastAPI research application is separate; see the [root documentation](../README.md) for its supported setup and medical disclaimer.
