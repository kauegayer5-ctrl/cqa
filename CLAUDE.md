# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Landing page for **Instituto CQA** (Códigos Quânticos de Ativação) — a low-ticket infoproduct (R$19,90 / R$49,90) with an interactive app of 635 vibrational codes. Niche: spirituality + applied neuroscience, Brazilian Portuguese audience.

## Tech stack

Static site — vanilla HTML + CSS + JS. No framework, no bundler, no build step. Open `index.html` directly in a browser to preview.

- `index.html` — single-page landing, all sections
- `style.css` — all styles (CSS custom properties for design tokens)
- `script.js` — particles, scroll reveals, audio players, FAQ accordions, VSL player
- `components.md` — reference implementations for Spotlight Card and Liquid Glass Button (vanilla, zero React/Tailwind)

## Document hierarchy (read before writing code)

1. **`DESIGN.md`** — source of truth for all visual decisions. Paleta "Observatório", typography, atmosphere, anti-patterns. **Overrides any skill or external reference when there's a conflict.**
2. **`DECISOES-DESIGN-CQA.md`** — finalized copy/product/structural decisions. These are locked and must not be reopened without explicit ask.
3. **`BRIEFING-CQA.md`** — full project brief including phased work order (Fase 0–4) and skill usage hierarchy.
4. **`ASSETS-STRATEGY.md`** — rules for when/how to use images vs CSS/SVG vs elimination. Includes Nano Banana prompt format for image generation requests.
5. **`components.md`** — vanilla HTML+CSS+JS component specs for the two special components.

## Critical design constraints

- **Paleta Observatório (inegociável):** Carvão `#0B0B0E` (bg), Pergaminho `#EDEAE3` (text), Âmbar `#B8823C` (single accent). No purple, no neon gradients, no pure black/white.
- **Typography:** Serif editorial for headlines (Instrument Serif preferred), Mono for numbers/data (JetBrains Mono), Sans for body (Inter).
- **635 códigos** (not 700) — dimensions: Prosperidade 150, Amor 180, Cura 163, Clareza 142.
- **No output placeholders:** never use `// resto similar`, `// TODO`, `/* ... */` or any truncation in generated code.
- **No mystical symbols** as decoration (flower of life, chakras, mandalas). No stock spirituality photos.
- **No founder/face** — the Institute is the entity, not a person.

## Asset workflow

When a section needs an image that doesn't exist yet: implement with a visible placeholder block (carvão bg, pergaminho border, mono âmbar text like `[PLACEHOLDER · name · ratio · dimensions]`), add entry to `ASSETS-NEEDED.md`, and continue working. The operator generates images externally.

## Key directories

- `IMAGES/` — visual assets (avatars, placeholders, generated images)
- `ANIMATIONS/` — MP4 divider animations for section transitions
- `AUDIOS/` — MP3 demo audio files for the 4 free code samples
- `CODIGOS/` — text content for the vibrational codes featured in the demo section
