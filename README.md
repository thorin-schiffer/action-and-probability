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

## Publications

This repository is the public home for manuscripts and supporting materials. The first manuscript, *Action and Probability*, has been sent for feedback. No public version has been released yet.

[Browse releases](https://github.com/thorin-schiffer/action-and-probability/releases) · [Ask a question or report an error](https://github.com/thorin-schiffer/action-and-probability/issues)
