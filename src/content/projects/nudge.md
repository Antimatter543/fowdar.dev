---
title: "Nudge – Privacy-First ADHD App Blocker"
description: "An open-source Android app blocker for ADHD, on Google Play with zero data collection. I work directly with the people who use it: 17 users have filed 37 issues and 3 outside contributors have merged pull requests. Each release is written and tested on a real phone by a coding agent, then shipped by CI."
image: "/images/projects/nudge-feature.png"
imageAlt: "Nudge — break the scroll, take back your time. A privacy-first Android app blocker."
technologies: ["Kotlin", "Android", "Room DB", "Accessibility Service", "GPL-3.0"]
hasWriteup: false
externalUrl: "https://play.google.com/store/apps/details?id=dev.astraedus.nudge&hl=en_AU"
liveUrl: "https://play.google.com/store/apps/details?id=dev.astraedus.nudge&hl=en_AU"
githubUrl: "https://github.com/astraedus/nudge"
tagline: "1,000+ downloads. Free, open source, zero internet permission."
prints:
  - src: "/images/projects/nudge/print-dashboard.webp"
    alt: "Nudge home screen: 2h 14m of screen time, 6 active apps, Nuke mode and the last 7 days of use"
    caption: "Dashboard"
    shape: "tall"
  - src: "/images/projects/nudge/print-pause.webp"
    alt: "Nudge's delay screen before Instagram opens: a 15-second countdown ring, Take a moment to think, and an I changed my mind button"
    caption: "Delay to open"
    shape: "tall"
  - src: "/images/projects/nudge/print-breathe.webp"
    alt: "Nudge's breathing exercise: Breathe in, with 30 seconds remaining"
    caption: "Breathe first"
    shape: "tall"
reviews:
  - quote: "Nudge has changed the way I interact with my phone extremely positively … and it's FOSS. Love it!"
    date: "Nov 2026"
  - quote: "this is the best app for adhd. better than one sec"
    date: "Nov 2026"
links:
  - label: "Get it on Google Play"
    href: "https://play.google.com/store/apps/details?id=dev.astraedus.nudge&hl=en_AU"
  - label: "Source"
    href: "https://github.com/astraedus/nudge"
tier: "main"
order: 2
status: "completed"
startDate: "2026-07-05"
category: "Mobile App"
---

**Nudge** is a free, open-source Android app blocker built over a weekend out of two dislikes: paying for apps that should be free, and letting trillion-dollar companies have unfettered access to a fragmenting attention span. It's especially good against infinite short-form video — Reels, Shorts, TikTok — and made with ADHD in mind.

Its signature move isn't a hard lock — it's **friction**. Before a blocked app opens, you wait through a short breathing exercise or countdown. That's enough to break the subconscious autopilot loop and put *intention* back at the front of your mind.

## Features
- ⏳ **Delay-to-open** – A breathing exercise or countdown before a blocked app opens — the feature no other open-source blocker has
- 🎯 **In-app feature blocking** – Kill YouTube Shorts, Instagram Reels/Explore, or the TikTok For You feed *without* blocking the whole app
- 🚫 **Hard blocks, time budgets & app groups** – Full control per app or per group
- 📅 **Schedule rules** – Block social media 9–5 on weekdays; supports overnight schedules
- 🔢 **Interaction counter & auto-kick** – Floating overlay counts reels scrolled; auto-sends you home after N
- ⚫ **Grayscale mode** – Make apps less appealing on demand
- 🔒 **Zero internet permission** – Declared in the manifest. Not a promise — a guarantee. All data local (Room DB), no analytics, no telemetry, GPL-3.0.

Open source, always free, and you can read every line of the code that has access to your screen.
