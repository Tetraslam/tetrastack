# ops

how the machines, secrets and background services are run. this is what lets an agent act on more than one computer.

### [tailscale](https://tailscale.com)
every machine on one private network: laptop, phone, homelab, devices. a service listens on the tailnet and is reachable from all of them and from nowhere else.
- **reach for it when**: anything one machine has to reach on another. it replaces port forwarding, public urls for private things, and most auth between your own machines.
- **watch out**: switching tailnets cuts off everything else using the current one. `claim` it first.

### [1password cli](https://developer.1password.com/docs/cli)
the only place a secret lives. commands read it at run time, so nothing secret is written to a file or to git history.
- **reach for it when**: any key, token or password. api keys sit in an Agents vault that a read-only service account reads with no prompt (`opa read "op://Agents/<item>/credential"`), which works over ssh and from timers. personal items go through `op` and ask for approval.
- **watch out**: a command that hangs on `op` is waiting for an approval prompt. say so instead of retrying.
- **not this**: `.env` files with real values, secrets pasted into shell history.

### systemd user units
how anything long-running stays up: a daemon, a sync, a watcher, a timer. a unit file in `~/.config/systemd/user/`, kept in the dotfiles repo.
- **reach for it when**: a process should outlive the terminal that started it, start at login, or run on a schedule.
- **watch out**: restart a service by its unit (`systemctl --user restart name.service`). never kill a process by matching its command text.
- **shipped in**: post

### [mercury](https://mercury.com)
the bank, and so also invoices and paying people: both are free there and have an [api](https://docs.mercury.com).
- **reach for it when**: sending an invoice or paying a contractor. no separate invoicing tool.

### [tigris](https://www.tigrisdata.com)
object storage: checkpoints, traces, eval artifacts, backups, anything too big for git. s3-compatible, driven with the `tigris` cli.
- **reach for it when**: files outside a convex app. inside one, convex stores the files.
- **watch out**: a modal volume is a working copy, not the only copy of anything worth keeping.
