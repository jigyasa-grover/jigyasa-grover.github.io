---
layout: post
type: blog
title: "TorchTPU Doctor: Agent Skill & Performance Profiler for PyTorch on Cloud TPUs 🩺"
date: 2026-11-02 08:00:00 -0800
last_modified_at: 2026-12-26
comments: true
mathjax: true
og_image: "/assets/images/opt/torchtpu-doctor-cover.jpg"
og_image_alt: "TorchTPU Doctor: Agent Skill & Performance Profiler for PyTorch on Cloud TPUs"
redirect_from:
  - /torchtpu-doctor/
---

> **Your PyTorch script runs on a Cloud TPU without throwing a single exception, while quietly losing 2,537× in step throughput.** `torchtpu-doctor` combines a zero-dependency AST linter, `TorchDispatchMode` warmup profiler, runtime patches, and static 128-tile bucketing to cut `Qwen2.5-0.5B-Instruct` LoRA latency on Cloud TPU `v6e-1` from `47.3 s` to `18.6 ms/step`.
{: .ed-lead-thesis}

Porting CUDA-oriented PyTorch and Hugging Face scripts to Google Cloud TPUs used to fail loudly behind `PyTorch/XLA` boilerplate. With the open-source **[TorchTPU](https://github.com/google-pytorch/torch_tpu)** (`torch_tpu`) backend, standard PyTorch code runs directly on `device="tpu"`. That convenience introduces a subtler problem: **silent performance cliffs**. Unpatched device helpers fall back to `'cpu'`. Hidden scalar readbacks stall HBM-to-host transfers inside library internals. Ragged batch shapes trigger 45–77 second XLA recompilations on every step.

**[TorchTPU Doctor](https://github.com/jigyasa-grover/TorchTPU-Doctor)** (`torchtpu-doctor`) is an open-source Agent Skill, zero-dependency AST linter, `TorchDispatchMode` warmup profiler, and runtime patch kit built to diagnose and eliminate those bottlenecks. On a Cloud TPU `v6e-1` (Trillium) VM, it cuts compiled `Qwen2.5-0.5B-Instruct` LoRA fine-tuning step time from **47.3 seconds/step down to 18.6 ms/step (2,537× faster)**, and trims 6-step eager audit wall time from `70.7 s` to `1.33 s` (**53.2× faster**). The profiling work also landed a **merged upstream fix** in Hugging Face `peft` ([`huggingface/peft#4101`](https://github.com/huggingface/peft/issues/4101) / [`PR #4099`](https://github.com/huggingface/peft/pull/4099)) and documented eager-mode findings across [`google-pytorch/torch_tpu#6127`](https://github.com/google-pytorch/torch_tpu/issues/6127) and [`huggingface/transformers#50267`](https://github.com/huggingface/transformers/pull/50267).

![TorchTPU Doctor: Agent Skill & Performance Profiler for PyTorch on Cloud TPUs](/assets/images/opt/torchtpu-doctor-cover.jpg)

*TorchTPU Doctor: static AST linting, live `TorchDispatchMode` profiling, and runtime patches for native PyTorch (`torch_tpu`) on Google Cloud TPUs.*

---

## 1. From `PyTorch/XLA` Ceremony to Native `torch_tpu`

At PyTorch Conference 2026, Google and Meta's PyTorch team open-sourced **[TorchTPU](https://github.com/google-pytorch/torch_tpu)** (`torch_tpu`), a native PyTorch backend for Google Cloud TPUs ([Google Cloud announcement](https://cloud.google.com/blog/topics/ai-infrastructure/torchtpu-is-now-open-source-run-native-pytorch-on-tpus) · [PyTorch technical blog](https://pytorch.org/blog/introducing-torchtpu/) · [Cloud TPU docs](https://docs.cloud.google.com/tpu/docs/pytorch-on-tpu)).

Anyone who trained models on `PyTorch/XLA` a couple of years ago remembers the Lazy Tensor ceremony: `xm.xla_device()`, manual `xm.mark_step()` barriers at the end of every training step, and custom `ParallelLoader` wrappers. With `torch_tpu`, TPUs sit right alongside GPUs and CPUs behind first-class PyTorch APIs:

```python
import torch

device = torch.accelerator.current_accelerator()  # torch.device('tpu')
model = MyModel().to(device, dtype=torch.bfloat16)
compiled = torch.compile(model, backend="tpu", dynamic=False)
```

Naturally, the first thing I wanted to test was moving a standard Hugging Face `transformers` + `peft` LoRA supervised fine-tuning script (`Qwen/Qwen2.5-0.5B-Instruct`) onto a single Cloud TPU `v6e-1` (Trillium) VM to see how far *"runs out of the box"* goes in practice.

- **The good news:** The script ran end-to-end without throwing a single exception, and training loss decreased cleanly.
- **The catch:** `peft`'s device helper quietly tried to place my adapters on `'cpu'`. Once I pointed the run at `tpu:0`, step 0 finished in `41 ms`, while steps 1 through 5 stalled for **44 to 77 seconds each**. Worse, even after I bucketed batch shapes and removed `loss.item()` from my loop, every forward pass still stalled twice on hidden device-to-host boolean syncs inside `transformers`.

{% include figure-svg.html file="torchtpu-gpu-vs-tpu-contract.svg" title="Why Idiomatic CUDA Patterns Stall on Cloud TPU v6e" alt="Side-by-side comparison of idiomatic PyTorch LoRA execution on NVIDIA GPU (CUDA eager) vs. Cloud TPU v6e (native torch_tpu) across execution model, dynamic padding, scalar .item() syncs, and Hugging Face device helpers" caption="Why idiomatic CUDA PyTorch scripts hit silent performance cliffs on Cloud TPU <code>v6e</code>: whole-graph XLA compilation, PCIe sync flushes, and hardcoded vendor allowlists turn routine GPU patterns into multi-minute stalls." %}

To make these invisible hardware mismatches obvious to both human engineers and AI coding agents, I built **TorchTPU Doctor** (`torchtpu-doctor`):

- **GitHub Repository:** [github.com/jigyasa-grover/TorchTPU-Doctor](https://github.com/jigyasa-grover/TorchTPU-Doctor)
- **Executed Cloud TPU `v6e-1` Notebook:** [`notebooks/torchtpu_doctor_demo.ipynb`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/notebooks/torchtpu_doctor_demo.ipynb) ([Open in Google Colab](https://colab.research.google.com/github/jigyasa-grover/TorchTPU-Doctor/blob/main/notebooks/torchtpu_doctor_demo.ipynb))
- **Drop-In Agent Skill (`SKILL.md`):** [`.agents/skills/torchtpu-doctor/SKILL.md`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/.agents/skills/torchtpu-doctor/SKILL.md)
- **Upstream Contributions & Profiling:** [`huggingface/peft#4101`](https://github.com/huggingface/peft/issues/4101) ([`PR #4099`](https://github.com/huggingface/peft/pull/4099), merged) · [`google-pytorch/torch_tpu#6127`](https://github.com/google-pytorch/torch_tpu/issues/6127) · [`huggingface/transformers#50267`](https://github.com/huggingface/transformers/pull/50267)

{% include figure-svg.html file="torchtpu-doctor-benchmark.svg" title="Before vs. After TorchTPU Doctor on Cloud TPU v6e-1" alt="Before vs. after Qwen2.5-0.5B LoRA benchmarks on Cloud TPU v6e-1: host sync stalls drop from 18 to 0, 128-tile aligned matmuls rise from 0.0% to 63.8%, and compiled step latency drops from 47.3 s to 18.6 ms (2,537x faster)" caption="Cloud TPU <code>v6e-1</code> (<code>torch_tpu 0.2.0</code>, <code>Qwen2.5-0.5B-Instruct</code> LoRA, 6-step benchmark): applying <code>torchtpu-doctor</code> eliminates all 18 host sync stalls, lifts 128-tile aligned matmuls from 0.0% to 63.8% (99.9% FLOP-weighted MXU lane fill), and cuts compiled step latency from 47.3 s to 18.6 ms (2,537× faster)." %}

---

## 2. Reproducing the Baseline: A Standard GPU LoRA Script on `v6e-1`

Here is the starting baseline ([`examples/naive_lora_sft.py`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/examples/naive_lora_sft.py)). If you write PyTorch on CUDA, every single line in this file looks idiomatic:

```python
import torch
from peft import LoraConfig, get_peft_model
from peft.utils.other import infer_device
from transformers import AutoModelForCausalLM, AutoTokenizer

device = infer_device()  # Quietly returns 'cpu' on TorchTPU!
tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
base = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct", dtype=torch.bfloat16)
model = get_peft_model(base, LoraConfig(r=8, target_modules=["q_proj", "v_proj"])).to(device)
optimizer = torch.optim.AdamW(model.parameters(), lr=2e-4)
loss_history = torch.zeros(16, device=device)

for step, texts in enumerate(batches):
    # Pads only to this batch's longest prompt -> new (batch, seq) shape every step
    enc = tokenizer(texts, padding=True, truncation=True, max_length=256, return_tensors="pt").to(device)
    labels = enc["input_ids"].clone()
    labels[enc["attention_mask"] == 0] = -100

    optimizer.zero_grad()
    loss = model(input_ids=enc["input_ids"], attention_mask=enc["attention_mask"], labels=labels).loss
    loss.backward()
    optimizer.step()

    loss_history[step : step + 1] = loss.detach()
    print(f"step={step} loss={loss.item():.4f}")
```

When I ran this workload on a Cloud TPU `v6e-1` VM (`torch_tpu 0.2.0`, `PyTorch 2.15.0+cpu`, `libtpu 0.0.51`) under `torch.compile(model, backend="tpu", dynamic=False)` after warming up step 0, here is what printed to the terminal:

```text
  [before] step 0 | shape=(3, 27)    |     41.0 ms | loss=5.1908
  [before] step 1 | shape=(3, 39)    |  44447.5 ms | loss=6.0999
  [before] step 2 | shape=(3, 54)    |  44863.6 ms | loss=4.6766
  [before] step 3 | shape=(3, 70)    |  56005.1 ms | loss=5.6017
  [before] step 4 | shape=(3, 86)    |  61186.0 ms | loss=5.1932
  [before] step 5 | shape=(3, 141)   |  77369.2 ms | loss=4.6792

Before mean step time: 47318.7 ms/step
```

Nothing crashed, the gradients flowed, and yet the Trillium chip spent nearly five minutes grinding through six tiny mini-batches. Tracing what happened underneath surfaced **five distinct bottlenecks**.

---

## 3. Five Silent GPU-to-TPU Bottlenecks (and How to Fix Them)

### 3.1 Ecosystem Helpers Falling Back to `"cpu"` & `PrivateUse1` Gotchas (`TPU001`)

Core `transformers` already queries PyTorch's device-agnostic `torch.accelerator` API, so `Trainer` recognizes `"tpu"`. Several neighboring libraries in the Hugging Face ecosystem, however, still walk hardcoded `if/elif` vendor allowlists:

- **PEFT** (`src/peft/utils/other.py`): `infer_device()` checks `cuda`, `mps`, `mlu`, `xpu`, `npu`, and silently falls through to `"cpu"` on a TPU VM across internal `load_adapter`, `save_and_load`, `hotswap`, `loftq_utils`, `lorafa`, LoRA `variants`, and user scripts. I reported this upstream at [`huggingface/peft#4101`](https://github.com/huggingface/peft/issues/4101) and merged [`PR #4099`](https://github.com/huggingface/peft/pull/4099) so `infer_device()` checks `torch.accelerator.is_available()` before falling back to `"cpu"`.
- **SentenceTransformers** (`sentence_transformers/util/environment.py`): `get_device_name()` checks `cuda`, `mps`, `npu`, `xpu`, `hpu`, and returns `"cpu"`.
- **lm-evaluation-harness** (`lm_eval/models/huggingface.py`): `device_list` omits `"tpu"`, defaulting to `torch.device("cpu")`.

There is a second trap when you ask an LLM coding assistant how to detect a TPU: it almost always invents `torch.tpu.is_available()`. In `torch_tpu >= 0.2.0`, `torch.tpu.is_available()`, `device_count()`, and `synchronize()` are internal `PrivateUse1` backend hooks; user code should go through `torch.accelerator`:

```python
import torch

# Avoid: internal PrivateUse1 backend hook
# if torch.tpu.is_available(): ...

# Prefer: stable PyTorch accelerator API (or torchtpu_doctor.get_device())
device = (
    torch.accelerator.current_accelerator()
    if torch.accelerator.is_available()
    else torch.device("cpu")
)
```

---

### 3.2 Per-Step Host Syncs in `loss.item()` *and* Inside `transformers.masking_utils` (`TPU002`)

On CUDA, calling `loss.item()` every step for a tqdm bar barely registers. On TorchTPU, eager ops execute asynchronously (`Strict` eager dispatches op-by-op asynchronously; `DeferAndFuse` via `TORCH_TPU_DEFER_AND_FUSE=1` queues and fuses regions of ops before touching HBM). Asking Python for a scalar via `.item()`, `.cpu()`, or `torch.nonzero()` forces a device-to-host barrier. Python blocks until the TPU drains its queue and copies bytes over PCIe.

Instrumenting PyTorch's dispatcher on real TPU hardware revealed a deeper culprit. Even after deleting `loss.item()` from my 6-step `Qwen2.5-0.5B` loop on `v6e-1`, `TorchDispatchMode` still caught **12 `aten::_local_scalar_dense` host syncs** (2 per step). Printing the Python traceback inside `__torch_dispatch__` pointed straight into `transformers/masking_utils.py`:

```text
SYNC_OP: aten::_local_scalar_dense [('tpu:0', (), 'torch.bool')]
  File ".../transformers/masking_utils.py", line 496, in sdpa_mask
    if allow_is_causal_skip and _ignore_causal_mask_sdpa(
  File ".../transformers/masking_utils.py", line 271, in _ignore_causal_mask_sdpa
    if (q_length == 1 or kv_length == q_length) and (padding_mask is None or fast_all(padding_mask)):
```

`_ignore_causal_mask_sdpa` calls `fast_all(padding_mask)` (`tensor.sum() == tensor.numel()`) twice per forward pass to check whether CUDA FlashAttention can skip an explicit 4D causal mask. Because `is_tracing(padding_mask)` evaluates to `False` on eager `tpu:0` tensors, **every forward pass stalled twice waiting on a `torch.bool` readback from TPU HBM to CPU Python.**

**The Fix:** `torchtpu_doctor.patch_hf_tpu()` patches `peft` and `sentence-transformers` device detection in memory. It also short-circuits `_ignore_causal_mask_sdpa` to `False` when `padding_mask.device.type == "tpu"` (the exact branch `transformers` already takes during tracing), while training loops accumulate detached scalar loss on device:

```python
import torchtpu_doctor as ttd

ttd.patch_hf_tpu()
# Patches in memory:
#   - peft.utils.other.infer_device -> returns 'tpu'
#   - sentence_transformers.util.environment.get_device_name -> returns 'tpu'
#   - transformers.masking_utils._ignore_causal_mask_sdpa -> skips TPU->CPU fast_all() sync

loss_sum = torch.zeros((), device=device, dtype=torch.float32)
for step, batch in enumerate(loader):
    loss = run_step(model, batch)
    loss_sum = loss_sum + loss.detach().float()  # stays on TPU HBM
    if (step + 1) % 50 == 0:
        print(f"step={step + 1} mean_loss={(loss_sum / 50).item():.4f}")
        loss_sum.zero_()
```

Eliminating those 12 hidden `transformers` syncs cut bucketed eager step latency in half (`456.5 ms/step` to `221.5 ms/step`, **2.06× faster**) and dropped host syncs from `18` to `0`. I opened **[`huggingface/transformers#50267`](https://github.com/huggingface/transformers/pull/50267)** and filed the full `v6e-1` ecosystem benchmark report in **[`google-pytorch/torch_tpu#6127`](https://github.com/google-pytorch/torch_tpu/issues/6127)**. Once maintainers confirmed that eager Python control-flow syncs are expected behavior and `torch.compile(backend="tpu")` is the intended zero-sync execution path, I closed `#50267` upstream. The short-circuit stays inside `torchtpu_doctor.patch_hf_tpu()` for faster eager debugging and warmup profiling.

---

### 3.3 Dynamic Batch Padding (`padding=True`), `8×128` MXU Tiles & Dummy-Row `NaN`s (`TPU003`)

`Qwen2.5-0.5B-Instruct` already has TPU-friendly projection dimensions (`hidden_size=896`, `intermediate_size=4864`, `vocab_size=151936`, all exact multiples of `128`). Yet `tokenizer(texts, padding=True)` pads each mini-batch only to *that batch's* longest sequence, yielding 6 distinct `(batch, seq)` shapes in 6 steps:

$$[(3, 27),\ (3, 39),\ (3, 54),\ (3, 70),\ (3, 86),\ (3, 141)]$$

Under `torch.compile(model, backend="tpu", dynamic=False)`, every unseen shape misses TorchTPU's graph cache and triggers a fresh full-graph StableHLO compilation (`44.4–77.4 s`). Ragged dimensions also under-utilize the TPU Matrix Multiply Unit's native $$(8 \times 128)$$ systolic tiles:

$$\text{Tile Fill}(M, N) = \frac{M}{\lceil M / 8 \rceil \cdot 8} \times \frac{N}{\lceil N / 128 \rceil \cdot 128}$$

**The Fix:** Bucket sequence lengths to fixed multiples of `128`, and pad ragged batch sizes to multiples of `4` or `8` with `labels = -100`. One subtle numerical trap shows up immediately on `v6e-1`: if a dummy padded row carries an all-zero `attention_mask`, SDPA softmax backward produces $$0 \times \text{NaN} = \text{NaN}$$ gradients. Keep token `0` unmasked (`attention_mask[:, 0] = 1`) while leaving all `labels = -100`. Attention backward stays finite with zero impact on loss or parameter updates:

```python
collator = ttd.TileAlignedCollator(
    pad_to_multiple_of=128,
    buckets=(128, 256, 512, 1024),
    pad_token_id=tokenizer.pad_token_id,
    pad_batch_to_multiple_of=4,
)
# Those 6 ragged batches now map cleanly to 2 static shapes: [(4, 128), ..., (4, 256)]
```

---

### 3.4 Partial-Slice In-Place Writes & XLA Buffer Donation (`TPU004`)

Under the hood, XLA StableHLO operates on immutable functional tensors and relies on **buffer donation** to make PyTorch mutations zero-copy in HBM. Writing into a partial slice view whose backing `UntypedStorage` is larger than the slice lowers to a `dynamic-update-slice` scatter that can copy the entire backing buffer whenever XLA cannot prove alias uniqueness:

```python
# Avoid inside compiled steps / hot loops: mutates a slice view of a larger storage buffer
loss_history[step : step + 1] = loss.detach()

# Prefer: out-of-place tensor ops (`torch.where` / `torch.cat`) or scalar device accumulation
loss_sum = loss_sum + loss.detach().float()
```

---

### 3.5 `float64` Casts, `Precision.HIGHEST`, and Non-Unit Minor Strides (`TPU005`)

TPU Matrix Multiply Units (MXUs) natively run `bfloat16` multiplication with `float32` accumulation (`Precision.DEFAULT`), while the Vector Processing Unit (VPU) handles IEEE-754 `float32`. Casting tensors to `float64` (`.double()`) bypasses fast native MXU paths. When a numerically sensitive layer genuinely requires higher `float32` matmul precision, scope `torch.tpu.precision` locally instead:

```python
# Avoid: float64 falls off the fast MXU path
# logits = logits.double()

# Prefer: float32 / bfloat16, scoping Precision.HIGHEST only where numerically required
logits = logits.float()
if device.type == "tpu":
    with torch.tpu.precision(torch.tpu.Precision.HIGHEST):
        ...
```

Similarly, operating on non-contiguous 3D+ views whose innermost dimension is not unit-strided (`stride[-1] != 1`) can force physical HBM relayout copies across `(8, 128)` tiles.

---

## 4. Inside the `torchtpu-doctor` Architecture

Rather than leaving these lessons as a static checklist, I packaged them into a lightweight ~885-line Python toolkit ([`src/torchtpu_doctor/`](https://github.com/jigyasa-grover/TorchTPU-Doctor/tree/main/src/torchtpu_doctor)) spanning four layers of the developer workflow:

{% include figure-svg.html file="torchtpu-doctor-architecture.svg" title="Four-Layer TorchTPU Doctor Pipeline (~885 LOC)" alt="Four-layer TorchTPU Doctor architecture: Agent Skill SKILL.md, zero-dependency AST scanner, live TorchDispatchMode warmup guard, and runtime patch kit feeding an 18.6 ms/step compiled TPU loop" caption="The four-layer <code>torchtpu-doctor</code> workflow: shift TPU idioms left with <code>SKILL.md</code> and zero-dependency AST linting, verify real third-party dispatch during 2–6 warmup steps, and lock in static 128-tile buckets before <code>torch.compile(backend='tpu')</code>." %}

### 4.1 Zero-Dependency Static AST Scanner (`torchtpu-doctor scan`)

[`scan.py`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/src/torchtpu_doctor/scan.py) walks Python ASTs using only the Python standard library. You can lint training scripts locally or in CI (`--strict`, `--json`, `# noqa: TPU002`) in milliseconds without installing PyTorch or spinning up a TPU VM:

| Rule | Detects | Recommended fix |
| :--- | :--- | :--- |
| `TPU001` | `.cuda()`, `'cuda'`/`'nccl'` literals, internal `torch.tpu.is_available()`, unpatched `peft` / `sentence-transformers` helpers | Use `get_device()` / `torch.accelerator.*` and call `patch_hf_tpu()` |
| `TPU002` | `.item()`, `.cpu()`, `.numpy()`, `.tolist()`, or `synchronize()` inside loops / `forward()` | Accumulate detached scalars on device; read `.item()` on log intervals |
| `TPU003` | `padding=True` without `pad_to_multiple_of=128`; hot-path `nonzero()` / `unique()` / `masked_select()` | Use `TileAlignedCollator` (`pad_to_multiple_of=128`) and fixed-shape `torch.where` |
| `TPU004` | In-place slice assignment (`buf[i:i+1] = x`) inside loops / `forward()` | Prefer out-of-place ops under `torch.compile(backend="tpu")` to preserve buffer donation |
| `TPU005` | `torch.float64` / `.double()` casts and manual `.as_strided()` views | Use `bfloat16` or `float32` (`torch.tpu.Precision.HIGHEST` if needed) and unit minor strides |
| `TPU006` | Legacy `torch_xla` imports (`xm.xla_device()`, `xm.mark_step()`) | Migrate to native `device="tpu"` and `torch.compile(model, backend="tpu", dynamic=False)` |
| `TPU007` | `torch.autograd.grad(..., create_graph=True)` inside loops / `forward()` (chains higher-order graphs across steps, causing quadratic StableHLO compilation/HBM growth) | Pass `create_graph=False` and `.detach()` loop-carried state, or use `torch.func.jvp(torch.func.grad(fn), ...)` for static-shape HVPs |

Running `torchtpu-doctor scan` against our baseline script flags all four static issues immediately:

```text
$ torchtpu-doctor scan examples/naive_lora_sft.py
naive_lora_sft.py:12: TPU001 `peft.utils.other.infer_device()` omits 'tpu' and falls back to 'cpu' -> call `patch_hf_tpu()` at startup or use `get_device()`
naive_lora_sft.py:43: TPU003 `padding=True` without `pad_to_multiple_of=128` causes per-batch XLA recompiles -> pass `pad_to_multiple_of=128` or use `TileAlignedCollator`
naive_lora_sft.py:77: TPU004 in-place slice write inside loop/forward can break XLA buffer donation -> prefer out-of-place `torch.where` / `torch.cat` under `torch.compile(backend='tpu')`
naive_lora_sft.py:78: TPU002 `.item()` in hot path flushes TorchTPU deferred fusion queue -> accumulate tensors on device and read `.item()` only on log steps

Found 4 potential TorchTPU issue(s).
```

### 4.2 Live `TorchDispatchMode` Warmup Profiler (`with ttd.tpu_doctor():`)

Static linting catches anti-patterns in your own files. [`guard.py`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/src/torchtpu_doctor/guard.py) goes further by subclassing PyTorch's `TorchDispatchMode` to inspect every ATen op dispatched across 2 to 6 warmup steps, including ops triggered deep inside third-party packages:

```python
from torch.utils._python_dispatch import TorchDispatchMode

class _Mode(TorchDispatchMode):
    def __torch_dispatch__(self, func, types, args=(), kwargs=None):
        parent._record(torch, func, args, kwargs or {})
        return func(*args, **kwargs)
```

Across `doc.step()` boundaries, `_record` audits `aten::_local_scalar_dense` / `.to("cpu")` host syncs, partial-slice storage writes, broken minor strides, and FLOP-weighted `8×128` MXU tile fill. It also compares each step's `frozenset` of `(op, input_shapes)`. Once batches are bucketed, Transformers with heterogeneous `q_proj`, `k_proj`, `gate_proj`, and `lora_A`/`B` shapes cleanly report `0` dynamic ops.

Here is the real `v6e-1` dispatch audit before and after applying `torchtpu-doctor`:

```text
torchtpu-doctor [before:naive_lora] (6 steps, 27714 ops, 70668.4 ms)
  host syncs (.item/.cpu) : 18
  dynamic shape ops       : 2
  partial-slice writes    : 6
  strided 3D+ view ops    : 0
  128-aligned matmuls     : 0/1590 (98.8% MXU lane fill)

torchtpu-doctor [after:tpu_aligned_lora] (6 steps, 27648 ops, 1329.3 ms)
  host syncs (.item/.cpu) : 0
  dynamic shape ops       : 0
  partial-slice writes    : 0
  strided 3D+ view ops    : 0
  128-aligned matmuls     : 1014/1590 (99.9% MXU lane fill)
  status: clean (ready for torch.compile(backend='tpu'))
```

### 4.3 Agent Skill (`SKILL.md`) for AI Coding Assistants

Because frontier coding models were trained heavily on older `torch_xla` repositories, prompting an agent to *"port this PyTorch script to Cloud TPU"* almost always produces legacy `import torch_xla.core.xla_model as xm` and `xm.mark_step()` code. Dropping [`.agents/skills/torchtpu-doctor/SKILL.md`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/.agents/skills/torchtpu-doctor/SKILL.md) into `.agents/skills/` (Google Antigravity) or `.claude/skills/` (Claude Code) equips the agent with native `torch_tpu` idioms (`torch.accelerator`, `patch_hf_tpu()`, `TileAlignedCollator`, `backend="tpu"`) from the very first prompt.

---

## 5. Putting It All Together: The `18.6 ms/step` TPU LoRA Loop

Combining persistent Tier-3 compilation caching, `patch_hf_tpu()`, `TileAlignedCollator`, warmup auditing, and static `torch.compile(backend="tpu")` ([`examples/tpu_lora_sft.py`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/examples/tpu_lora_sft.py)):

```python
import torch
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer
import torchtpu_doctor as ttd

# 1. Configure persistent Tier-3 disk cache before TPU init & patch HF helpers
ttd.enable_tpu_cache("/tmp/torchtpu_cache")
ttd.patch_hf_tpu()
device = ttd.get_device()

tokenizer = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
base = AutoModelForCausalLM.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct", dtype=torch.bfloat16)
base.config.use_cache = False
model = get_peft_model(
    base, LoraConfig(r=8, lora_alpha=16, target_modules=["q_proj", "v_proj"], task_type="CAUSAL_LM")
).to(device)

# 2. Bucket sequence lengths to 128-multiples and batch size to 4-multiples
collator = ttd.TileAlignedCollator(
    pad_to_multiple_of=128,
    buckets=(128, 256),
    pad_token_id=tokenizer.pad_token_id,
    pad_batch_to_multiple_of=4,
)
optimizer = torch.optim.AdamW(model.parameters(), lr=2e-4)

# 3. Audit warmup steps under TorchDispatchMode before compiling
with ttd.tpu_doctor("lora_audit") as doc:
    for batch in warmup_batches:
        optimizer.zero_grad(set_to_none=True)
        loss = model(**batch).loss
        loss.backward()
        optimizer.step()
        doc.step()
print(doc.result.format_text())

# 4. Compile outside TorchDispatchMode, warm static buckets once, and defer .item()
compiled_model = torch.compile(model, backend="tpu", dynamic=False)
loss_sum = torch.zeros((), device=device, dtype=torch.float32)

for batch in aligned_batches:
    optimizer.zero_grad(set_to_none=True)
    loss = compiled_model(**batch).loss
    loss.backward()
    optimizer.step()
    loss_sum = loss_sum + loss.detach().float()

torch.accelerator.synchronize()
print(f"mean_loss={(loss_sum / len(aligned_batches)).item():.4f}")
```

---

## 6. End-to-End Benchmarks on Cloud TPU `v6e-1`

Full executed cell outputs are preserved in [`notebooks/torchtpu_doctor_demo.ipynb`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/notebooks/torchtpu_doctor_demo.ipynb):

| Metric | Before (Naive GPU Port) | After (`torchtpu-doctor`) |
| :--- | :--- | :--- |
| `peft.utils.other.infer_device()` | `'cpu'` | `'tpu'` |
| Unique `(batch, seq)` shapes (6 steps) | `6` (`(3, 27)` .. `(3, 141)`) | `2` (`(4, 128)`, `(4, 256)`) |
| Host sync stalls (`aten::_local_scalar_dense`) | `18` (`3` / step) | `0` |
| Dynamic-shape ATen ops | `2` | `0` |
| Partial-slice storage writes | `6` | `0` |
| 128-tile aligned matmuls | `0 / 1590 (0%)` | `1014 / 1590 (64%)` |
| FLOP-weighted MXU lane fill | `98.8%` | **`99.9%`** |
| Eager 6-step audit wall time | `70,668 ms` | `1,329 ms` (**53.2× faster**) |
| `torch.compile(backend="tpu")` step time | `47,318.7 ms/step` | **`18.6 ms/step` (2,537× faster)** |

*(Why `1014 / 1590` aligned matmuls instead of `1590 / 1590`? Every base `Qwen2.5-0.5B` projection and `lm_head` matmul is 100% 128-tile aligned once `batch * seq` reaches `512` or `1024`. The remaining 576 matmuls across 6 steps are the intentionally low-rank `r=8` LoRA adapter projections, which account for ~0.1% of total FLOPs.)*

Breaking the timings down rung by rung shows exactly where every speedup comes from:

| Configuration on Cloud TPU `v6e-1` | Mean latency | What happens under the hood |
| :--- | :--- | :--- |
| **1. Naive eager** (`padding=True`, `loss.item()`) | `11,778.1 ms/step` | Every new `(3, seq)` shape triggers fresh op compilations + 3 host syncs/step. |
| **2. Bucketed eager** (`TileAlignedCollator`, deferred loss) | `456.5 ms/step` | Static `(4, 128)` / `(4, 256)` buckets eliminate shape drift, still stalling twice/step inside `transformers`. |
| **3. Clean eager** (`+ patch_hf_tpu()`) | `221.5 ms/step` | Short-circuiting `_ignore_causal_mask_sdpa` boolean readbacks cuts eager step time in half (`0` host syncs). |
| **4. Naive `torch.compile(backend="tpu", dynamic=False)`** | `47.3 s/step` (`47,318.7 ms`) | Step 0 runs in `41.0 ms` (warmed), then steps 1–5 each pay `44.4–77.4 s` full-graph StableHLO recompiles. |
| **5. Clean `torch.compile(backend="tpu", dynamic=False)`** | **`18.6 ms/step`** | Whole-step compiled graph (**11.9× faster** than clean eager), persisted across restarts via `TORCH_TPU_TIER3_COMPILATION_CACHE_ROOT`. |

---

## 7. Upstream Ecosystem Contributions (`peft`, `transformers`, `torch_tpu`)

Building `torchtpu-doctor` and running live `TorchDispatchMode` audits on a Cloud TPU `v6e-1` VM surfaced genuine ecosystem gaps in first-party libraries, not just user-script mistakes. `torchtpu_doctor.patch_hf_tpu()` patches these in memory so existing `pip` installs run cleanly today. I also contributed fixes and hardware reproductions upstream:

| Upstream repository | Contribution & status | Root cause caught by `torchtpu-doctor` | Measured impact on Cloud TPU `v6e-1` |
| :--- | :--- | :--- | :--- |
| **[`huggingface/peft#4101`](https://github.com/huggingface/peft/issues/4101)** · **[`PR #4099`](https://github.com/huggingface/peft/pull/4099)** | **Issue + PR (Merged):** *Support `torch.accelerator` backends (e.g., `torch_tpu`) in `infer_device()`* | `peft.utils.other.infer_device()` walked `cuda`, `mps`, `mlu`, `xpu`, `npu` and silently fell through to `"cpu"` across `load_adapter`, `save_and_load`, `hotswap`, LoRA helpers, and user scripts on `PrivateUse1` (`device="tpu"`). Added `torch.accelerator.is_available()` fallback + CI unit tests. | Merged upstream; routes auto-detected setups and adapter loads to `'tpu'` instead of silent host `'cpu'` fallback on Cloud TPU VMs. |
| **[`google-pytorch/torch_tpu#6127`](https://github.com/google-pytorch/torch_tpu/issues/6127)** | **Issue:** *[Ecosystem / Hugging Face] Silent host syncs in `transformers.masking_utils` & CPU fallback in `peft` on `torch_tpu 0.2.0`* | Documents both Hugging Face `PrivateUse1` ecosystem bottlenecks, `TorchDispatchMode` stack traces, and reproducible `Qwen2.5-0.5B-Instruct` LoRA timings on `v6e-1` (`torch_tpu 0.2.0`, `libtpu 0.0.51`). | Coordinated across maintainers; confirmed `torch.compile(backend="tpu")` is the recommended zero-sync execution path. |
| **[`huggingface/transformers#50267`](https://github.com/huggingface/transformers/pull/50267)** | **PR (Closed; retained in `patch_hf_tpu()`):** *[Masking] Avoid device-to-host sync in `_ignore_causal_mask_sdpa` on TPU* | `_ignore_causal_mask_sdpa` calls `fast_all(padding_mask)` twice per eager forward pass, firing 2 blocking `aten::_local_scalar_dense` (`torch.bool`) TPU-to-CPU transfers per step. Closed upstream after maintainers confirmed eager control-flow syncs are expected and `torch.compile(backend="tpu")` avoids them. | Cuts bucketed eager LoRA debugging latency **2.06×** (`456.5 ms/step` → **`221.5 ms/step`**; `12 → 0` host syncs) via `torchtpu_doctor.patch_hf_tpu()`. |

---

## 8. Practical Caveats, XProf Traces & Multi-Chip Scale-Out

Two engineering boundaries shape how `torchtpu-doctor` fits into larger Cloud TPU workflows: wrap only 2 to 6 eager warmup steps in `TorchDispatchMode`, and pair single-chip hygiene with XProf and collective profiling when scaling across multi-chip pods.

1. **Wrap warmup steps only, not full training epochs:** `TorchDispatchMode` intercepts every ATen call in Python. Wrap 2 to 6 eager warmup steps inside `with ttd.tpu_doctor():`, verify `status: clean`, and exit the context manager before calling `torch.compile(model, backend="tpu", dynamic=False)`.
2. **Verify single-chip hygiene before multi-chip scale-out:** `torchtpu-doctor` targets single-chip XLA compilation stability, host-device sync elimination, and MXU tile occupancy. Once single-chip step time is flat, move to hardware-level profiling and multi-chip sharding.

### 8.1 From Warmup Guard to Full XProf Traces

Once `torchtpu-doctor` confirms zero host syncs and static bucket shapes, capture an **XProf** trace across 3 to 5 steady-state compiled steps to inspect HLO op breakdowns, MXU utilization, and host-to-device input queues in TensorBoard:

```python
import torch

with torch.profiler.profile(
    activities=[torch.profiler.ProfilerActivity.CPU, torch.profiler.ProfilerActivity.XPU]
    if hasattr(torch.profiler.ProfilerActivity, "XPU")
    else [torch.profiler.ProfilerActivity.CPU],
    on_trace_ready=torch.profiler.tensorboard_trace_handler("/tmp/tpu_xprof_logs"),
) as prof:
    for step, batch in enumerate(steady_batches[:5]):
        loss = compiled_model(**batch).loss
        loss.backward()
        optimizer.step()
        optimizer.zero_grad(set_to_none=True)
        prof.step()
```

Forward port `9009` over SSH from your Cloud TPU VM (`gcloud compute tpus tpu-vm ssh <tpu-name> --zone=<zone> -- -L 9009:localhost:9009`) and launch `tensorboard --logdir=/tmp/tpu_xprof_logs --port 9009` (with `tensorboard-plugin-profile` installed) to open the **Trace Viewer** and **Roofline** panels. Idle white gaps between XLA execution blocks immediately reveal lingering input-pipeline stalls or host syncs.

### 8.2 Single-Chip (`v6e-1`) vs. Multi-Chip Pod (`v6e-4` / `v6e-8`) Checklist

Scaling LoRA or full fine-tuning beyond a single chip introduces ICI collective communication alongside single-chip compiler discipline:

| Workflow Stage | Single-Chip (`v6e-1`) | Multi-Chip Pod (`v6e-4` / `v6e-8`+) |
| :--- | :--- | :--- |
| **Static hygiene & syncs** | `torchtpu-doctor scan` + `with ttd.tpu_doctor():` warmup guard (`0` host syncs). | Same single-chip gate on rank 0 before launching distributed workers. |
| **Shape & cache stability** | `TileAlignedCollator` (`128`-tile buckets) + `TORCH_TPU_TIER3_COMPILATION_CACHE_ROOT`. | Identical static local batch shapes per chip + shared GCS or persistent disk cache. |
| **Parallelism & sharding** | Single-device `torch.compile(model, backend="tpu", dynamic=False)`. | `torch.distributed` (`DTensor` / FSDP) sharding base weights while ring-reducing LoRA gradients over ICI. |
| **Deep profiler** | `TorchDispatchMode` op table + wall-clock step timer (`18.6 ms/step`). | `XProf` / TensorBoard Trace Viewer verifying compute-to-collective overlap and MFU. |

---

## 9. Try It Out & References

Install directly from GitHub and run the static scanner or self-contained dispatch demo on any machine:

```bash
pip install git+https://github.com/jigyasa-grover/TorchTPU-Doctor.git
torchtpu-doctor scan path/to/your/repo
torchtpu-doctor demo
```

- **GitHub Repository:** [github.com/jigyasa-grover/TorchTPU-Doctor](https://github.com/jigyasa-grover/TorchTPU-Doctor)
- **Colab / Cloud TPU `v6e-1` Notebook:** [`notebooks/torchtpu_doctor_demo.ipynb`](https://colab.research.google.com/github/jigyasa-grover/TorchTPU-Doctor/blob/main/notebooks/torchtpu_doctor_demo.ipynb)
- **Before & After Sample Scripts:** [`examples/naive_lora_sft.py`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/examples/naive_lora_sft.py) and [`examples/tpu_lora_sft.py`](https://github.com/jigyasa-grover/TorchTPU-Doctor/blob/main/examples/tpu_lora_sft.py)
- **Upstream PRs & Ecosystem Reports:**
  - [`huggingface/peft#4101`: `infer_device()` returns `"cpu"` on `torch.accelerator` backends (`torch_tpu`)](https://github.com/huggingface/peft/issues/4101) · [`PR #4099` (Merged)](https://github.com/huggingface/peft/pull/4099)
  - [`google-pytorch/torch_tpu#6127`: Silent host syncs in `transformers.masking_utils` & CPU fallback in `peft` on `torch_tpu 0.2.0`](https://github.com/google-pytorch/torch_tpu/issues/6127)
  - [`huggingface/transformers#50267`: Avoid device-to-host sync in `_ignore_causal_mask_sdpa` on TPU (Closed; `torch.compile(backend="tpu")` recommended)](https://github.com/huggingface/transformers/pull/50267)
- **Further Reading:**
  - [TorchTPU is now open source: Run native PyTorch on TPUs (Google Cloud Blog, PyTorch Conference 2026)](https://cloud.google.com/blog/topics/ai-infrastructure/torchtpu-is-now-open-source-run-native-pytorch-on-tpus)
  - [Introducing TorchTPU (PyTorch Blog)](https://pytorch.org/blog/introducing-torchtpu/)
  - [PyTorch on Cloud TPU Documentation](https://docs.cloud.google.com/tpu/docs/pytorch-on-tpu)
  - [`google-pytorch/torch_tpu` GitHub Repository](https://github.com/google-pytorch/torch_tpu)

---

Hope you enjoyed this deep dive; check out the complete toolkit, Agent Skill, and benchmark notebook on [GitHub](https://github.com/jigyasa-grover/TorchTPU-Doctor) 🩺

<pre class="wp-block-preformatted">
Huge thanks to Google, Google Cloud, and the Google ML Developer Programs &amp; Cloud TPU teams for organizing #TorchTPUSprint and generously providing the Cloud TPU compute resources for these benchmarks.
Google Cloud credits are provided for this project✨
#BuildWithAI #BuildWithTPU #TorchTPU #TorchTPUSprint #PyTorch #GoogleCloud
</pre>
