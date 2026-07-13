# CS336: Language Modeling from Scratch Implementation
> 从零开始实现大语言模型（CS336 课程作业代码库）

[English](#english) | [中文](#chinese)

---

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

# Install dependencies
pip install -r requirements.txt

```

---

## 🇨🇳 中文

### 📌 项目简介

本仓库包含本人对 **CS336: Language Modeling from Scratch** 课程大作业的个人代码实现。

本项目旨在通过 Python 和 PyTorch **从零开始（From Scratch）** 搭建现代大语言模型（LLM）的全套流程，涵盖分词器（Tokenizer）、模型架构设计、训练与优化循环、性能分析以及高效推理。

---

### ✨ 核心功能与组件

1. **分词器 (Tokenizer)**
* 从零实现的 BPE (Byte Pair Encoding) 分词算法。
* 支持词表构建、高效文本编码与解码。


2. **模型架构 (现代 Transformer)**
* **归一化:** RMSNorm（预归一化 Pre-LN 结构）。
* **位置编码:** 旋转位置编码 (RoPE)。
* **激活函数:** SwiGLU 前馈网络。
* **注意力机制:** 多头注意力 (MHA) 与 分组查询注意力 (GQA)。


3. **训练与优化引擎**
* 端到端 PyTorch 训练循环与检查点保存（Checkpointing）。
* 手动实现的 AdamW 优化器。
* 包含 Warmup 和余弦退火（Cosine Decay）的学习率调度器。
* 梯度裁剪（Gradient Clipping）与混合精度训练（FP16/BF16）。


4. **性能分析与测试 (Profiling)**
* 显存占用分析与计算效率（FLOPS）评估。
* 训练吞吐量测试（Tokens/second）。



---

### 🛠️ 快速开始

#### 环境要求

* Python >= 3.10
* PyTorch >= 2.0（建议支持 CUDA）

```bash
# 克隆仓库
git clone [https://github.com/requiemk0612/cs336.git](https://github.com/requiemk0612/cs336.git)
cd cs336

# 安装依赖
pip install -r requirements.txt

```

---

### 📝 Citation & Acknowledgments

* Inspired by Stanford CS336: Language Modeling from Scratch.
* Thanks to the course instructors and TAs for the excellent curriculum design.
