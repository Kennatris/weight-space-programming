---
date: 2026-11-30
updated: 2026-11-30
project_id: weight-space-programming
project_title: "Weight-Space Programming"
title: "Research decisions"
topic: "Current choices and open questions"
type: documentation
tags: [project/weight-space-programming, topic/moe]
status: foundations
---

# Research decisions

| ID | Status | Decision and reason |
| --- | --- | --- |
| WSP-D01 | Adopted | Use the original checkpoint as the baseline for each candidate so changes can be attributed to the intervention. |
| WSP-D02 | Adopted | Record storage, runtime memory, speed and quality separately. Sparse execution and memory residency describe different costs. |
| WSP-D03 | Proposed | Start with one expert matrix represented by low-rank factors. This provides a bounded intervention with a measurable reconstruction error. |
| WSP-D04 | Open | Select the checkpoint, artifact revisions, tasks, hardware and quality threshold before using the evaluation results. |
| WSP-D05 | Open | Select a method for measuring peak memory and determine repeat counts in the pilot. Record warm-up, caches and timing boundaries. |

Record the date, rationale, affected scope and evidence when a choice changes. [Experiment workflow](https://github.com/Kennatris/weight-space-programming/wiki/Research-Workflow)
