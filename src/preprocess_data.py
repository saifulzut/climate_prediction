"""
Preprocess structured (NOAA, emissions) and unstructured (captions, social) datasets.
"""
import argparse, yaml, os, pandas as pd, numpy as np
from pathlib import Path

def main(cfg):
    paths = yaml.safe_load(Path(cfg).read_text())
    os.makedirs(paths["processed_dir"], exist_ok=True)
    # TODO: implement actual loaders; below are placeholders
    print("Preprocessing datasets...")
    # Save minimal artifact to prove run
    (Path(paths["processed_dir"]) / "preprocessed.ok").write_text("done")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--config", default="configs/paths.yaml")
    args = p.parse_args()
    main(args.config)
