#!/usr/bin/env python3
"""Check each pick's "shipped in" line against what the projects actually depend on (package.json and pyproject.toml).

  python3 tools/shipped.py            report only
  python3 tools/shipped.py --write    also add the missing projects to the lines. it never removes one

Only reference projects count: the ones named in REFS below, which the owner has said are good
enough to point at. A project is not a reference just because it uses a pick.
"""
import glob, json, os, re, sys, tomllib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE = os.path.expanduser("~/Programming")
# projects worth showing as references. add one only when the owner says so
REFS = ["parc", "tetravoice", "tetraslamworld", "rev-website", "tetrachat", "softmax", "tetrapod", "paintbrush",
        "omarchy-wrapped", "damnbruh-website", "fashion", "re-zero", "tetracorp-website", "delve-onsite",
        "decision-twins", "post", "nerv", "computah", "catan-cle"]
# pick heading (lowercase, as it appears after "### ") -> package names that mean it is in use
PICKS = {
    "vercel ai sdk": ["ai"], "vercel ai gateway": ["@ai-sdk/gateway"], "openrouter": ["@openrouter/ai-sdk-provider"],
    "firecrawl": ["@mendable/firecrawl-js", "firecrawl"], "@pierre/words": ["@pierre/words"],
    "next 16": ["next"], "vite": ["vite"], "biome": ["@biomejs/biome"], "oxlint": ["oxlint"], "zod 4": ["zod"],
    "nuqs": ["nuqs"], "next-themes": ["next-themes"], "convex": ["convex"], "convex-helpers": ["convex-helpers"],
    "better auth + @convex-dev/better-auth": ["better-auth"], "resend + react email": ["resend"],
    "@pierre/diffs": ["@pierre/diffs"], "@pierre/trees": ["@pierre/trees"], "shiki": ["shiki"], "katex": ["katex"],
    "mermaid": ["mermaid"], "unified (remark + rehype)": ["unified"], "motion": ["motion"], "torph": ["torph"],
    "paper shaders": ["@paper-design/shaders-react", "@paper-design/shaders"], "vitest": ["vitest"],
    "convex-test": ["convex-test"], "react doctor": ["react-doctor"], "vercel + vercel analytics": ["@vercel/analytics"],
    "ui sdk": ["@ui-sdk/react", "@ui-sdk/core"], "phosphor": ["@phosphor-icons/react"], "cmdk": ["cmdk"],
    "sonner": ["sonner"], "tiptap": ["@tiptap/react", "@tiptap/core"], "dnd-kit": ["@dnd-kit/core"],
    "use-stick-to-bottom": ["use-stick-to-bottom"],
    # python packages, from pyproject.toml
    "ruff": ["ruff"], "ty": ["ty"], "pytest": ["pytest"], "modal": ["modal"], "typer + rich": ["typer"],
    "pydantic": ["pydantic"], "pytorch": ["torch"], "tyro": ["tyro"], "marimo": ["marimo"], "einops": ["einops"],
    "jaxtyping + beartype": ["jaxtyping"], "harbor": ["harbor"], "inspect ai": ["inspect-ai"],
    "inspect scout": ["inspect-scout"], "nnsight + nnterp": ["nnsight"], "repeng": ["repeng"],
    "verifiers": ["verifiers"], "prime-rl": ["prime-rl"], "renderers": ["renderers"], "lancedb": ["lancedb"],
    "pufferlib": ["pufferlib"],
}


def deps(project):
    found = set()
    for pat in ("package.json", "*/package.json", "apps/*/package.json", "packages/*/package.json"):
        for path in glob.glob(os.path.join(CODE, project, pat)):
            if "node_modules" in path:
                continue
            try:
                data = json.load(open(path))
            except (OSError, ValueError):
                continue
            for key in ("dependencies", "devDependencies"):
                found |= set(data.get(key) or {})
    for pat in ("pyproject.toml", "*/pyproject.toml"):
        for path in glob.glob(os.path.join(CODE, project, pat)):
            if ".venv" in path:
                continue
            try:
                data = tomllib.load(open(path, "rb"))
            except (OSError, ValueError):
                continue
            proj = data.get("project") or {}
            reqs = list(proj.get("dependencies") or [])
            for group in list((proj.get("optional-dependencies") or {}).values()) + list((data.get("dependency-groups") or {}).values()):
                reqs += [r for r in group if isinstance(r, str)]
            found |= {re.split(r"[\s<>=!~\[;@]", r.strip(), maxsplit=1)[0].lower().replace("_", "-") for r in reqs}
    return found


def main(write):
    have = {p: deps(p) for p in REFS}
    changed = 0
    for path in sorted(glob.glob(os.path.join(ROOT, "stack", "*.md"))):
        text = open(path).read()
        new = text
        for m in re.finditer(r"^### (.+?)\n(.*?)(?=^### |\Z)", text, re.S | re.M):
            name = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", m.group(1)).strip().lower()
            if name not in PICKS:
                continue
            using = [p for p in REFS if have[p] & set(PICKS[name])]
            if name == "vite":                                  # vitest pulls vite into next apps. that isn't a vite app
                using = [p for p in using if "next" not in have[p]]
            line = re.search(r"- \*\*shipped in\*\*: (.*)", m.group(2))
            listed = [x.strip() for x in line.group(1).split(",")] if line else []
            plain = all(re.fullmatch(r"[a-z0-9-]+", x) for x in listed)     # a hand-written sentence is left alone
            add = [p for p in using if p not in listed]
            gone = [p for p in listed if p in REFS and p not in using] if plain else []
            if not add and not gone:
                continue
            print(f"{os.path.basename(path)[:-3]:8} {name:36} add: {', '.join(add) or '-':40} not using it: {', '.join(gone) or '-'}")
            if write and plain and line and add:
                # additions only, after the ones already there. a pick can be used without the package
                # (through an api, or npx), so a project that seems not to use it is reported, never removed
                body = m.group(2).replace(line.group(0), "- **shipped in**: " + ", ".join(listed + add))
                new = new.replace(m.group(2), body)
                changed += 1
            elif write and not line and using:
                body = m.group(2).rstrip("\n") + "\n- **shipped in**: " + ", ".join(using) + "\n\n"
                new = new.replace(m.group(2), body)
                changed += 1
        if write and new != text:
            open(path, "w").write(new)
    unused = [n for n, pk in PICKS.items() if not any(have[p] & set(pk) for p in REFS)]
    print("\nno reference project uses:", ", ".join(unused) or "nothing")
    if write:
        print(f"rewrote {changed} lines")


if __name__ == "__main__":
    main("--write" in sys.argv)
