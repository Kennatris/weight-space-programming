---
date: 2026-11-30
updated: 2026-11-30
project_id: weight-space-programming
project_title: "Weight-Space Programming"
title: "Research workflow"
topic: "First controlled experiment and acceptance"
type: documentation
tags: [project/weight-space-programming, topic/moe]
status: foundations
---

# Research workflow

| Stage | What to record before moving on |
| --- | --- |
| Scope | Target checkpoint, research hypothesis, hardware budget and an acceptable quality loss |
| Baseline | Original checkpoint and tokenizer revisions, fixed workload, environment, settings and repeated results |
| Candidate | Target tensor, factorization method and rank, reconstruction error, exact runtime variant |
| Comparison | Paired memory, latency, throughput and quality results with matching workload and settings |
| Report | Run identifiers, deltas, failures, practical limits and the decision about the next experiment |

The first proposed candidate changes a single expert matrix. Evaluate a pre-reconstructed candidate to isolate quality effects. Test on-demand reconstruction separately to isolate storage, memory and runtime effects. Use the same prompts, batching, context lengths, precision and decoding policy for matched runs. Capture cold starts and steady-state runs separately if both are in scope.

The run record should identify the project commit, model/tokenizer/workload revisions, device and library versions, input shape, seed, warm-up, timing boundaries, and measured settings. Track on-disk bytes, peak RAM and VRAM, time to first token, throughput and quality metrics in their own units. Include failure and out-of-memory outcomes.

The pilot is complete when the original and candidate runs can be reproduced and compared against the predeclared quality and resource criteria. Record the chosen criteria in [Decisions](../DECISIONS.md) and actual runs in [Evidence](Testing/Evidence.md).
