---
name: personal-ui-brand
description: Create, document, apply, or review a personal UI brand system for responsive web apps, SaaS products, portfolios, and marketing pages. Use when you need to establish a personal visual language, create a brand profile or design tokens, translate the brand into UI guidance, or assess an interface for alignment with this personal UI brand.
---

# Personal UI Brand

Create calm, professional interfaces with deliberately warm details. Keep product usability and accessible task completion ahead of decoration.

## Establish the brand

1. Inspect the project for its existing stack, component library, tokens, and conventions.
2. When decisions are missing, interview the user one decision at a time. Ask about audience, desired perception, differentiators, visual references, and explicit no-gos. Give a concise recommendation with every question.
3. Confirm decisions before treating them as brand rules. Do not invent a logo, a dark theme, or a second typeface.
4. For a new or changed brand, start from [the profile template](assets/personal-ui-brand-template.md). Create the completed profile at `docs/brand/personal-ui-brand.md` unless the user selects another path.

## Apply the visual system

Use the following as the default personal brand. Preserve its roles rather than applying every colour to every element.

| Role | Token | Value | Use |
| --- | --- | --- | --- |
| Brand / primary action | `--brand-primary` | `#0057D9` | Primary buttons, focused controls, important links |
| Brand tint | `--brand-primary-subtle` | `#EAF2FF` | Selected rows, quiet information surfaces |
| Warm accent | `--brand-accent` | `#F7B58D` | Highlights, abstract geometry, small decorative details |
| Canvas | `--surface-canvas` | `#F7F9FC` | Page background |
| Raised surface | `--surface-raised` | `#FFFFFF` | Cards, dialogs, inputs |
| Primary text | `--text-primary` | `#10243E` | Headings and body copy |
| Border | `--border-subtle` | `#D6E0EC` | Component separation |
| Success | `--status-success` | `#0B6E4F` | Confirmed success with icon and text |
| Warning | `--status-warning` | `#9A6700` | Warning with icon and text |
| Error | `--status-error` | `#B42318` | Error with icon and text |

- Make cobalt blue the primary action colour in both product and marketing UI. Do not make apricot the recurring primary action colour.
- Do not use apricot for small text. Use it on surfaces, illustration details, or paired with dark text only after checking contrast.
- Use a light, high-quality theme only. Do not add dark-mode tokens or a dark-theme implementation unless the user explicitly changes this brand decision.
- Use `Source Sans 3` as the sole typeface. Establish hierarchy through size, weight, line-height, and spacing rather than a display font.
- Use a 4 px spacing base; prefer 8, 12, 16, 24, 32, 48, and 64 px steps. Keep app screens airy but efficient.
- Use consistent medium radii: 8 px for compact controls, 12 px for cards and panels. Separate surfaces with `--border-subtle`; reserve shadows for dialogs or floating overlays and keep them faint.
- Use simple outline icons with consistent stroke weight and rounded caps. Pair status icons with a textual label; never communicate meaning through colour alone.
- Build abstract geometric imagery from circles, arcs, rounded rectangles, and restrained cobalt/apricot areas. Keep it out of dense task flows.
- Keep transitions short and functional (roughly 150–200 ms). Respect `prefers-reduced-motion` and avoid decorative looping motion.

## Verify before handoff

1. Check contrast for every text/background and focus-indicator pair. The defined primary, text, success, warning, and error colours meet at least 4.5:1 against their documented white or canvas pairings; recheck whenever colours or backgrounds change.
2. Verify focus visibility, keyboard access, 200% zoom, and that status uses colour, icon, and text.
3. Apply the profile to one representative marketing screen and one product screen. In a codebase, reuse its components; otherwise provide compact screen specifications.
4. Report any deliberate exception, its reason, and how it remains consistent with the system.
