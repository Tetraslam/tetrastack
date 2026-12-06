# rejected

what not to reach for. read this before adding anything that isn't in [the stack](README.md#the-stack). if you add something anyway, say why.

## retired

used before and replaced. existing projects can keep these. new projects shouldn't.

| was | now | why |
| --- | --- | --- |
| clerk | better auth | better auth covers every case, including heavy multi-role apps, without a vendor dashboard |
| radix | base ui | shadcn's default since july 2026, built by the same people |
| lucide | phosphor | weights and fill states let icons match the type |
| framer-motion | motion | same library, new package |
| eslint + prettier | biome | one fast tool |
| prisma + postgres | convex | one backend for data, search, files, jobs, and realtime |
| npm, yarn | pnpm | |
| newsreader | source serif 4 | preferred the reading texture |
| streamdown | @pierre/words | much faster, one wasm core for react, server html and the terminal, and math without katex |
| jetbrains mono | commit mono | quieter, and reads less like an editor screenshot |
| polar | autumn | a great product, but every new thing listed for sale went through a compliance review |
| wandb, tensorboard | jsonl, parquet, polars | results an agent can read and compare from files, with no dashboard |
| yaml plus flags for experiment config | tyro on a typed dataclass | one definition is the command line, the defaults and the record of what ran |
| jupyter | marimo | notebooks as plain python files |
| pandas | polars | faster, and one engine from the shell to the notebook |
| mypy, pyright | ty | fast enough to run on every save |
| peft + trl scripts, verl | miles, spindle, prime-rl | one stack from a first test to multi-gpu runs |
| thunderkittens | cute dsl | models write the kernels, and they know cute better |
| hand-rolled hidden-state extraction | nnsight + nnterp | the same code on every model family |

## never

| what | why |
| --- | --- |
| sentry and other external error services | heavy. write errors to a convex table and show them in an admin tab |
| langfuse and most llm observability tools | bad trace uis. raindrop is the exception worth learning from. store opentraces in convex |
| cloudflare | won't use |
| php | slopware |
| unmaintained packages | slopware, however good they once were |
| raw html where shadcn has a component | inconsistent and inaccessible |
| inline styling everywhere | componentize, and pull values from tokens |
| fake-hacker monospace aesthetics | mono as a costume. it works when the content really is text for machines (pierre) or the product's voice (mintlify); otherwise be technical through clear hierarchy (oxide) |
| stock shadcn gray with no theme | the default theme is a starting point, not a design |
| gradient blobs, glassmorphism for its own sake, emoji in ui | generic ai-template look |
| "agents" without tools | an agent can always call tools and take multiple steps |
| google fonts over the network | self-host with fontsource |
| `pip install` | `uv add` |
| training apis billed per token (tinker, river, fireworks) | run spindle on modal instead |
| lightning, the hugging face trainer | own the training step as an ordinary function |
| hydra | tyro |
| ollama | llama.cpp, with a named file and explicit settings |
| a vector database running as a service | convex's vector search, or lancedb outside convex |
| standalone synthetic-data pipelines | generate data by running a model through a verifiers environment |
| mujoco and the simulators built on it | genesis |
| torchtune, text-generation-inference, brax, tensorzero | abandoned or archived |
