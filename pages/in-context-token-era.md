# The Foundational In-Context Token Era (GPT/Llama Scale, ~2020–Present)

The current modern state-of-the-art foundation standard. It ports few-shot learning entirely out of parametric weight modifications.

### Diagram
```mermaid
graph LR
    A[Input/Output Demonstrations] --> B(Active Window Prefix)
    B --> C[Frozen Self-Attention Layers]
    C --> D[Zero-Shot/Few-Shot Inference]
```

[<- Back to README](../README.md)
