# Graph animation standard

Use this convention for Action & Probability graph animations. It applies to the display and the event log. It adds no state or decisions to the simulated operator.

## Geometry

- Assign each vertex a stable position in three dimensions. Keep the camera, origin and scale fixed during playback. A user may rotate, pan or zoom and reset the view.
- Preserve the positions of existing vertices as the graph grows. For a known cubic patch, use orthogonal axes and a common edge length. Identify any projection, distance distortion or prescribed geometry.
- Draw the observed edges. Keep the surrounding graph visible at lower opacity when highlighting a subgraph. Compute graph measurements from adjacency and events independently of the layout.

## Heartbeat colours

- Give every vertex and edge the colour of the **heartbeat that created it**. Read the word from the creation event. The source clock and the endpoints' colours can give different answers.
- Keep this base colour for the lifetime of the vertex or edge. When a connection is replaced, the new edge takes the word of its own creation event.
- Use the same palette for the same heartbeat word throughout a comparison. The reference palette is `hsl((59 × H + 18) mod 360, 90%, 70%)`. A founder predating the first word is white. Mark missing provenance separately.
- Show a travelling word as a moving highlight in its own colour over the permanent edge. A state marker, such as a ring, can encode computation or waiting independently. Label return data separately from a forwarded heartbeat.
- Label the word and the observation tick separately. If a word wraps, keep its colour and show the absolute event tick or generation in the observer where available. Mark any constructed setup layers explicitly.

## Experiment passport

Place the passport before the results. Give the operator and version, notation, initial state, parameter values, input protocol, observation interval and stop condition. Distinguish a replay, a prescribed test graph and a model prediction.

Include the **algorithm actually used** in every passport. State the following explicitly.

1. What a vertex can observe, what it stores, and which events can change its state.
2. How messages are admitted or rejected, how concurrent requests are ordered, and how local resources are occupied and released.
3. How work is assigned, how a split is triggered, how links change and when results are committed. Identify any rules disabled for the experiment.
4. Which events advance logical time. Separate the vertex's information from the simulator's event order, the observer's timestamps and the playback frame rate. If the heartbeat is the only clock, a vertex cannot inspect elapsed time, read a global step or predict a deadline from a known period.
5. Which delays, schedules, coordinates or initial patterns were supplied by the experiment. For a revised model, label earlier runs with the algorithm that produced them.

Include an **instruction-set table** before the algorithm. Name every primitive, its operands, its local effects and its cost in processor cycles. Mark unused operations and identify implicit hardware actions. Write the executable sequence using those operations. Expand any shorthand, including division and joining, so the costs can be checked.

If local processors are enabled, give their nominal frequency in cycles per source heartbeat period, their offset or jitter model, and the counter reset rule. Record the observed counts between fresh local acceptances. Specify whether oscillator phase, outstanding jobs and instruction positions survive synchronisation. A repeated word must follow the declared duplicate policy.

A useful check is to renumber the observer's timestamps while keeping the same ordered local events and concurrent batches. A heartbeat-only decision must stay the same.

## Reading the animation

Provide play, pause, single-step controls, a time scrubber and a colour legend. A change in playback speed must leave the discrete event sequence intact.
