# One-Shot TypeScript Prompt Formula

[![Bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/HasanAsgap/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/HasanAsgap/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in one pass: role + non-negotiable constraints
(`strict: true`, no escape hatches, `Result<T, E>` at every boundary) + a
proof-before-shipped verification loop (tsc, ESLint, vitest + PROOF table) +
a hostile-review step + short API/UI/CLI variants with placeholders.

`main.py` writes the formula deterministically to `/output/entry.txt`
(UTF-8, 1–1000 chars, byte-identical across runs).
