"""
Evaluate the production pipeline on specialist-labelled cases.

    python -m inference.evaluate --patients 300

Uses data/original/patient_<No.>/ images and the "Specialist diagnosis"
column of data/metadata.csv. Prints AUC and operating-point metrics so the
numbers in registry.py can be refreshed after retraining.
"""
import argparse
import csv
import json
import random
import time
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score

from .engine import HIGH_RISK_THRESHOLD, SUSPICION_THRESHOLD, InferenceEngine, load_image
from .registry import REPO_ROOT


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--patients", type=int, default=300)
    ap.add_argument("--images-per-patient", type=int, default=1)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--data", type=Path, default=REPO_ROOT / "data")
    ap.add_argument("--dataset-version", default="unrecorded")
    ap.add_argument("--split", default="internal, overlap unverified")
    args = ap.parse_args()

    if args.patients < 1 or args.images_per_patient < 1:
        ap.error("patient and image counts must be positive")
    data = args.data
    with (data / "metadata.csv").open(encoding="utf-8-sig", newline="") as metadata:
        labels = {
            r["No."]: int(r["Specialist diagnosis"] == "Suspicious")
            for r in csv.DictReader(metadata)
            if r["Specialist diagnosis"] in ("Suspicious", "Non suspicious")
        }
    patients = sorted(
        p.name for p in (data / "original").iterdir()
        if p.is_dir() and p.name.startswith("patient_") and p.name.removeprefix("patient_") in labels
    )
    random.Random(args.seed).shuffle(patients)

    engine = InferenceEngine()
    if not engine.ready:
        ap.error("checkpoint unavailable or failed verification")
    probs, ys, latencies, spreads = [], [], [], []
    for p in patients[: args.patients]:
        images = sorted(
            f for f in (data / "original" / p).iterdir()
            if f.is_file() and f.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}
        )
        for image_file in images[: args.images_per_patient]:
            image = load_image(image_file)
            started = time.perf_counter()
            prob, spread = engine.predict_proba(image)
            latencies.append((time.perf_counter() - started) * 1000)
            spreads.append(spread)
            probs.append(prob)
            ys.append(labels[p.removeprefix("patient_")])
    probs, ys = np.array(probs), np.array(ys)
    if len(np.unique(ys)) < 2:
        ap.error("evaluation requires sampled images from both classes")

    pred = probs >= SUSPICION_THRESHOLD
    tp, tn = int((pred & (ys == 1)).sum()), int((~pred & (ys == 0)).sum())
    fp, fn = int((pred & (ys == 0)).sum()), int((~pred & (ys == 1)).sum())
    report = {
        "dataset_version": args.dataset_version,
        "split": args.split,
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "model": engine.status.get("oralnet-b4"),
        "seed": args.seed,
        "limitations": ["Image-level results", "Potential training overlap must be verified against training manifests"],
        "n": int(len(ys)),
        "positives": int(ys.sum()),
        "auc": round(float(roc_auc_score(ys, probs)), 3),
        "average_precision": round(float(average_precision_score(ys, probs)), 3),
        "brier_score": round(float(brier_score_loss(ys, probs)), 3),
        "mean_view_spread": round(float(np.mean(spreads)), 4),
        "inference_latency_p50_ms": round(float(np.median(latencies)), 1),
        "inference_latency_p95_ms": round(float(np.percentile(latencies, 95)), 1),
        "threshold": SUSPICION_THRESHOLD,
        "sensitivity": round(tp / max(tp + fn, 1), 3),
        "specificity": round(tn / max(tn + fp, 1), 3),
        "accuracy": round((tp + tn) / len(ys), 3),
        "f1": round(2 * tp / (2 * tp + fp + fn), 3),
        "false_positive_rate": round(fp / (fp + tn), 3),
        "false_negative_rate": round(fn / (fn + tp), 3),
        "ppv": round(tp / max(tp + fp, 1), 3),
        "npv": round(tn / max(tn + fn, 1), 3),
        "high_risk_ppv": round(float(ys[probs >= HIGH_RISK_THRESHOLD].mean()) if (probs >= HIGH_RISK_THRESHOLD).any() else 0, 3),
        "confusion": {"tp": tp, "fp": fp, "tn": tn, "fn": fn},
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
