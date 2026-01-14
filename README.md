# Solar Power Generation Prediction Model

Clean, lightweight repository for training and deploying models that predict solar power generation using plant generation and weather sensor data.

**Repository:** https://github.com/Gayal-C-Ashok/Solar-Power-Generation-Prediction-Model

**Status:** Public — initial import and documentation added.

**Contents (high level):**
- **Data folders:** `Data set  Data dictionary/`, `Data set  Dictionary/`, `Data set  Dictionary (1)/`, `Data Sets (2)/` — large datasets are intentionally excluded from version control (see `.gitignore`).
- **Scripts:** EDA, preprocessing, model training, and deployment helpers located in the repository root and `Python code for Deployment  (2)/`.
- **Docs:** `docs/USAGE.md` — quick usage notes.

**Quick start**
1. Create and activate a Python virtual environment (Python 3.9+ recommended).

```bash
python -m venv .venv
source .venv/bin/activate   # macOS / Linux
.venv\Scripts\activate     # Windows PowerShell
pip install -U pip
pip install -r requirements.txt
```

2. Run a script or notebook (examples):

```bash
python "Python code for Deployment  (2)/newstream.py"
```

3. See `docs/USAGE.md` for additional notes on running the project locally.

**Files of note**
- `Python code for Deployment  (2)/preprocessing_pipeline.joblib`: saved preprocessing pipeline used by deployment.
- `Python code for Deployment  (2)/newstream.py` and `utils.py`: minimal demo scripts used for deployment testing.

**Contributing & CI**
- A basic GitHub Actions workflow has been added at `/.github/workflows/python-ci.yml` to run a smoke-check on Python files.

**License**
- MIT — see `LICENSE`.

If you'd like, I can add badges, expand the Usage section with examples, or create a `CONTRIBUTING.md` and CI tests.
