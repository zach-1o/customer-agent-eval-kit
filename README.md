# Customer Agent Eval Kit
Small customer-support agent showing the harness around a model: grounded answers from a tiny KB, abstention when unverified, and a human-approval gate for consequential actions (delete/refund execution). 
**Honest scope:** deterministic mock policy, no real LLM/embedding/vector-DB call is claimed. Swap `run()` policy for an LLM API behind the same gate/eval.
## Run
`python3 eval.py` — dev 2/2, held-out 4/4 (incl. adversarial human-gate + abstain cases, expected answers not in agent inputs), judge-rejects-hallucination check.
`python3 -m pytest tests/ -q`
## Why
Applied-AI work is mostly this: context, tools, permissions, evals that can fail, and recovery — not agent count.
