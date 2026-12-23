# agents

how the agents themselves are run, taught and connected. the web layer for ai features inside a product is [ai](ai.md).

### [opencode](https://opencode.ai)
the one interface to every agent and model. one background server owns all sessions, and the terminal, the web app and a phone are clients of it, so a session started at the desk is the same session on the phone. code mode lets the agent script many tool calls in one step, and subagents and automations are built in.
- **reach for it when**: always. new capability goes in as a skill, a plugin or an mcp server, not as a new app to talk to.
- **watch out**: machines (running tools on another computer from the same session) exist behind an experimental flag as of 2.4.5. wait for that instead of building a substitute.

### [dotagents](https://github.com/tetraslam/dotagents)
the whole setup of the agent used every day. it is kept as small and elegant as it can be, because it gets more use than anything else here. what's in it:
- a working agreement in `AGENTS.md`: how to act, a systems-design gate, and a work loop that doesn't end at the pull request.
- subagents on other model families (`astra`, `neon`, `fable`), plus `researcher`, `superagent` and `watcher`.
- plugins: `tell` (three verbs, `who`, `tell` and `claim`, for all cross-session work), `pr` (wait for checks, read and resolve review threads), `artifacts`, `gateway-routes`.
- mcp servers: context7, firecrawl, alphaxiv, linear, notion, github, x.
- skills: critique, distill-notes, tetracover, xurl, agent-browser.
- **reach for it when**: something should be true for every agent on every project. write it once here.
- **reach for it when**: designing any new agent, as one example. an agent should be made exactly for where it is deployed. that may or may not come out minimal: this one is, because of how much it is used, and another deployment can rightly be heavier.
- **watch out**: a plugin earns its place by adding knowledge or one verb. if it needs permission rules to be safe, the design is wrong.

### [exe.dev](https://exe.dev)
real virtual machines for agents: ssh in and you have root, they stay up, and they fork fast. a private computer an agent can keep, where a sandbox gets thrown away.
- **reach for it when**: an agent needs its own always-on machine, or a place to run something for other people without it living on the laptop.
- **shipped in**: computah

### [ntfy](https://ntfy.sh), through the `notify` skill
how an agent reaches the phone: a finished long job, a failure, something blocked on a decision.
- **reach for it when**: the work outlasts the attention. not for anything said in the chat already.

### sakuga
the media cli: `sakuga make` runs any image, video, audio or 3d model and writes the result to disk, `sakuga look` turns any media file into one picture an agent can read. everything else is ordinary code around those two verbs.
- **reach for it when**: any generated or edited media, and any time an agent has to check a video, a sound or a model it can't open.
- **watch out**: check the result with `look` before showing it. never open or play media for the user; give the path.

### [baku](https://github.com/anomalyco/baku)
agent-first headless blender: a warm daemon with cli (`ba`) and mcp that takes [psychoscript](#psychoscript) instead of arbitrary python, with exact snapshots and rollback.
- **reach for it when**: procedural 3d scenes, camera/lighting work, mesh inspection, or rendering inside blender without brittle python add-ons.
- **watch out**: not yet tried here.

### [agent-browser](https://github.com/vercel-labs/agent-browser)
a browser an agent drives from the shell: pages as accessibility snapshots with short element refs, so it clicks and types without guessing at pixels.
- **reach for it when**: testing a web app the way a person would, or a site with no api. headless and muted.

### [browse](https://github.com/anomalyco/browse)
lets an agent drive your real browser (your tabs, logins, and extensions) over mcp: Chromium-family via extension, and Firefox-family (including Zen) via WebExtension or WebDriver BiDi (beta), with clean handoff when a human needs to complete login/2fa/payment.
- **reach for it when**: a task needs your logged-in sessions or live tabs instead of a clean headless `agent-browser` profile.

### [terminal-control](https://github.com/anomalyco/terminal-control)
control, inspect, test, and capture real terminal apps (`termctrl` cli + mcp, backed by ghostty's terminal core), including screenshots and mp4 recordings.
- **reach for it when**: driving, testing, or recording a tui (`opentui` or any terminal app) the way `agent-browser` drives a web app.
- **watch out**: not yet tried here.

### [psychoscript](https://psychoscript.com)
a confined, resumable javascript bytecode vm with zero ambient i/o (no filesystem, network, process, or timers) — programs only reach the outside world through host functions you provide, and can pause, serialize to bytes, and resume later.
- **reach for it when**: running untrusted or model-generated code against a typed tool api, or keeping long-running agent/user scripts resumable across restarts.
- **watch out**: not yet tried directly outside opencode's code mode.

### [flue](https://flueframework.com)
a typescript framework for agents that live on a server: agents as files, durable sessions that resume after a crash, and channels (slack, github, discord, telegram, linear) built in. from the astro team, on the pi harness.
- **reach for it when**: the agent is a deployed product that people reach through a channel, not something driven from a terminal.
- **watch out**: bookmarked, not yet tried here. deploy it to railway, docker or plain node, all first-class targets, with exe.dev or modal for its sandboxes. cloudflare is one of its targets too, and is on the [never list](../rejected.md#never).
