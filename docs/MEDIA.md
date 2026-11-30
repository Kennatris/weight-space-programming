# Media gallery

[Project overview](../README.md) · [Research plan](RESEARCH.md)

The title illustration is AI-generated. Both silent clips use conceptual diagrams to explain the planned research.

## Expert routing

[![Animation showing the flow from an input token through a router and two selected experts to the combined output](media/expert-routing.gif)](media/expert-routing.mp4)

[Open MP4](media/expert-routing.mp4)

1. A token representation enters the routing layer.
2. In this example, the router selects experts A and C out of four candidates.
3. The layer combines their outputs using routing weights. The weights stored in memory depend on how inference is implemented, even when only a subset of experts is active for a token.

## Evaluating weight edits

[![Animation showing an expert weight edit followed by a matched evaluation](media/evaluating-weight-edits.gif)](media/evaluating-weight-edits.mp4)

[Open MP4](media/evaluating-weight-edits.mp4)

1. Record a baseline using the original checkpoint.
2. Make a candidate edit directly to expert weights.
3. Run both checkpoints with the same prompts, hardware, and settings. Compare peak memory, latency, throughput, and benchmark scores.
