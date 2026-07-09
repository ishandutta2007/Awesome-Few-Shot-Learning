# Optimization-Based Meta-Learning (Gradient Initialization)

Optimizes parameters to maximize fine-tuning sensitivity using second-order derivatives.

### Diagram
```mermaid
graph TD
    A[Initialize Weights] --> B(Second-Order Derivatives)
    B --> C[Microscopic Gradient Ascent]
    C --> D[Optimal State for Novel Task]
```

[<- Back to README](../README.md)
