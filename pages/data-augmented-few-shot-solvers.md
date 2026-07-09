# Data-Augmented Few-Shot Solvers (Generative Hallucination)

Solves data scarcity by deploying a secondary generative model to synthesize diverse variants.

### Diagram
```mermaid
graph LR
    A[Single Training Seed] --> B(Secondary Generative Model)
    B --> C[Synthesize Thousands of Variants]
    C --> D[Expanded Dataset Matrix]
```

[<- Back to README](../README.md)
