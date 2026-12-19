# ml

training, evals, interpretability and serving. tools only: how to seed a run or lay out a checkpoint is judgment for the project, not a pick.

kept elsewhere, not repeated here: [uv, ruff, ty and modal](python.md), [tigris](ops.md) for checkpoints and artifacts, [openrouter](ai.md), [genesis, lerobot and rerun](../hardware/robotics.md).

entries marked "not yet tried here" were chosen from their docs on 2026-12-05. the first real use decides whether they stay.

## core

### [pytorch](https://pytorch.org)
the framework. own the training step as an ordinary function, so one line of the algorithm can change without finding the right callback.
- **watch out**: `torch.compile` on a function that is many small tensor operations (a physics step, a rules update) fuses them into a few kernels. in rally a ball step went from 1.5 ms to 0.1 ms with the same answers. three things it needs: tensors in and out with fixed shapes (do the work for every row and keep the answer where it is wanted, instead of picking rows out); no comparing a tensor with an `Enum`, which silently becomes `False`; and time it with `torch.cuda.synchronize()` around the piece, or the profiler bills the wait to whatever runs next.
- **not this**: lightning, the hugging face trainer, or jax for anything that has to meet the rest of this layer.
- **shipped in**: catan-cle

### [tyro](https://brentyi.github.io/tyro)
experiment config: one typed dataclass is the command line, the defaults, the help text and the record of what ran. write the resolved values into the run directory.
- **reach for it when**: anything with hyperparameters. [typer](python.md) is still the pick for a tool with commands.
- **watch out**: used for real on 2026-12-05 (1.0.17, [athanor's rally](https://github.com/tetraslam/athanor/tree/master/builds/rally)): nested dataclasses become flags with dots (`--hyper.lr 1e-4`), a `Literal` becomes a choice, and a field's docstring becomes its help. `dataclasses.asdict` of the same object is the config snapshot. for a path with no flag, `tyro.conf.Positional[str]`.
- **not this**: hydra, yaml plus flags, lists of `key=value` strings in a source file.

### jsonl, then parquet, read with [polars](https://pola.rs)
results and experiment tracking. each run appends to a `metrics.jsonl`, finished runs are compacted to parquet, and polars reads across all of them. an agent can compare runs from the files, with no service and no dashboard.
- **reach for it when**: every run, and every eval that scores examples one by one.
- **watch out**: the files are the contract. the [polars cli](https://pola.rs/posts/announcing-agentic-polars-cli/) (sql over files from the shell, `uv tool install polars-cli`) is days old and only a convenience on top.
- **not this**: wandb, mlflow, tensorboard, clearml.

### [marimo](https://marimo.io)
notebooks that are plain python files, for looking at results and activations. paid runs stay behind a command, never under a slider.
- **not this**: jupyter.

### [torch.profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html), read with [perfetto](https://perfetto.dev/docs/analysis/trace-processor)
profiling. torch.profiler ties gpu kernel time back to the pytorch op that launched it and exports a trace; perfetto's trace processor answers sql over that trace, so an agent returns a ranked table instead of a screenshot.
- **watch out**: not yet tried here. profile a short window, and keep compile and warm-up out of it.

### [einops](https://einops.rocks)
named axis transforms in place of `view` and `permute` chains, so a reshape can be checked against the paper.

### [jaxtyping](https://docs.kidger.site/jaxtyping) + [beartype](https://github.com/beartype/beartype)
tensor shapes and dtypes in the signature, checked when the function runs. works on torch tensors despite the name.
- **reach for it when**: the boundaries of a model, where a wrong shape would otherwise travel.
- **watch out**: not yet tried here.

## compute

### [sf autoresearch](https://autoresearch.sfcompute.com)
sf compute's platform for agent-driven ml, for what one modal function doesn't cover: a whole node kept for hours, sweeps, clusters with infiniband. driven by the `autor` cli (`autor node create --chip h100 --wait`, `autor run <node> -- <command>`) or its mcp server, which is named givemeanode.
- **reach for it when**: a job needs a node of its own for long enough that per-second serverless stops making sense.
- **watch out**: not yet tried here. it is prepaid, and a stopped node keeps its disk until it is removed.

### [hugging face hub](https://huggingface.co/docs/hub)
released models, adapters and datasets. download by full commit revision, never by branch.

## training

### [miles](https://github.com/radixark/miles)
rl post-training at multi-gpu scale with full control: megatron for training, sglang for rollouts, your own rollout code between them.
- **reach for it when**: the experiment needs the whole stack in hand.
- **watch out**: distributed debugging is yours. v0.2.0, 2026-11-12.
- **shipped in**: catan-cle

### [spindle](https://github.com/modal-labs/spindle)
modal's tinker-compatible training server, deployed into your own modal workspace. you write the loop (`forward_backward`, `optim_step`, sample) and it runs lora training on a miles backend, billed as modal compute.
- **reach for it when**: testing an algorithm or a reward without operating the trainer.
- **watch out**: not yet tried here. v0.1.10.
- **not this**: a hosted training api billed per token (tinker, river, fireworks).

### [verifiers](https://github.com/PrimeIntellect-ai/verifiers)
environments for llms: a task set, a harness and a runtime, defined once and used both to evaluate a model and to train it.
- **reach for it when**: a task that will be trained on, or shared. published environments live on prime intellect's environments hub.
- **reach for it when**: generating training data. run a strong model through the environment, keep the rollouts that score well, and that is the dataset. no separate pipeline tool.
- **watch out**: not yet tried here. pin it: the package is 0.5 while the interface is called v1.

### [prime-rl](https://github.com/PrimeIntellect-ai/prime-rl)
the trainer for verifiers environments, run on your own gpus: rollouts, training, weight sync and orchestration from one toml file.
- **watch out**: not yet tried here.

### [renderers](https://github.com/PrimeIntellect-ai/renderers)
turns a multi-turn rollout into exactly the tokens the model saw, instead of re-rendering a chat template and hoping it matches.
- **reach for it when**: any rl loop that trains on sampled conversations.
- **watch out**: not yet tried here.

## retrieval

### [lancedb](https://lancedb.com)
vector search as a library: embeddings sit next to the rows they describe, in files on disk or in a bucket, with no server.
- **reach for it when**: retrieval in a python project that has no convex. with convex, use its own vector search.
- **watch out**: not yet tried here.
- **not this**: a vector database running as a service.

## serving

### [vllm](https://docs.vllm.ai) and [sglang](https://docs.sglang.ai)
open-weight models on rented gpus. vllm by default; sglang for rollouts with shared prefixes and for speech models through sglang-omni.
- **watch out**: benchmark with real requests before switching between them.
- **not this**: text-generation-inference, which is archived.
- **shipped in**: catan-cle, tetrachat, tetravoice

### [llama.cpp](https://github.com/ggml-org/llama.cpp)
models on this machine: `llama serve` in router mode (on-demand load/unload, automatic VRAM/RAM fitting, built-in sidecar pulls for `mmproj` and speculative draft heads) or `llama cli`.
- **not this**: ollama, lm studio.

### [llmfit](https://github.com/AlexsJones/llmfit)
right-sizes local models and quants to this machine's GPU VRAM, memory bandwidth, and RAM (with MoE active-parameter accounting and CLI/TUI/JSON output for agents).
- **reach for it when**: picking what model and quant will fit and run fast on local hardware before pulling weights.

## evals

### [harbor](https://harborframework.com)
agent tasks graded in containers. a task is a directory (instruction, environment, tests that write a reward) and does not depend on harbor itself.
- **reach for it when**: the thing being measured is an agent doing work in a sandbox.

### [inspect ai](https://inspect.aisi.org.uk)
model-level evals: a dataset, a solver, scorers and a log with every example in it.
- **reach for it when**: comparing models, prompts, judges or interventions. [inspect-harbor](https://github.com/meridianlabs-ai/inspect_harbor) runs harbor tasks inside it.
- **shipped in**: catan-cle

### [inspect scout](https://meridianlabs-ai.github.io/inspect_scout)
reads transcripts from harbor, inspect and coding agents, runs scanners over them and writes parquet. one result format across every harness.
- **watch out**: not yet tried here, and young.

## interpretability

### [nnsight](https://nnsight.net) + [nnterp](https://github.com/ndif-team/nnterp)
read and overwrite a model's activations inside a traced forward pass. nnterp gives the same names for the same places across model families. [ndif](https://ndif.us) runs the same code on hosted models for free.
- **reach for it when**: steering, patching, probing. before hand-rolling hidden-state extraction again.
- **watch out**: not yet tried here. test what a hook returns on each new architecture.
- **not this**: transformerlens for new work.

### [repeng](https://github.com/vgel/repeng)
control vectors from contrasting prompts in a few lines, with gguf export for llama.cpp.
- **watch out**: quiet since 2025. a small tool, not a base to build on.

### [loom-mcp](https://github.com/lyramakesmusic/loom-mcp)
base-model writing as a tree an agent can drive: several short continuations, pick one, repeat.

## kernels

### [cute dsl](https://github.com/NVIDIA/cutlass)
gpu kernels with explicit layouts and tiling, in python. flashattention-4 is written in it.
- **reach for it when**: any custom kernel. models write the kernels, and they know cute better than the alternatives.
- **watch out**: not yet tried here. nvidia only.
- **not this**: thunderkittens, for the same reason.

## reinforcement learning

### [pufferlib](https://puffer.ai)
fast rl without llms: environments written in c with a cuda trainer.
- **reach for it when**: agents for games.
- **watch out**: not yet tried here. you write the environment its way; the python wrapper it used to be is gone.

## browser

### [jax-js](https://jax-js.com)
arrays, autodiff and jit in the browser on wasm and webgpu. for interactive numerical demos with no server.

### [transformers.js](https://huggingface.co/docs/transformers.js)
runs a supported model in the page: embeddings, speech, vision.

## voice

### [hex](https://anoma.ly/hex)
speech to text on the device. dictation is the app; `hex transcribe`, a local api and a typescript sdk give the same model to your own tools.

### [fish audio drama 3](https://huggingface.co/fishaudio/drama-3)
speech with a cloned voice: first audio in under 100 ms on an h200. run it on modal through sglang-omni, which it supports from launch.
- **watch out**: not yet run here. 35b parameters with 3b active: the int4 build is 22 gb, so it does not fit a 12 gb card.

## papers

### [alphaxiv](https://www.alphaxiv.org)
finding and reading papers, through its mcp server: search, passages from the pdf, the linked code.
