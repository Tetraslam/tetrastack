<div align="center">

# tetrastack

**the libraries, tools, references, and rejections behind everything i build**

[stack](#the-stack) · [taste](taste.md) · [voice](voice.md) · [perf](perf.md) · [rejected](rejected.md) · [skill](SKILL.md)

</div>

every entry here has shipped in a real project ([parc](https://parc.rev.school), [tetraslam.world](https://tetraslam.world), tetravoice, and others) earned its place in my [taste collection](https://tetraslam.world/taste), or says plainly that it's not yet tried. it's written for agents first: point one at this repo and it builds the way i would.

## use it

ask your agent:

> build me a ____. use github.com/tetraslam/tetrastack for the stack and taste.

to make it permanent, install it as a skill. it then loads on its own whenever a project starts:

```sh
git clone https://github.com/tetraslam/tetrastack ~/Programming/tetrastack
ln -s ~/Programming/tetrastack ~/.agents/skills/tetrastack
```

the skill also handles the other direction. "add torph to tetrastack, it's the right way to morph text" files the entry in the right place, then commits and pushes it.

## the stack

| layer | default picks |
| --- | --- |
| [app](stack/app.md) | next 16 · vite outside next · pnpm · tailwind 4 · biome · zod · nuqs |
| [backend](stack/backend.md) | convex · convex-helpers rls · better auth · autumn · mppx · resend + react email · an errors table instead of sentry |
| [ai](stack/ai.md) | ai sdk + gateway · ai elements · @pierre/words · opentraces with outcomes · firecrawl |
| [ui](stack/ui.md) | ui sdk · shadcn on ui sdk or base ui · phosphor · cmdk · sonner · tiptap · dnd-kit · use-stick-to-bottom · hitbox · knobs |
| [motion](stack/motion.md) | motion · torph · paper shaders · vgpu · dither · dot matrix · conway |
| [content](stack/content.md) | @pierre/diffs · @pierre/trees · @pierre/highlights · shiki · katex · mermaid · unified |
| [ship](stack/ship.md) | vitest · convex-test · tear · react doctor · vercel + analytics |
| [native](stack/native.md) | rune · opentui · a local daemon on axum + sqlite · blitz · clap · tokio · clippy + rustfmt · nextest · blood (pre-alpha) |
| [python](stack/python.md) | uv · ruff · ty · pytest · hypothesis · modal · typer + rich · pydantic |
| [ml](stack/ml.md) | pytorch · tyro · jsonl + parquet + polars · marimo · miles · spindle · verifiers + prime-rl · vllm + sglang · harbor · inspect · nnsight · lancedb · hex · drama 3 |
| [agents](stack/agents.md) | opencode · dotagents · exe.dev · ntfy · sakuga · baku · agent-browser · browse · terminal-control · psychoscript · flue |
| [ops](stack/ops.md) | tailscale · 1password cli (deadbolt in waiting) · systemd user units · mercury · tigris · thermite |

each entry says what it is, when to reach for it, what to watch out for, and where it shipped.

## hardware

[hardware/](hardware/README.md) is the same idea for physical things: printed parts, circuit boards, firmware and robots. it's a starting list, and nothing in it has shipped yet.

## taste

[taste.md](taste.md) holds the constants every project keeps (hierarchy first, every state designed, nothing shifts), a dozen directions to choose from (warm paper, live dither, title card, kinetic menu, lens, painterly, hardware specimen, raw text, and more), the bar (three elements from my own work, down to the edge cases), and the references behind it all: pierre, gwern, nous, prime intellect, palladium, oxide, natural, persona 5, evangelion, kyoto animation, and more.

every project picks its own look in a [brief](brief.md) before any ui code, and studies it from the primary sources in [directions/](directions/), so nothing converges on one house style.

## effective perf

[perf.md](perf.md): perf is what the user feels. prefetch everything one click away, server-render the real first paint, no skeletons on fast loads, nothing moves, writes are optimistic. agent interfaces make the wait legible instead. references: mcmaster-carr, nextfaster, linear's sync engine, deepseek r1.

## voice

[voice.md](voice.md): how the words sound, chosen per project like the look is. it holds the rules every voice keeps and a list of voices in [voices/](voices/), each written from real samples. the first one is [discord](voices/discord.md), which is how i type.

## rejected

[rejected.md](rejected.md) lists tools i've retired (clerk, radix, lucide, prisma) and things i won't use (sentry, langfuse, fake-hacker monospace). an agent learns as much from these as from the picks.

## license

[mit](LICENSE)
