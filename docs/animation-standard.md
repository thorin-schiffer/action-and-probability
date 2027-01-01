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

## Reading the animation

Place the experiment passport and notation before the results. Identify the operator, parameters, initial conditions, timing convention and recorded interval. Distinguish a replay, a prescribed test graph and a model prediction. Provide play, pause, single-step controls, a time scrubber and a colour legend. A change in playback speed must leave the discrete event sequence intact.
