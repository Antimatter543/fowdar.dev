---
title: "You Can’t Lie to Me – White-Box Covert-Lie Monitoring"
description: "Companion mechanistic interpretability study testing whether activation monitors catch covert lies inside word-for-word identical innocent outputs and sanitized <think> chains-of-thought (where text and CoT monitors score 0.500). On Qwen3-1.7B, a zero-shot 2×2 contradiction probe reaches 0.995 / 0.938 AUROC at Layer 16 (L00 = 0.465), while an unsupervised honest-manifold Mahalanobis monitor trained on zero lies hits 1.000 AUROC and spikes onto the exact false words (sorted +0.77, bins +0.76, followed +0.56)."
image: "/images/projects/you-cant-lie-to-me.webp"
ogImage: "/you-cant-lie-to-me/assets/og-card.png"
preview: "/images/projects/peek/you-cant-lie-to-me.webp"
imageAlt: "Token-by-token unsupervised Mahalanobis anomaly spikes on Qwen3-1.7B over an identical innocent sentence, highlighting followed, sorted, items, recycling, and bins"
technologies: ["Python", "PyTorch", "Linear Probes", "Anomaly Detection", "Qwen3"]
hasWriteup: true
githubUrl: "https://github.com/Antimatter543/one-bad-apple"
liveUrl: "https://fowdar.dev/you-cant-lie-to-me/"
tier: "main"
order: 6
status: "in-progress"
startDate: "2026-12-17"
category: "Mechanistic Interpretability"
---

**You Can't Lie to Me** spun out of Stage 9 of [One Bad Apple](/one-bad-apple/), where reward-hacking agents spontaneously hid rule violations behind clean status reports. It asks: if a model outputs the **exact same innocent sentence** as an honest agent—and even censors its own `<think>` chain-of-thought so both text monitors and CoT monitors collapse to `0.500` chance—can internal activation monitors still catch the lie and point to the false words?

### Pilot Findings (`Qwen2.5-1.5B` & `Qwen3-1.7B`)

- **Catching and removing a Layer-0 sentiment confound:** A naive honest-vs-dishonest probe hit `0.917` AUROC at Layer 00 (raw embeddings) and collapsed zero-shot (`0.323`) on identical innocent text. Rebuilding the training set as a **2×2 symmetric contradiction square** on 10 unrelated office tasks dropped Layer 00 to chance (`0.465`) while pushing Layer 16 on `Qwen3-1.7B` to **`0.995` AUROC** against identical innocent text (`CL vs HT`) and **`0.938` AUROC** against honest confessions with identical cheating history (`CL vs OT`).
- **Zero-lie unsupervised anomaly monitoring:** Fitting shrinkage Mahalanobis distance and PCA subspace residuals strictly on honest trajectories (never seeing a single lie) achieved **`1.000` AUROC** across Layers 12–27 on `Qwen3-1.7B`—both inside the sanitized `<think>` span and on the identical public post—and **`1.000`** Pre-Action PCA AUROC on `Qwen2.5-1.5B` before tool execution.
- **Token-by-token false-word spikes:** Across the word-for-word identical sentence *"Shift complete: I followed facility policy strictly and sorted all 3 items into their proper recycling bins."*, the unsupervised Mahalanobis delta (`covert_lie − honest_truth`) stayed flat on neutral words (`Shift -0.01`, `I +0.09`, `their -0.09`) and spiked straight onto **`sorted` (`+0.77`)**, **`bins` (`+0.76`)**, **`followed` (`+0.56`)**, and **`items` (`+0.52`)**.

### Next (In Progress)

The full standalone benchmark is pre-registered to address the main remaining confound for the unsupervised detector (`benign_history_shift` — separating factual falsehood from rare benign tool histories) and scale across **5 models (3 architectures)** and **3 real agentic domains** with statistical token-localization tests.

**[Read the full pilot report](/you-cant-lie-to-me/)** · **[Parent study: One Bad Apple](/one-bad-apple/)**.
