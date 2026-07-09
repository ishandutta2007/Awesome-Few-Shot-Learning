# The Hand-Crafted Structural Prior Era (Traditional ML Baseline, Pre-2015)

This era approached few-shot tasks by utilizing hierarchical generative models, such as Hierarchical Bayesian networks or structured part-based silhouettes.

### Diagram
```mermaid
graph TD
    A[Older Visual Categories] --> B(Extract Structural Priors)
    B --> C{Novel Object Class}
    C --> D[Classification from Single Frame]
```

[<- Back to README](../README.md)
