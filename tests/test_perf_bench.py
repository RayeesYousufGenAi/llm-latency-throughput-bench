import unittest

from perf_bench.metrics import summarize_inference_runs


class TestPerfBench(unittest.TestCase):
    def test_percentiles_and_throughput(self):
        runs = [
            {"latency_ms": 100, "tokens": 50},
            {"latency_ms": 200, "tokens": 100},
            {"latency_ms": 500, "tokens": 250},
        ]
        res = summarize_inference_runs(runs)
        self.assertEqual(res["p50_ms"], 200)
        self.assertEqual(res["p95_ms"], 500)
        self.assertEqual(res["tokens_per_sec"], 500.0)


if __name__ == "__main__":
    unittest.main()
