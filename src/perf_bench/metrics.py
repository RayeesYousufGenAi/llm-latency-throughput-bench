"""P50/P95/P99 latency and token-throughput benchmark calculator for LLM inference."""

from __future__ import annotations

import math


def percentile(values: list[float], pct: float) -> float:
    if not values:
        raise ValueError("values cannot be empty")
    ordered = sorted(values)
    idx = min(len(ordered) - 1, max(0, math.ceil((pct / 100.0) * len(ordered)) - 1))
    return round(ordered[idx], 3)


def summarize_inference_runs(runs: list[dict]) -> dict:
    if not runs:
        raise ValueError("runs cannot be empty")
    latencies = [float(r["latency_ms"]) for r in runs]
    total_tokens = sum(int(r["tokens"]) for r in runs)
    total_sec = sum(latencies) / 1000.0
    return {
        "count": len(runs),
        "p50_ms": percentile(latencies, 50),
        "p95_ms": percentile(latencies, 95),
        "p99_ms": percentile(latencies, 99),
        "tokens_per_sec": round(total_tokens / total_sec, 2) if total_sec > 0 else 0.0,
    }
