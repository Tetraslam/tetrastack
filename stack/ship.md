# ship

tests, checks, and deploys.

### [vitest](https://vitest.dev)
unit and integration tests.
- **shipped in**: parc, tetraslamworld, decision-twins, nerv, computah

### [convex-test](https://www.npmjs.com/package/convex-test)
runs convex functions in tests. test permissions through the real rls wrapper and real auth sessions, not mocked policy outcomes.
- **shipped in**: parc, tetraslamworld, nerv

### [tear](https://github.com/anomalyco/tear)
anomaly's deterministic simulation, model-based, and property-based testing toolkit for typescript, rust, and swift on one engine. drives real apps and concurrent tasks with shrinking, exact replay tokens, a trace viewer, and a built-in agent skill.
- **reach for it when**: concurrency, sync, protocol, or stateful bugs where unit tests miss interleavings and edge cases. for python, use [hypothesis](python.md#hypothesis).
- **watch out**: brand new (dec 2026) and not yet tried here. `tear test` for `*.tear.ts` model tests needs `bun` on `PATH`; property tests run in `vitest` and `cargo test` without it.

### [react doctor](https://www.react.doctor)
catches the bad react agents tend to write. treat its findings as leads to check, not a score to max out, and write down the exceptions you've reviewed.
- **shipped in**: parc

### [vercel](https://vercel.com) + [vercel analytics](https://vercel.com/analytics)
hosting for next apps, with preview deploys, plus privacy-friendly analytics.
- **watch out**: deploy convex separately (`pnpm exec convex deploy`), and make sure each vercel environment points at the matching convex deployment.
- **shipped in**: parc, tetraslamworld, softmax, damnbruh-website, tetracorp-website

## contextual

reach for these only when the project calls for them.

- [bombadil](https://github.com/antithesishq/bombadil): antithesis's open-source property-based testing tool for web and terminal uis — autonomously explores an interface checking temporal properties, locally or in ci, with its own agent skill (not yet tried here).

## the check list

ci and agents both run this before calling something done:

```sh
pnpm lint        # biome check
pnpm typecheck   # tsc --noEmit (next typegen first on next apps)
pnpm test
pnpm build
pnpm audit --prod --audit-level high
pnpm dlx react-doctor@latest --verbose   # react projects; review findings, record accepted exceptions
```
