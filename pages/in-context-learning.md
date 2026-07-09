# In-Context Learning (Prompt-Space Few-Shot)

Utilizes frozen autoregressive decoders where the model reads prefix exemplars without parameter updates.

### Diagram
```mermaid
graph TD
    A[Prefix Exemplars] --> B(Frozen Autoregressive Decoder)
    B --> C[Self-Attention Mapping]
    C --> D[Zero-Shot Output Generation]
```

[<- Back to README](../README.md)
