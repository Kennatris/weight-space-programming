---
date: 2026-11-30
updated: 2026-11-30
project_id: weight-space-programming
project_title: "Weight-Space Programming"
title: "Experiment architecture"
topic: "Baseline and candidate flow"
type: documentation
tags: [project/weight-space-programming, topic/moe]
status: foundations
---

# Experiment architecture

The diagram sketches the first candidate experiment. The repository currently contains the design and explanatory media.

```mermaid
flowchart LR
    A["Pinned checkpoint"] --> B["Original inference"]
    A --> C["One expert weight matrix"]
    C --> D["Compact factors"]
    D --> E["Reconstructed tensor"]
    E --> F["Candidate inference"]
    B --> G["Paired evaluation"]
    F --> G
    G --> H["Memory, speed and quality"]
```

| Part | Responsibility |
| --- | --- |
| Checkpoint and tokenizer | Identify the same base model and tokenizer with immutable revisions |
| Intervention | Record the affected layer, expert, tensor name, shape, dtype and representation |
| Inference | Load the original or candidate with the same runtime and workload. Measure pre-reconstruction separately from on-demand reconstruction |
| Evaluation | Compare both runs under fixed settings and retain records for each variant and repeat |

For on-demand reconstruction, account for compact factors, reconstructed weights, temporary buffers and the rest of the model on the devices that hold them. [Experiment workflow](MLOps.md) · [Visual walkthroughs](MEDIA.md)
