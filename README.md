# Neural-1-Verify (1.5B) — Claim Verification & Misinformation Detection

Built by **[Softsasi](https://www.softsasi.com)** — *Bangladesh's #1 Open-Weight LLM & Enterprise AI Development Company*.

- **Live Production App:** [VerdictAI — The Misinformation Detective](https://verdictai.softsasi.com/)
- **Ollama:** [`ollama run Softsasi/neural-1-verify`](https://ollama.com/Softsasi/neural-1-verify)
- **Hugging Face:** [Model](https://huggingface.co/Softsasi/Neural-1-Verify) · [GGUF](https://huggingface.co/Softsasi/Neural-1-Verify-Q4_K_M-GGUF) · [Dataset](https://huggingface.co/datasets/Softsasi/Neural-1-Verify-Dataset) · [Demo Space](https://huggingface.co/spaces/Softsasi/Neural-1-Verify-Demo)
- **Kaggle:** [Model](https://www.kaggle.com/models/shakilanowersamrat/neural-1-verify) · [Dataset](https://www.kaggle.com/datasets/shakilanowersamrat/neural-1-verify-dataset) · [Notebook](https://www.kaggle.com/code/shakilanowersamrat/neural-1-verify-1-5b-verification-quickstart)
- **License:** Apache 2.0

---

## Why We Built `Neural-1-Verify`

Misinformation detection and RAG faithfulness checks require rapid, deterministic verdict classification (`SUPPORTS`, `REFUTES`, `NOT ENOUGH INFO`) without paying heavy 70B API costs on every claim.

## Role in Softsasi Software

Core verification engine powering **[VerdictAI](https://verdictai.softsasi.com/)** for automated claim-vs-evidence fact-checking and hallucination detection.

## Why `unsloth/qwen2.5-1.5b-instruct-unsloth-bnb-4bit` (1.5B params) Is Optimal Here

`Qwen2.5-1.5B-Instruct` (`986 MB` `Q4_K_M`, `32K` context) strikes the optimal speed-to-accuracy ratio for binary/ternary entailment and evidence grounding, running smoothly on CPU or lightweight GPUs.

## Training & Evaluation Metrics

- **Training Corpus:** FEVER v1.0 & v2.0 (`Softsasi/Neural-1-Verify-Dataset`, `429K` rows)
- **Classes:** `SUPPORTS`, `REFUTES`, `NOT ENOUGH INFO`
- **Quantization:** `986 MB` `Q4_K_M` GGUF + `3.09 GB` FP16 merged safetensors

---

## Quickstart

### 1. Run Locally with Ollama

```bash
ollama run Softsasi/neural-1-verify
```

### 2. Python Inference (`inference.py`)

```bash
pip install -r requirements.txt
python inference.py
```

### 3. Production FastAPI Server (`server.py`) & Docker

```bash
uvicorn server:app --host 0.0.0.0 --port 8000
# or with Docker:
docker build -t softsasi-neural-1-verify .
docker run -p 8000:8000 -e OLLAMA_BASE_URL=http://host.docker.internal:11434/v1 softsasi-neural-1-verify
```

### 4. Evaluation (`evaluate.py`)

```bash
python evaluate.py
```

---

## Connect with Softsasi

**Softsasi** — Bangladesh's #1 Open-Weight LLM & Enterprise AI Development Company.

| Platform | Link |
| :--- | :--- |
| **Website** | [softsasi.com](https://www.softsasi.com) |
| **Sitemap** | [softsasi.com/sitemap](https://www.softsasi.com/sitemap) |
| **GitHub Suite** | [github.com/Softsasi/-Softsasi-AI-Suite](https://github.com/Softsasi/-Softsasi-AI-Suite) |
| **Hugging Face** | [huggingface.co/Softsasi](https://huggingface.co/Softsasi) ([Suite Collection](https://huggingface.co/collections/Softsasi/softsasi-enterprise-ai-suite-6b0b8c6cff9a86755a727c4c)) |
| **Kaggle** | [kaggle.com/shakilanowersamrat](https://www.kaggle.com/shakilanowersamrat) ([Suite Collection](https://www.kaggle.com/work/collections/19710065)) |
| **Ollama** | [ollama.com/Softsasi](https://ollama.com/Softsasi) |
| **LinkedIn** | [linkedin.com/company/softsasi](https://linkedin.com/company/softsasi) |
| **YouTube** | [youtube.com/@softsasillc](https://www.youtube.com/@softsasillc) |
| **X (Twitter)** | [x.com/Softsasillc](https://x.com/Softsasillc) |
| **Facebook** | [facebook.com/softsasi](https://www.facebook.com/softsasi) |

---

## Verified Proof (`Base Model` vs. `Softsasi Fine-Tune`)

Evaluated deterministically (`temperature=0.0`, `think=False`) via **[Softsasi Evals](https://github.com/Softsasi/-Softsasi-AI-Suite/tree/main/evals)** ([`softsasi-evals`](https://github.com/Softsasi/softsasi-evals)):

| Task & Compute | Model | Cases | Valid JSON Schema % | Task Accuracy % | Speed & Memory |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Store Search (CPU, EN/BN/Banglish)** | Stock `qwen3.5:0.8b` (Base) | `50` | `0.0%` (`0/50`) | `0.0%` (`0/50`) | `1.2 tok/s` · `79.73 s` · `520.2 MB` RAM |
| **Store Search (CPU, EN/BN/Banglish)** | **`Softsasi/store-1-search`** | `50` | **`100.0%` (`50/50`)** | **`86.0%` (`43/50`)** | **`4.4 tok/s` (`3.7×`) · `15.54 s` (`5.1×`) · `626.8 MB` RAM** |
| **Kanban Export v1 (`2× T4`)** | Stock `Qwen3-14B` (Base) | Unseen Probe | Failed hex/enums | Failed (`1,2,3` IDs) | Non-thinking 16-bit / QLoRA |
| **Kanban Export v1 (`2× T4`)** | **`Softsasi/Kanban-1-Planner`** | Unseen Probe | **`100.0%` Pass** | **`100.0%` Pass** | **`9.0 GB` `Q4_K_M` GGUF** |

- **Technical Report (4-Page PDF):** [`Softsasi_Enterprise_AI_Suite_Technical_Report.pdf`](https://github.com/Softsasi/-Softsasi-AI-Suite/blob/main/evals/paper/Softsasi_Enterprise_AI_Suite_Technical_Report.pdf)
- **Full 430-Case Benchmark Runner (`SQLite` Text-to-SQL, `FEVER`, `<tool_call>`, `JSON`):** [`eval_runner.py`](https://github.com/Softsasi/-Softsasi-AI-Suite/blob/main/evals/eval_runner.py)
