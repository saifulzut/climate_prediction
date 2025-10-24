"""
Fine-tune LLM for climate tasks (sequence regression/classification).
"""
import argparse, yaml, os
from pathlib import Path

def main(cfgfile):
    cfg = yaml.safe_load(Path(cfgfile).read_text())
    print("Fine-tuning params:", cfg["trainer"])
    print("Model:", cfg["models"]["llm"])
    # TODO: integrate provider SDK / Transformers fine-tuning
    Path("results").mkdir(exist_ok=True)
    (Path("results")/"finetune.checkpoint").write_text("stub")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--config", default="configs/experiment.yaml")
    args = p.parse_args()
    main(args.config)
