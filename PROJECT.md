---
date: 2026-11-30
updated: 2026-11-30
project_id: weight-space-programming
project_title: "Weight-Space Programming"
title: "Project overview"
topic: "Research question and current state"
type: project-overview
tags: [project/weight-space-programming, topic/moe]
status: foundations
---

# Project overview

Can we reduce the memory occupied by Mixture-of-Experts weights during inference while preserving model quality? We are starting with a compact representation of one expert and a matched comparison against the same unmodified checkpoint.

[Research plan](docs/RESEARCH.md) · [Architecture](docs/ARCHITECTURE.md) · [Experiment workflow](docs/MLOps.md) · [Task board](Todo/Kanban.md) · [Media gallery](docs/MEDIA.md)

## First experiment

1. Choose a checkpoint, one routed expert matrix and a small evaluation workload. Record the exact revisions and available compute.
2. Run the original checkpoint as the baseline. Fix the workload, settings, memory measurement and acceptable quality loss before evaluating the candidate.
3. Factorize one expert matrix without a training loop. First measure the effect of replacing it with a reconstructed matrix. Then measure on-demand reconstruction as a separate inference variant.
4. Compare stored size, peak RAM and VRAM, latency, throughput and quality. Keep failed runs and quality regressions in the record.

The research plan and illustrations are available. Model selection, the implementation and empirical results are pending. [Evidence](docs/Testing/Evidence.md)
