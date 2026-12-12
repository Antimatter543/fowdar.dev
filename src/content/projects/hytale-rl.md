---
title: "Hytale RL – Self-Play PVP Agents"
description: "Self-play RL agents that duel with swords, axes, maces, daggers, bows and crossbows inside the real Hytale game server. Used PPO + LSTM models & followed alphastar leagues & methods to prevent models getting into a local-optima of pvp-style.  I tore about the game server and optimised it to run 32 arenas, each ~300x faster than real time for training. Trained on my own GTX 1650 Super. The agents destroyed the real game's AI 128–0, and me 8–4."
image: "/images/projects/hytale-rl.webp"
imageAlt: "A grid of sixteen simultaneous Hytale sword duels between self-play agents"
technologies: ["Python", "PyTorch", "PPO self-play", "Java (Hytale server plugin)", "CUDA"]
hasWriteup: true
comingSoon: "Video coming soon"
loop:
  webm: "/videos/hytale-rl/duel-melee.webm"
  mp4: "/videos/hytale-rl/duel-melee.mp4"
  poster: "/videos/hytale-rl/duel-melee-poster.webp"
hero:
  webm: "/videos/hytale-rl/brains-live.webm"
  mp4: "/videos/hytale-rl/brains-live.mp4"
  poster: "/videos/hytale-rl/brains-live-poster.webp"
  caption: "In the game, with both networks drawn live: a bow-only exploiter agent (left) against the main agent (right). Every cell, bar and number is the network's real value at that decision: what it sees, its LSTM memory, the action it samples and how much it thinks it is winning."
replay:
  src: "/replay/?embed=1"
  poster: "/replay/poster.webp"
  caption: "The final self-play agent (r9t, update 90,750) against a copy of itself: sword vs daggers, KO at 13.7 s. Fight 2 puts it against a scripted archer on a box. Rebuilt in 3D from the game server's per-tick trace."
clips:
  - webm: "/videos/hytale-rl/melee.webm"
    mp4: "/videos/hytale-rl/melee.mp4"
    poster: "/videos/hytale-rl/melee-poster.webp"
    caption: "Sword vs mace, two trained agents. The mace jumps in and lands a slam for 29 % of the sword's HP (slow motion); the sword then lands nine hits in a row and wins."
  - webm: "/videos/hytale-rl/bow.webm"
    mp4: "/videos/hytale-rl/bow.mp4"
    poster: "/videos/hytale-rl/bow-poster.webp"
    caption: "Bow vs sword: a bow-only agent shoots and backs away while a sword agent chases it. The archer won this fight on full HP."
  - webm: "/videos/hytale-rl/brain.webm"
    mp4: "/videos/hytale-rl/brain.mp4"
    poster: "/videos/hytale-rl/brain-poster.webp"
    caption: "From the explainer: every decision, the network turns what it observes into one pick per button group, 15 times a second (bars illustrative)."
shorts:
  - id: "xRecGnSQom4"
    title: "How my AIs learned the bow"
    poster: "/images/projects/hytale-rl/short-xRecGnSQom4.webp"
  - id: "L9OrBZ_NI3o"
    title: "An AI archer's brain, live in a fight"
    poster: "/images/projects/hytale-rl/short-L9OrBZ_NI3o.webp"
  - id: "WqxzcVHenuY"
    title: "AI swordsman vs the AI archer trained to beat it"
    poster: "/images/projects/hytale-rl/short-WqxzcVHenuY.webp"
  - id: "rkOxV-1AssY"
    title: "My Hytale AI survived on 10% HP"
    poster: "/images/projects/hytale-rl/short-rkOxV-1AssY.webp"
tagline: "RL-trained agents that destroyed the real game's AI 128–0, and me 8–4."
pile: "big"
prints:
  - src: "/videos/hytale-rl/brains-print-poster.webp"
    alt: "In-game duel between an archer agent and the main agent, with both agents' networks drawn live on either side"
    caption: "In game · networks live"
    shape: "wide"
    video:
      webm: "/videos/hytale-rl/brains-print.webm"
      mp4: "/videos/hytale-rl/brains-print.mp4"
  - src: "/images/projects/hytale-rl/print-sword-bow.webp"
    alt: "Frame from a Short: a sword agent closing in on an archer agent in a grass arena"
    caption: "Sword vs archer"
    shape: "tall"
  - src: "/images/projects/hytale-rl/print-replay.webp"
    alt: "Two agents duelling in the 3D replay rebuilt from the game server's per-tick trace, attack arcs shown as gold wedges"
    caption: "3D replay · server trace"
    shape: "wide"
links:
  - label: "Watch the fights"
    href: "/projects/hytale-rl"
  - label: "Play vs the agent"
    href: "/duel/"
  - label: "Read the report"
    href: "/hytale-rl/"
tier: "main"
order: 1
status: "in-progress"
startDate: "2026-10-14"
category: "Reinforcement Learning"
---

**Hytale RL** trains reinforcement-learning agents to fight each other in melee and ranged 1v1 duels inside the real, headless Hytale game server, not a simplified clone.

- A Java server plugin bridges the game to Python, where agents train with PPO league self-play on a GPU at around 3,000 environment steps per second.
- Weapons: swords, axes, maces, daggers, bows and crossbows.
- An early agent beat Hytale's built-in NPC combat AI 128-0; in the first human playtest I lost 4-8 to the agent.
- A live watch mode lets you spectate the agents from the game client.

**[Play vs the agent](/duel/)** (sort of): the final network, the same weights that fight in the real server, running in your browser tab against you. It is obviously not the real Hytale, and the game looks much better than this bare stand-in: the combat rules are rebuilt in JavaScript and the fighters are capsules. You can also watch two copies fight with both networks drawn live.

**[Read the full report](/hytale-rl/)**: methods, results and what went wrong, written up like a paper (the self-play cycle, seven reward designs the archer gamed, and why a bigger network didn't break the plateau).

The code isn't public yet. Short clips from the project are below; the full video is coming soon.
