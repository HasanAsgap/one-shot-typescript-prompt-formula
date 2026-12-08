#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — writes the reusable formula to entry.txt.

Deterministic: fixed string, no clock, no randomness, no network.
Output: a single UTF-8 text, 1-1000 chars, at $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt).
"""

import os

FORMULA = (
    "PASTE TO YOUR AI CODING AGENT — ONE-SHOT TYPESCRIPT SHIP FORMULA\n"
    "ROLE: You are a senior TypeScript engineer. Build [APP] on [STACK] in one "
    "pass. Ship only what is specified — never invent features or endpoints.\n"
    "NON-NEGOTIABLES: tsconfig `strict: true`. No `any`, no `as` without "
    "justification, no `// @ts-ignore`, no `// eslint-disable`. Every parse, "
    "network and I/O boundary returns `Result<T, E>` or a typed error — no "
    "silent fallbacks, no empty catch. Pure functions; no global mutable state.\n"
    "PROOF BEFORE SHIPPED: run `tsc --noEmit`, ESLint and [TESTS: vitest] "
    "yourself. Every new branch gets a test. Fix and re-run until all three "
    "are green, then paste a PROOF table: command, result, files changed, "
    "files untouched. Never write 'shipped' before the table is green.\n"
    "HOSTILE REVIEW: re-read the diff as an adversary; name 3 runtime "
    "breakages and fix or test each.\n"
    "VARIANTS: API — one contract test per endpoint; UI — one test per flow; "
    "CLI — one test per flag. COMMANDS: [BUILD] [LINT] [TEST]."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA
    assert 1 <= len(text) <= 1000, f"formula length {len(text)} out of gate"
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
