# ![Action and Probability](assets/cover.svg)

**Can the same local rule explain how a physical system evolves and what an observer inside it can measure?**

*Action and Probability* explores this question within **Axiomatic Physics**. We study networks whose components have limited memory, exchange messages with their neighbours and can act only on information that has reached them.

## One pulse, four states

Connect two nodes, A and B, with a single link. Give A one pulse. In each round, each node sends what it held at the start of the round and keeps what arrived. A pulse spends one round on the link.

![The pulse starts at A, travels to B, waits at B and travels back to A.](assets/pulse.svg)

At round 4 the pulse is back at A. Now imagine an instrument that can see the nodes but cannot see the link.

**In rounds 1 and 3, both nodes are empty. Which node will light up next?**

One reading leaves two possibilities. Remembering which node last held the pulse settles the question. A single bit of memory is enough.

## From a rule to a reading, and back

| Question | What we know | What we seek |
| --- | --- | --- |
| Forward problem | The local rule, initial state and instrument | The sequence of readings or its probability distribution |
| Inverse problem | The readings and the interventions that produced them | Local rules and initial states consistent with the evidence |

A counter could replay the four readings above. What happens if we interrupt the pulse halfway across the link? An experiment like this can distinguish explanations that agree on every uninterrupted cycle.

## Run the experiment

With Python 3.10 or later, run these commands from the repository root. No extra packages are required.

```sh
python axp.py list
python axp.py run spaxion-growth
```

[Spaxion growth](experiments/spaxion-growth/run.py) starts with two nodes and one edge. Each round permits one change to the graph before the nodes exchange work. The program uses exact fractions and checks conservation at every step.

A **spaxion** is a ring of four squares. Four junctions form a cycle, with two distinct two-edge paths between each consecutive pair. The resulting twelve vertices have exactly sixteen internal edges. They may also connect to the rest of the graph.

In the selected run (326), the first spaxion appears at round 29 in a graph of 21 vertices and 32 edges. The program checks that the same twelve vertices still form a spaxion at every round through 130. This single history illustrates how the structure can arise. Estimating its frequency requires many runs.

## Publications

This repository is the public home for manuscripts and supporting materials. The first manuscript, *Action and Probability*, has been sent for feedback. No public version has been released yet.

[Browse releases](https://github.com/thorin-schiffer/action-and-probability/releases) · [Ask a question or report an error](https://github.com/thorin-schiffer/action-and-probability/issues)

## License

The [Action and Probability License](LICENSE) grants equal permissions to humans, artificial intelligences and other beings of indistinguishable intelligence. It excludes use for the purpose of destroying any of them.

This is a custom license based on MIT. The restriction on use is binding under its terms. Separately licensed material retains its own terms.
