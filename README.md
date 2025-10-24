# Hybrid LLM–GCM for Climate Prediction & Policy Analysis

This repository accompanies the manuscript **"Exploring Climate Change Prediction and Mitigation Strategies with Large Language Models (LLM)"**.  
It provides code structure, configuration templates, dataset pointers, and extended results to reproduce the main experiments.

## Contents
- `src/`: Python source code for preprocessing, fine-tuning, hybrid inference, and evaluation.
- `configs/`: Configuration files (YAML) for experiments and paths.
- `data/`: Dataset readme with links to public sources (NOAA, Global Carbon Atlas, NASA captions, IPCC text).
- `notebooks/`: Reproducible notebooks for plots and figure generation.
- `figures/`: Placeholder directory for generated figures.
- `results/`: Placeholder directory for metrics and tables.
- `manuscript.docx`: The submission manuscript (copied for convenience).
- `Supplementary_Material_LLM_Climate.docx`: Supplementary information.

## Environment
- Python ≥ 3.10
- PyTorch 2.1+ (CUDA 12.x if using GPU)
- Transformers 4.42+
- Datasets 3.x
- NumPy, Pandas, Scikit-learn, Matplotlib

Install with:
```bash
pip install -r requirements.txt
# or conda
conda env create -f environment.yml
conda activate llm-gcm
```

## Quick Start
1. **Configure paths** in `configs/paths.yaml` and **experiment settings** in `configs/experiment.yaml`.
2. **Preprocess** structured and text datasets:
```bash
python src/preprocess_data.py --config configs/paths.yaml
```
3. **Fine-tune** the GPT-4 (or compatible) model on climate tasks:
```bash
python src/fine_tune_gpt4.py --config configs/experiment.yaml
```
4. **Run hybrid inference** loop with the simplified GCM:
```bash
python src/hybrid_inference.py --config configs/experiment.yaml
```
5. **Evaluate** and export tables/figures:
```bash
python src/evaluate_results.py --config configs/experiment.yaml
```

> **Note:** This repository ships with *stubs* for fine-tuning and GPT-4 API integration due to licensing; plug in your provider SDK and credentials using `.env` (see `.env.example`).

## Datasets
- NOAA Global Surface Temperature (2020–2024)
- Global Carbon Atlas (annual CO₂ emissions)
- NASA Earth Observatory captions
- IPCC AR6 text excerpts
- Social media corpus (Twitter/Reddit) collected with documented filters

See `data/README.md` for exact links, curation, and licensing notes.

## Reproducibility
- Random seed fixed at 42
- 5-fold cross-validation for text tasks
- Reported metrics include MAE (°C), F1-score, and R² with 95% CI
- Hardware: 4× NVIDIA A100 80GB; mixed precision enabled

## Energy & Ethics
We report estimated GPU-hours and carbon footprint (see Supplementary). Please consider running smaller distilled models when appropriate and ensure compliance with terms for social-media data.

## Citation
If you use this repository, please cite the manuscript (add DOI when available). A `CITATION.cff` is included.
