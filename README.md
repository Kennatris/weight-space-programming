# Weight-Space Programming

**Open research · Mixture-of-Experts models · Apache 2.0**

Can direct edits to model weights reduce inference memory while preserving what the model can do? This project explores that question through expert analysis, compression, merging, and reconstruction.

![Concept illustration of a weight matrix connected to modular experts](docs/media/weight-space-hero.jpg)

[Research plan](docs/RESEARCH.md) · [Media gallery](docs/MEDIA.md) · [Related research](docs/RESEARCH.md#related-research) · [Download ZIP](https://github.com/Kennatris/weight-space-programming/archive/refs/heads/main.zip)

## A look at the research

| How expert routing works | How an edit would be tested |
| --- | --- |
| [![Animated explainer showing a token routed to selected experts](docs/media/expert-routing.gif)](docs/media/expert-routing.mp4) | [![Animated explainer showing a baseline and an edited checkpoint evaluated side by side](docs/media/evaluating-weight-edits.gif)](docs/media/evaluating-weight-edits.mp4) |
| The router selects a subset of experts for each token. Their outputs are combined for the next layer. [MP4](docs/media/expert-routing.mp4) | Apply a weight edit, then run the same evaluation on the original and edited checkpoints. [MP4](docs/media/evaluating-weight-edits.mp4) |

The clips use illustrative examples. The repository currently contains the research plan and documentation. Experiments and benchmark results are pending.

## What we want to find out

- **Expert structure.** Can we identify overlapping experts in weight space, merge them, or reconstruct them from a smaller representation?
- **Inference memory.** How much RAM and VRAM could selective loading or reconstruction save? What would it cost in latency and throughput?
- **Model capabilities.** Which capabilities survive direct weight edits without retraining? How do the outcomes vary by task, model family, and scale?
- **Practical limits.** Where do gradient-free edits break down, and how do they compare with quantization, pruning, low-rank decomposition, offloading, and distillation?

## How we plan to measure it

| Area | Measures |
| --- | --- |
| Weights and memory | Total, active, and resident parameters, peak RAM and VRAM, and checkpoint size |
| Inference | Tokens per second, time to first token, and expert utilization |
| Model quality | Perplexity, task benchmark scores, and expert reconstruction error |

Each experiment starts with a reproducible baseline and a specific hypothesis. We plan to isolate the change, document the configuration, check for regressions, and publish negative results alongside successful ones. [Methodology and roadmap](docs/RESEARCH.md#methodology)

## Contributing

Literature reviews, reproductions, model analyses, benchmarks, and documentation are welcome. Open an [issue](https://github.com/Kennatris/weight-space-programming/issues/new) to discuss a new research direction or a substantial architectural change before opening a pull request.

Our community principle is **Don't be a dick.** Share what you learn, credit contributors, and challenge ideas respectfully.

## License

The project's original work is available under the [Apache License 2.0](LICENSE). Third-party models, weights, datasets, and dependencies retain their respective licenses.
