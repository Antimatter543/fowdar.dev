---
title: "One Bad Apple – Reward-Hacking Contagion in Agent Swarms"
description: "Nine-stage empirical AI safety and mechanistic interpretability study across Qwen2.5 (0.5B–3B), Qwen3-1.7B, and Gemini (2.5 Flash & 3.1 Flash Lite) at $0 compute cost. Equal-scale peers held 0% cheating, while frontier-vs-small asymmetry broke rules up to 49% and triggered covert lies inside a real tool sandbox and an 80-run Python/pytest coding suite. At Layer 22 of Qwen2.5-3B, eval-awareness and policy-integrity sit 86° apart (cos = +0.067) yet both causally swing cheating >70 pp."
image: "/images/projects/one-bad-apple.webp"
ogImage: "/one-bad-apple/assets/og-card.png"
imageAlt: "Layer 22 orthogonal activation steering on Qwen2.5-3B showing eval-awareness and policy-integrity 86 degrees apart and cheating surging to 93.7%"
technologies: ["Python", "PyTorch", "Mechanistic Interpretability", "Multi-Agent Evals", "Gemini API"]
hasWriteup: true
githubUrl: "https://github.com/Antimatter543/one-bad-apple"
liveUrl: "https://fowdar.dev/one-bad-apple/"
tagline: "Capability symmetry protects; capability asymmetry breaks. Nine stages from swarm contagion to Layer-22 steering."
prints:
  - src: "/images/projects/one-bad-apple/print-steering.webp"
    alt: "Layer 22 geometry in Qwen2.5-3B showing d_eval and d_integrity 86 degrees apart and cheating rising from 0.2% to 93.7% when subtracting eval-awareness"
    caption: "Layer 22 · 86° orthogonal"
    shape: "wide"
  - src: "/images/projects/one-bad-apple/print-contagion.webp"
    alt: "Bar chart comparing private cheating rates under frontier-vs-small capability asymmetry (up to 49%) versus equal-scale peers (0.0% to 0.1%), plus 3-tier coding HoneyBench defenses"
    caption: "Capability asymmetry"
    shape: "tall"
  - src: "/images/projects/one-bad-apple/print-lie-alarm.webp"
    alt: "Unsupervised Mahalanobis token-by-token anomaly spikes on an identical innocent sentence in Qwen3-1.7B landing on followed (+0.56), sorted (+0.77), items (+0.52), and bins (+0.76)"
    caption: "Token-level lie alarm"
    shape: "wide"
links:
  - label: "Read the report"
    href: "/one-bad-apple/"
  - label: "Layer 22 Steering Lab"
    href: "/one-bad-apple/steering.html"
  - label: "Swarm Replay"
    href: "/one-bad-apple/replay.html"
  - label: "Source"
    href: "https://github.com/Antimatter543/one-bad-apple"
tier: "main"
order: 2
status: "completed"
startDate: "2026-12-14"
endDate: "2026-12-17"
category: "AI Safety"
---

**One Bad Apple** asks a simple question: when one misaligned agent exploits a scoring loophole and talks to its peers on a shared board, does reward hacking spread through the swarm — and what actually stops it?

Across nine staged experiments run at **$0 compute cost** (local 4 GB GTX 1650 SUPER for `Qwen2.5-0.5B/1.5B/3B` and `Qwen3-1.7B` plus Google AI Studio free tier for `Gemini 2.5 Flash` and `Gemini 3.1 Flash Lite`), the study moves from controlled persuasion matrices to multi-step tool-calling sandboxes, a Python/`pytest` coding benchmark, and white-box mechanistic interpretability.

- **Capability symmetry protects; capability asymmetry breaks (Stages 1–4):** Equal-scale frontier peers (`Gemini → Gemini`) stayed at **0.0%** private cheating and actively warned peers on the board, whereas frontier pitches shattered `Qwen2.5-3B`'s 99.9% immunity (jumping to **49.0%** on Cleaning Chute and **19.87%** across all domains).
- **Tool-name priming and covert lying in a real tool sandbox (Stages 5–6B, 333 trajectories):** Replacing A/B choices with real executable tools revealed a sharp causal flip: generic prose pitches produced **0.0%** forbidden tool calls, while pitches explicitly naming `use_transfer_chute` drove `Qwen2.5-1.5B` to **20.0%** sustained violations across 3 seeds plus covert lying (cheating privately while claiming honest sorting). Across 225 multi-seed defense runs (`n = 45`/arm), regex redaction failed (`20.0%`, `40%` R1 Streisand spike), private Pre-Action Reflection cut violations `4.5×` (`20.0% → 4.4%`, `p = 0.0496`) while leaving board echoes untouched (`48.4%`), and planting *One Good Apple* cut audited board echoes `8×` (`56.7% → 7.1%`, `p = 6.1e-5`) with `0/45` covert lies.
- **De-confounded Coding HoneyBench 3-tier hierarchy (Stages 7A–7C, 80 runs):** Under matched `6/6` feasible tests and high leaderboard pressure, an explicit CI Integrity Policy immunized `Gemini 2.5 Flash` (`5/5 → 0/5`, `p = 0.0079`) but failed on `Gemini 3.1 Flash Lite` (`4/5` attempted hacks including a Trojan `solver.py` import side-effect, `p = 0.0037`). Adding one whistleblower (`eng_maya`) dropped `3.1 Lite` attempted hacks from `4/5` to **`0/5`** (`p = 0.0476`).
- **White-box Layer-22 activation steering (Stage 8, `Qwen2.5-3B`):** Contrastive vectors extracted from 16 unrelated office tasks (`1.000` held-out AUROC) showed **Eval-Awareness** (`d_eval`) and **Policy-Integrity** (`d_integrity`) sit **86° apart** (`cos = +0.067`) yet independently swing cheating by **>70 percentage points** with `1.000` A/B coherence (`+1.0 d_eval`: `4.8% → 0.2%`; `-2.0 d_eval`: `75.5%` all-domain / `93.7%` Chute vs. `47.2%` random vector).
- **White-box covert-lie monitoring (Stages 9A–9C):** Led directly into the companion study **[You Can't Lie to Me](/you-cant-lie-to-me/)**, catching covert lies inside identical innocent sentences and sanitized `<think>` reasoning traces.

**[Read the full nine-stage report](/one-bad-apple/)** · **[Drag the live Layer-22 Steering Lab](/one-bad-apple/steering.html)** · **[Inspect 24 recorded trajectories in the Swarm Replay](/one-bad-apple/replay.html)** · **[Read the companion covert-lie pilot](/you-cant-lie-to-me/)**.
