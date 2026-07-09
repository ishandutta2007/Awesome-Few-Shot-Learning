# The Metric-Based Deep Representation Era (Siamese / Prototypical Networks, ~2015–2017)

Sparked the connectionist few-shot boom by training models to learn to calculate similarity rather than memorize classes.

### Diagram
```mermaid
graph LR
    A[Input Examples] --> B(Continuous Embedding Space)
    B --> C[Compute Prototype Vector per Class]
    C --> D[Distance Calculation for Novel Tests]
```

[<- Back to README](../README.md)
