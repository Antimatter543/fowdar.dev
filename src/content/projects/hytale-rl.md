---
title: "Hytale RL – Self-Play Sword-Duel Agents"
description: "Self-play RL agents that 1v1 with swords, axes, maces, daggers, bows and crossbows inside the real Hytale game server. An early agent beat Hytale's built-in combat AI 128-0, and in the first human playtest the agent beat me 8-4."
image: "/images/projects/hytale-rl.webp"
imageAlt: "A grid of sixteen simultaneous Hytale sword duels between self-play agents"
technologies: ["Python", "PyTorch", "PPO self-play", "Java (Hytale server plugin)", "CUDA"]
hasWriteup: false
comingSoon: "Video coming soon"
tier: "main"
order: 3
status: "in-progress"
startDate: "2026-10-14"
category: "Reinforcement Learning"
---

**Hytale RL** trains reinforcement-learning agents to fight each other in melee and ranged 1v1 duels inside the real, headless Hytale game server, not a simplified clone.

- A Java server plugin bridges the game to Python, where agents train with PPO league self-play on a GPU at around 3,000 environment steps per second.
- Weapons: swords, axes, maces, daggers, bows and crossbows.
- An early agent beat Hytale's built-in NPC combat AI 128-0; in the first human playtest I lost 4-8 to the agent.
- A live watch mode lets you spectate the agents from the game client.

The project isn't public yet; a video is coming soon.
