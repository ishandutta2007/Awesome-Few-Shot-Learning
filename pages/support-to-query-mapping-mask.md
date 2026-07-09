# The Support-to-Query Mapping Mask

Prevents data leakage by ensuring gradient calculations calibrate strictly over non-overlapping boundaries.

### Diagram
```mermaid
graph TD
    A[Episodic Data Loader] --> B(Self-Contained Task Blocks)
    B --> C[Non-Overlapping Boundaries]
    C --> D[Accurate Gradient Calibration]
```

[<- Back to README](../README.md)
