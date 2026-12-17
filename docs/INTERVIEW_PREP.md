# Interview Preparation — `llm-latency-throughput-bench`

- **Category:** LLM Evaluation and AI Training
- **Target Role:** LLM Performance Engineer
- **Problem Solved:** Aggregates inference run logs into P50/P95/P99 latency percentiles and overall tokens-per-second throughput.
- **Testing Strategy:** Deterministic offline tests (`1/1` passing via `PYTHONPATH=src python3 -m unittest discover -s tests -v`).
- **Security & Privacy:** No hardcoded credentials; operates on synthetic or isolated test fixtures.
