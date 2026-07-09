import os

base_dir = r'C:\Users\ishan\Documents\Projects\Awesome-Few-Shot-Learning\pages'
os.makedirs(base_dir, exist_ok=True)

pages = [
    {
        "filename": "hand-crafted-era.md",
        "title": "The Hand-Crafted Structural Prior Era (Traditional ML Baseline, Pre-2015)",
        "content": "This era approached few-shot tasks by utilizing hierarchical generative models, such as Hierarchical Bayesian networks or structured part-based silhouettes.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Older Visual Categories] --> B(Extract Structural Priors)\n    B --> C{Novel Object Class}\n    C --> D[Classification from Single Frame]\n```"
    },
    {
        "filename": "metric-based-era.md",
        "title": "The Metric-Based Deep Representation Era (Siamese / Prototypical Networks, ~2015–2017)",
        "content": "Sparked the connectionist few-shot boom by training models to learn to calculate similarity rather than memorize classes.\n\n### Diagram\n```mermaid\ngraph LR\n    A[Input Examples] --> B(Continuous Embedding Space)\n    B --> C[Compute Prototype Vector per Class]\n    C --> D[Distance Calculation for Novel Tests]\n```"
    },
    {
        "filename": "gradient-optimized-era.md",
        "title": "The Gradient-Optimized Meta-Learning Era (MAML Class, ~2017–2020)",
        "content": "Formally formalized few-shot learning as an optimization task: Learning to Learn.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Diverse Tasks Array] --> B(Train Initialization Weights)\n    B --> C[Two-tier Gradient Loop]\n    C --> D[Highly Sensitive Universal Parameter]\n```"
    },
    {
        "filename": "in-context-token-era.md",
        "title": "The Foundational In-Context Token Era (GPT/Llama Scale, ~2020–Present)",
        "content": "The current modern state-of-the-art foundation standard. It ports few-shot learning entirely out of parametric weight modifications.\n\n### Diagram\n```mermaid\ngraph LR\n    A[Input/Output Demonstrations] --> B(Active Window Prefix)\n    B --> C[Frozen Self-Attention Layers]\n    C --> D[Zero-Shot/Few-Shot Inference]\n```"
    },
    {
        "filename": "metric-based-meta-learning.md",
        "title": "Metric-Based Meta-Learning (Distance-Matching Spaces)",
        "content": "Ingests unlabelled target items and projects them onto continuous manifolds.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Unlabelled Target] --> B(Continuous Manifold Projection)\n    B --> C[Contrastive Cross-Entropy]\n    C --> D[Distance-Matching Space]\n```"
    },
    {
        "filename": "optimization-based-meta-learning.md",
        "title": "Optimization-Based Meta-Learning (Gradient Initialization)",
        "content": "Optimizes parameters to maximize fine-tuning sensitivity using second-order derivatives.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Initialize Weights] --> B(Second-Order Derivatives)\n    B --> C[Microscopic Gradient Ascent]\n    C --> D[Optimal State for Novel Task]\n```"
    },
    {
        "filename": "data-augmented-few-shot-solvers.md",
        "title": "Data-Augmented Few-Shot Solvers (Generative Hallucination)",
        "content": "Solves data scarcity by deploying a secondary generative model to synthesize diverse variants.\n\n### Diagram\n```mermaid\ngraph LR\n    A[Single Training Seed] --> B(Secondary Generative Model)\n    B --> C[Synthesize Thousands of Variants]\n    C --> D[Expanded Dataset Matrix]\n```"
    },
    {
        "filename": "in-context-learning.md",
        "title": "In-Context Learning (Prompt-Space Few-Shot)",
        "content": "Utilizes frozen autoregressive decoders where the model reads prefix exemplars without parameter updates.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Prefix Exemplars] --> B(Frozen Autoregressive Decoder)\n    B --> C[Self-Attention Mapping]\n    C --> D[Zero-Shot Output Generation]\n```"
    },
    {
        "filename": "n-way-k-shot-task-paradigm.md",
        "title": "The N-Way K-Shot Task Paradigm",
        "content": "Defines the structural difficulty of a few-shot episode with N distinct novel classes and K labeled examples.\n\n### Diagram\n```mermaid\ngraph LR\n    A[Global Dataset] --> B(N-Way K-Shot Task)\n    B --> C[Support Set]\n    B --> D[Query Set]\n```"
    },
    {
        "filename": "support-to-query-mapping-mask.md",
        "title": "The Support-to-Query Mapping Mask",
        "content": "Prevents data leakage by ensuring gradient calculations calibrate strictly over non-overlapping boundaries.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Episodic Data Loader] --> B(Self-Contained Task Blocks)\n    B --> C[Non-Overlapping Boundaries]\n    C --> D[Accurate Gradient Calibration]\n```"
    },
    {
        "filename": "vram-cache-inflation.md",
        "title": "The VRAM Cache Inflation and Latency Wall (In-Context Scale)",
        "content": "Addresses KV cache inflation and latency issues via Multi-Head Latent Attention and PagedAttention.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Verbose Example Strings] --> B(KV Cache Inflation)\n    B --> C[MLA & PagedAttention]\n    C --> D[Improved Processing Throughput]\n```"
    },
    {
        "filename": "polysemantic-neuron-interference.md",
        "title": "The Polysemantic Neuron Interference Challenge",
        "content": "Addresses Negative Transfer via overcomplete Sparse Autoencoder hidden enclaves.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Low-Rank Adapters] --> B(Negative Transfer)\n    B --> C[Sparse Autoencoder SAE]\n    C --> D[Monosemantic Feature Channels]\n```"
    },
    {
        "filename": "enterprise-document-extraction.md",
        "title": "Enterprise Document Information Extraction & RAG Search Loops",
        "content": "Serves as the critical baseline entry tier powering corporate AI knowledge retrieval.\n\n### Diagram\n```mermaid\ngraph LR\n    A[Corporate AI] --> B(Low-Latency Embeddings)\n    B --> C[Zero-Shot Classification]\n    C --> D[Knowledge Retrieval]\n```"
    },
    {
        "filename": "clinical-diagnostic-imaging.md",
        "title": "High-Resolution Clinical Diagnostic Imaging for Rare Pathologies",
        "content": "Trains medical diagnostic support bots over extremely scarce anomalies using metric-based networks.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Clinical Tissue Scans] --> B(Continuous Vector Manifolds)\n    B --> C[2-3 Baseline References]\n    C --> D[Identify Rare Tumor Variants]\n```"
    },
    {
        "filename": "autonomous-vehicle-adaptation.md",
        "title": "Defensive Autonomous Vehicle Edge Perception Adaptation",
        "content": "Hardens computer vision navigation stacks against un-indexed road conditions using meta-learning initialization.\n\n### Diagram\n```mermaid\ngraph TD\n    A[Edge Computing Chipset] --> B(Meta-Learning Initialization)\n    B --> C[Minimal Visual Frame Samples]\n    C --> D[Adapt to Unmapped Conditions]\n```"
    }
]

for p in pages:
    filepath = os.path.join(base_dir, p["filename"])
    content = f"# {p['title']}\n\n{p['content']}\n\n[<- Back to README](../README.md)\n"
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

print("Pages created successfully!")
