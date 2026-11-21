# CS336: Language Modeling from Scratch Implementation

<a name="english"></a>
## 🇬🇧 English

### 📌 Overview
This repository contains my personal implementation of the **CS336: Language Modeling from Scratch** course assignments (Stanford / Stanford-style LLM Systems curriculum). 

The goal of this project is to build a modern Large Language Model (LLM) pipeline entirely from scratch using Python and PyTorch—covering tokenization, model architecture, training loops, optimization techniques, and efficient inference.

---

### ✨ Key Features & Components

1. **Tokenizer**
   - Custom Byte Pair Encoding (BPE) tokenizer implementation.
   - Fast subword tokenization, vocabulary building, and encoding/decoding.

2. **Model Architecture (Modern Transformer)**
   - **Pre-normalization:** RMSNorm for stable deep network training.
   - **Positional Encoding:** Rotary Position Embeddings (RoPE).
   - **Activation:** SwiGLU feed-forward networks.
   - **Attention:** Multi-Head Attention (MHA) and Grouped-Query Attention (GQA).

3. **Training & Optimization Engine**
   - End-to-end PyTorch training loop with checkpointing.
   - Custom AdamW optimizer implementation.
   - Learning rate scheduler with Warmup and Cosine Decay.
   - Gradient clipping and Mixed-Precision Training (FP16/BF16).

4. **Profiling & Benchmarking**
   - Memory footprint profiling and FLOPS efficiency measurement.
   - Throughput benchmarking (tokens/sec).

---

### 🛠️ Quick Start

#### Requirements
- Python >= 3.10
- PyTorch >= 2.0 (CUDA support recommended)

```bash
# Clone the repository
git clone [https://github.com/requiemk0612/cs336.git](https://github.com/requiemk0612/cs336.git)
cd cs336
```

---

### 📝 Citation & Acknowledgments

* Inspired by Stanford CS336: Language Modeling from Scratch.
* Thanks to the course instructors and TAs for the excellent curriculum design.
