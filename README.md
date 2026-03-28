# Smart Farming AI Research

This repository contains experiments, notebooks, and model artifacts for AI research features in the Smart Farming platform.

## Structure
- `src/` - reusable Python modules for data prep, training, and evaluation
- `notebooks/` - exploratory and experiment notebooks
- `data/raw/` - immutable raw datasets (not tracked)
- `data/processed/` - cleaned and feature-engineered datasets (not tracked)
- `models/` - trained model outputs (not tracked)
- `reports/` - experiment reports and plots

## Quick Start
1. Create a virtual environment:
   - Windows PowerShell: `python -m venv .venv; .\.venv\Scripts\Activate.ps1`
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Run your first script/notebook from `src/` or `notebooks/`.

## Git Workflow
- Protected branch: `main`
- Working branches: `feature/<short-description>`
- Open PRs into `main` with at least one reviewer.

## Notes
- Keep large datasets and model binaries out of Git.
- Track reproducibility details in `reports/`.
