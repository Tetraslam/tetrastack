# agents

how the agents themselves are run, taught and connected. the web layer for ai features inside a product is [ai](ai.md).

### [opencode](https://opencode.ai)
the one interface to every agent and model. one background server owns all sessions, and the terminal, the web app and a phone are clients of it, so a session started at the desk is the same session on the phone. code mode lets the agent script many tool calls in one step, and subagents and automations are built in.
- **reach for it when**: always. new capability goes in as a skill, a plugin or an mcp server, not as a new app to talk to.
- **watch out**: machines (running tools on another computer from the same session) exist behind an experimental flag as of 2.4.5. wait for that instead of building a substitute.

### [dotagents](https://github.com/tetraslam/dotagents)
where the agents' own setup lives: `AGENTS.md`, skills, and opencode plugins. `tell` is the model for a plugin: three verbs (`who`, `tell`, `claim`) that cover all cross-session work in about 500 lines.
- **reach for it when**: something should be true for every agent on every project. write it once here.
- **watch out**: a plugin earns its place by adding knowledge or one verb. if it needs permission rules to be safe, the design is wrong.

### [flue](https://flueframework.com)
a typescript framework for agents that live on a server: agents as files, durable sessions that resume after a crash, and channels (slack, github, discord) built in. from the astro team, on the pi harness.
- **reach for it when**: the agent is a deployed product that people reach through a channel, not something driven from a terminal.
- **watch out**: bookmarked, not yet tried here. its first-class deploy target is cloudflare, which is on the [never list](../rejected.md#never). deploy it with docker instead.

### [exe.dev](https://exe.dev)
real virtual machines for agents: ssh in and you have root, they stay up, and they fork fast. a private computer an agent can keep, where a sandbox gets thrown away.
- **reach for it when**: an agent needs its own always-on machine, or a place to run something for other people without it living on the laptop.
- **watch out**: bookmarked, not yet tried here.
