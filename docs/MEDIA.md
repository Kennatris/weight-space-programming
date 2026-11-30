# Media gallery

[Project overview](../README.md) · [Research plan](https://github.com/Kennatris/weight-space-programming/wiki/Research-Plan)

The title illustration is AI-generated. The videos use simplified diagrams and toy values to explain the architecture and planned research. All clips are silent and include on-screen text. Click an animation to open it at full size.

## Inside a Mixture-of-Experts model

[<img src="media/inside-an-moe-model.gif" width="560" alt="Animation of a Transformer block routing two tokens through different expert pairs">](media/inside-an-moe-model.gif?raw=true)

[Download MP4 · 28 s](media/inside-an-moe-model.mp4?raw=true)

1. A token representation passes through attention and then a routed feed-forward sublayer. The diagram omits normalization and residual connections.
2. The router selects experts A and C for the first token. Their outputs are added with illustrative weights 0.70 and 0.30.
3. The next token selects B and D. The router makes its choice per token.
4. Only selected experts contribute to a token's output. If all expert weights are kept loaded, idle experts still occupy memory.

The four-expert example illustrates the same top-two routing idea used by [Mixtral of Experts](https://arxiv.org/abs/2401.04088).

## From weight edit to benchmark

[<img src="media/from-weight-edit-to-benchmark.gif" width="560" alt="Animation of compact expert weights, on-demand reconstruction, and a matched evaluation">](media/from-weight-edit-to-benchmark.gif?raw=true)

[Download MP4 · 28 s](media/from-weight-edit-to-benchmark.mp4?raw=true)

1. Select an expert matrix from an original checkpoint and record a baseline.
2. In the toy example, the original 4 × 4 matrix factors exactly into a column and a row. At equal precision, storing these factors uses eight scalar values, compared with sixteen for the original matrix. Real expert matrices may need higher-rank approximations.
3. When the router selects an expert, reconstruct its matrix and run that expert. Reconstruction needs computation and a temporary buffer. The experiment would measure both costs.
4. Compare the candidate and original checkpoints using the same prompts, hardware, and inference settings. Evaluate peak RAM and VRAM, latency, throughput, perplexity, and task scores.

## Short clips

### Expert routing

[<img src="media/expert-routing.gif" width="560" alt="Animation showing the flow from an input token through a router and two selected experts to the combined output">](media/expert-routing.gif?raw=true)

[Download MP4 · 9.6 s](media/expert-routing.mp4?raw=true)

1. A token representation enters the routing layer.
2. In this example, the router selects experts A and C out of four candidates.
3. The layer combines their outputs using routing weights. The weights stored in memory depend on how inference is implemented, even when only a subset of experts is active for a token.

### Evaluating weight edits

[<img src="media/evaluating-weight-edits.gif" width="560" alt="Animation showing an expert weight edit followed by a matched evaluation">](media/evaluating-weight-edits.gif?raw=true)

[Download MP4 · 9.6 s](media/evaluating-weight-edits.mp4?raw=true)

1. Record a baseline using the original checkpoint.
2. Make a candidate edit directly to expert weights.
3. Run both checkpoints with the same prompts, hardware, and settings. Compare peak memory, latency, throughput, and benchmark scores.
