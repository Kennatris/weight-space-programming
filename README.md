# Weight-Space Programming

**Open research · Mixture-of-Experts models · Apache 2.0**

**Project owners** · Kennatris and Sinan787

Can direct edits to model weights reduce inference memory while preserving what the model can do? This project explores that question through expert analysis, compression, merging, and reconstruction.

![Concept illustration of a weight matrix connected to modular experts](docs/media/weight-space-hero.jpg)

[Project overview](PROJECT.md) · [Wiki](https://github.com/Kennatris/weight-space-programming/wiki/Home) · [Media gallery](docs/MEDIA.md) · [Project index](Index.md) · [Download ZIP](https://github.com/Kennatris/weight-space-programming/archive/refs/heads/main.zip)

## See the model and the experiment

| Inside a Mixture-of-Experts model | From weight edit to benchmark |
| --- | --- |
| [![Animated overview of a Transformer block routing different tokens to different expert pairs](docs/media/inside-an-moe-model.gif)](docs/media/inside-an-moe-model.gif?raw=true) | [![Animated overview of an expert weight matrix, its compact factors, and a matched benchmark](docs/media/from-weight-edit-to-benchmark.gif)](docs/media/from-weight-edit-to-benchmark.gif?raw=true) |
| Follow two tokens through a routed Transformer block and see which experts compute and which weights stay in memory. [Download MP4 · 28 s](docs/media/inside-an-moe-model.mp4?raw=true) | See how a toy expert matrix can be stored in a compact form, reconstructed when selected, and evaluated against the original. [Download MP4 · 28 s](docs/media/from-weight-edit-to-benchmark.mp4?raw=true) |

Click an animation to open it at full size. The videos illustrate the architecture and planned experiments with a toy model. Benchmark results are pending. [Transcripts and short clips](docs/MEDIA.md)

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

Each experiment starts with a reproducible baseline and a specific hypothesis. We plan to isolate the change, document the configuration, check for regressions, and publish negative results alongside successful ones. [Methodology and roadmap](https://github.com/Kennatris/weight-space-programming/wiki/Research-Plan#methodology)

## Project status

The first milestone is selecting a checkpoint and a specific expert tensor. Track progress in the [assigned issues and history](https://github.com/Kennatris/weight-space-programming/issues?q=is%3Aissue) and [milestones](https://github.com/Kennatris/weight-space-programming/milestones). See the [experiment workflow](https://github.com/Kennatris/weight-space-programming/wiki/Research-Workflow) and [decision log](DECISIONS.md) for the research design.

## Contributing

Literature reviews, reproductions, model analyses, benchmarks, and documentation are welcome. Open an [issue](https://github.com/Kennatris/weight-space-programming/issues/new) to discuss a new research direction or a substantial architectural change before opening a pull request.

Our community principle is **Don't be a dick.** Share what you learn, credit contributors, and challenge ideas respectfully.

### Working in this repository

1. Open or reopen an issue, confirm the assignee, and read the [project overview](PROJECT.md). Work on a temporary branch from protected `main`.
2. Run `python3 .github/scripts/check-project-docs.py` and any other checks relevant to the change. Follow the [documentation standard](https://github.com/Kennatris/weight-space-programming/wiki/Documentation-Standard).
3. Open a pull request with the changed behavior or research question, the checks you ran, and outstanding limitations. Remove the temporary branch after the merge.

Keep baseline checkpoints immutable. Track the artifact revision, target tensor, candidate settings, environment and run evidence. Label toy examples and distinguish planned work from experiments that actually ran. Report failures, missing measurements and any artifact-sharing restrictions. Keep secrets, unlicensed third-party artifacts and local experiment outputs out of Git.

Record research decisions in the [decision log](DECISIONS.md), measurements in [Evidence](https://github.com/Kennatris/weight-space-programming/wiki/Evidence), and tasks in [GitHub Issues](https://github.com/Kennatris/weight-space-programming/issues).

## License

The project's original work is available under the [Apache License 2.0](LICENSE). Third-party models, weights, datasets, and dependencies retain their respective licenses.
