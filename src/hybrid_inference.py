"""
Iterative hybrid inference loop: GCM <-> LLM feedback.
"""
import argparse, yaml
from pathlib import Path

def run_hybrid(cfg):
    print("Running hybrid inference with", cfg["models"]["gcm"], "and", cfg["models"]["llm"])
    # TODO: implement simplified GCM + LLM feedback
    Path("results").mkdir(exist_ok=True)
    (Path("results")/"hybrid_outputs.json").write_text('{"status":"ok"}')

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--config", default="configs/experiment.yaml")
    args = p.parse_args()
    cfg = yaml.safe_load(Path(args.config).read_text())
    run_hybrid(cfg)
