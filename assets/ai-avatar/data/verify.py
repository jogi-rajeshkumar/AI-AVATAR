"""Recalculate the reported results from the recorded synthetic trials.

Run with Python 3.8 or newer. No network, model weights or packages are needed.
Question grades and voice outcomes are recorded observations. This script
summarises them and checks the trial structure. It does not re-grade answers.
"""

import csv
from collections import Counter
from math import ceil
from pathlib import Path
from statistics import median


def read_table(name):
    with Path(__file__).with_name(name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def questions():
    rows = read_table("questions.csv")
    assert len(rows) == len({r["id"] for r in rows}) == 200
    supported = [r for r in rows if r["expected"] != "abstain"]
    unsupported = [r for r in rows if r["expected"] == "abstain"]
    assert len(supported) == len(unsupported) == 100
    for stage in ("first", "replay"):
        correct = sum(
            r[stage + "_grade"] == "grounded" and r[stage + "_evidence"] == r["expected"]
            for r in supported
        )
        declined = sum(r[stage + "_grade"] == "abstained" for r in unsupported)
        print(f"Text {stage} | {correct}/100 cited | {declined}/100 declined correctly")


def voice():
    rows = read_table("voice.csv")
    assert len(rows) == 216
    assert {r["run"] for r in rows} == {"Earlier", "Latest"}
    assert len({r["question"] for r in rows}) == 108
    for name in ("Earlier", "Latest"):
        run = [r for r in rows if r["run"] == name]
        assert len(run) == len({r["question"] for r in run}) == 108
        assert all((r["turn"] == "1") == (r["cold_start"] == "yes") for r in run)
        by_session = []
        for session in range(1, 5):
            group = [r for r in run if int(r["session"]) == session]
            assert sorted(int(r["turn"]) for r in group) == list(range(1, 28))
            by_session.append(sum(float(r["onset_ms"]) < 1000 for r in group))
        # Compute the nearest-rank 95th percentile before rounding to milliseconds.
        times = sorted(float(r["onset_ms"]) for r in run)
        p95 = times[ceil(0.95 * len(times)) - 1]
        cold = [float(r["onset_ms"]) for r in run if r["cold_start"] == "yes"]
        counts = Counter(r["outcome"] for r in run)
        joins = sum(int(r["joins"]) for r in run)
        gaps = sum(int(r["gaps_over_10_ms"]) for r in run)
        jaw = median(abs(float(r["jaw_minus_onset_ms"])) for r in run)
        fps = median(float(r["first_buffer_fps"]) for r in run)
        print(f"\n{name} | under 1 s {sum(by_session)}/108 | sessions {by_session}")
        print(f"Cold under 1 s {sum(t < 1000 for t in cold)}/{len(cold)}")
        print(f"Median {median(times):,.0f} ms | p95 {p95:,.0f} ms | maximum {max(times):,.0f} ms")
        print(f"Matched {counts['matched']} | staff prompts {counts['staff prompt']}")
        print(f"Scheduled gaps over 10 ms {gaps}/{joins}")
        print(f"Median absolute jaw offset {jaw:.2f} ms | median first-buffer FPS {fps:.2f}")


if __name__ == "__main__":
    questions()
    voice()
