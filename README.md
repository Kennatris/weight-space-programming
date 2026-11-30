# Weight-Space Programming

**Open research · Mixture-of-Experts models · Apache 2.0**

Can direct edits to model weights reduce inference memory while preserving what the model can do? This project explores that question through expert analysis, compression, merging, and reconstruction.

![Concept illustration of a weight matrix connected to modular experts](docs/media/weight-space-hero.jpg)

[Project overview](PROJECT.md) · [Technical docs](docs/README.md) · [Media gallery](docs/MEDIA.md) · [Project index](Index.md) · [Download ZIP](https://github.com/Kennatris/weight-space-programming/archive/refs/heads/main.zip)

## See the model and the experiment

| Inside a Mixture-of-Experts model | From weight edit to benchmark |
| --- | --- |
| [![Animated overview of a Transformer block routing different tokens to different expert pairs](docs/media/inside-an-moe-model.gif)](docs/media/inside-an-moe-model.mp4?raw=true) | [![Animated overview of an expert weight matrix, its compact factors, and a matched benchmark](docs/media/from-weight-edit-to-benchmark.gif)](docs/media/from-weight-edit-to-benchmark.mp4?raw=true) |
| Follow two tokens through a routed Transformer block and see which experts compute and which weights stay in memory. [Download MP4 · 28 s](docs/media/inside-an-moe-model.mp4?raw=true) | See how a toy expert matrix can be stored in a compact form, reconstructed when selected, and evaluated against the original. [Download MP4 · 28 s](docs/media/from-weight-edit-to-benchmark.mp4?raw=true) |

The videos illustrate the architecture and planned experiments with a toy model. Benchmark results are pending. [Transcripts and short clips](docs/MEDIA.md)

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

## Project status

The first milestone is selecting a checkpoint and a specific expert tensor. Follow progress on the [research board](Todo/Kanban.md), or read the [experiment workflow](docs/MLOps.md) and [decision log](DECISIONS.md).

## Contributing

Literature reviews, reproductions, model analyses, benchmarks, and documentation are welcome. Open an [issue](https://github.com/Kennatris/weight-space-programming/issues/new) to discuss a new research direction or a substantial architectural change before opening a pull request. [Contribution guide](CONTRIBUTING.md)

Our community principle is **Don't be a dick.** Share what you learn, credit contributors, and challenge ideas respectfully.

## License

The project's original work is available under the [Apache License 2.0](LICENSE). Third-party models, weights, datasets, and dependencies retain their respective licenses.
