# native

desktop apps that are not a browser, and the local services under them. rust.

### [rune](https://github.com/anomalyco/rune)
anomaly's gpu ui toolkit for rust. the pick when the thing is a real desktop app and should feel instant: one native binary, no webview. views are plain functions of state, lists virtualize, text is selectable, and frames pace to the monitor. its best feature for agents: the app runs headless, so a scene can be driven by a script of keys and taps and saved as a picture or an accessibility tree, and the agent checks its own work.
- **reach for it when**: a desktop app someone lives in all day (mail, an editor, a dashboard), where a webview's weight or latency would show. pair it with a local daemon (below) that owns the data, and keep the ui a thin client over http.
- **watch out**: no released crate yet. pin a git rev, and patch its forked `wgpu`, `winit` and `parley` crates to the same rev in `Cargo.toml`.
- **watch out**: a focused input gets keys before the app does. close an input without `tx.blur()` and single-key shortcuts die; change the row a caret sits in and the caret leaves unless you focus it again.
- **watch out**: a headless `--snap` is taken before a `--script` runs unless you pass `--at <seconds>`, and add `--realtime` when the picture depends on anything asynchronous.
- **watch out**: it draws no html. for html mail or docs, render to pixels elsewhere ([blitz](https://github.com/DioxusLabs/blitz) did this in post) and show the image.
- **not this**: electron, tauri or webkitgtk for an app that has to feel native.
- **shipped in**: post

### a local daemon: [axum](https://github.com/tokio-rs/axum) + [rusqlite](https://github.com/rusqlite/rusqlite)
the half of a desktop app that owns the data. one small http server on `127.0.0.1`, one sqlite file in wal mode with fts5 for search, and a server-sent-events route so the ui hears about changes instead of polling. it runs as a systemd user unit, so the ui can open and close while sync carries on.
- **reach for it when**: the app has accounts, sync, or anything that should keep going with the window shut. the ui then stays a thin client, and scripts and agents can use the same http api.
- **watch out**: keep per-keystroke queries off anything that counts rows. a lookup that also counted every message cost 40 ms a keystroke in post until it was split out.
- **watch out**: when a change alters stored derived data, version it (a column and a constant) and remake in small batches at startup, so the lock is never held long.
- **shipped in**: post

### [opentui](https://opentui.com)
anomaly's native terminal ui core written in zig, with rust (`opentui` crate, no javascript), typescript, react and solid bindings, plus framebuffer, native kitty/sixel/block images, live ffmpeg `VideoView`, in-memory `TestApp` snapshot testing and plugin slots.
- **reach for it when**: a terminal ui or an opencode sidebar/plugin view, where you want flexbox layout, diff/table/media primitives, live video/images in ghostty, and testable frames without a browser.
- **watch out**: in rust (`0.9.17`), the crate links a prebuilt `libopentui.a` from the matching github release archive (`opentui-native-v<ver>-<platform>.zip`); keep a fetch script and point `OPENTUI_LIB_DIR` at it in `.cargo/config.toml` (`relative = true`).
- **watch out**: use `app.on_key_capture` (not just `on_key`) for global navigation keys (`Tab`, `j`/`k`), otherwise a focused `ScrollBox` or `Select` consumes them after switching terminal tabs or clicking.
- **watch out**: for sharp retina graphics in `ImageView`, compute pixel dimensions from `app.session().resolution()` and `widget.rect()` (1:1 device pixels) and enable `KittyImageTransport::File` on local terminals; upscaling a small png looks fuzzy.
- **not this**: ad-hoc ansi escape loops.

### [blitz](https://github.com/DioxusLabs/blitz)
an html and css renderer in rust with no browser behind it. renders a page to pixels, and can hand back where the text, links and images landed.
- **reach for it when**: a native app has to show html it didn't write (mail, docs) and a webview is off the table.
- **watch out**: beta. wide tables, xhtml doctypes and `display:block` table cells each needed a fix in post. render at one fixed width and cache the result.
- **shipped in**: post

## rust itself

for any rust, desktop app or not.

### [clap](https://docs.rs/clap)
command lines, derived from a struct.
- **shipped in**: post

### [tokio](https://tokio.rs)
the async runtime.
- **shipped in**: post

### [reqwest](https://docs.rs/reqwest) on rustls
http client. turn off default features and use `rustls-tls`, so the binary needs no openssl.
- **shipped in**: post

### [anyhow](https://docs.rs/anyhow)
errors in an application: `?` everywhere, with context added where it helps.
- **shipped in**: post

### [tracing](https://docs.rs/tracing)
logs and spans, filtered by an environment variable.
- **shipped in**: post

### [clippy](https://doc.rust-lang.org/clippy) + [rustfmt](https://github.com/rust-lang/rustfmt)
lint and format. put both in `./check` with the tests, so an agent runs what ci would.

### [cargo-nextest](https://nexte.st)
the test runner: faster than `cargo test`, with each test's output kept separate.
- **watch out**: not yet tried here.

## emerging

### [blood](https://blood-lang.org)
anomaly's memory-safe systems language compiling to native and wasm with zero `unsafe`, no gc, no lifetime annotations, refinement types, typed effects (`needs`/`provide` for compile-time-swapped fs/clock/db/http in tests), built-in property testing and finite-state model checking, and batteries-included native gpu ui (`pkg/ui`) and sqlite (`bsqlite`).
- **reach for it when**: experiments, clis, or small native/wasm tools while it matures — moving fast enough that it may soon rival rust + rune for personal projects.
- **watch out**: early pre-alpha (`0.0.19` as of dec 2026), breaking changes before 1.0, ownership checker has known gaps, and its crypto/tls are unaudited — do not use in production yet. not yet tried in a real project.

