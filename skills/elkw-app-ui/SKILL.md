---
name: elkw-app-ui
description: "Design and review ELKW-branded application interfaces. Use whenever the user mentions ELKW, ELK-WUE, Landeskirche, church administration UI, Kirchenverwaltung, Gemeindeverwaltung, planning app, Dienstplanung, Gottesdienstplanung, Terminplanung, scheduling tool, dashboard, Verwaltungsoberflaeche, internal tool, data-entry form, Formularstrecke, Maske, table, filter bar, calendar, card layout, Sarabun, WPF UI, desktop UI, web UI, Webanwendung, Desktop-Anwendung, or wants a calm violet-led application style that should work consistently across web and WPF, even when the request is phrased in German and does not explicitly ask for a design system."
metadata:
  author: GitHub Copilot
  version: "0.3.0"
---

# ELKW App UI

Use this skill for ELKW-aligned application surfaces, not for campaign pages or generic marketing websites.

The skill files are written in English. Match the user's requested response language unless the user explicitly asks for English output.

## Read These References

- Read [references/brand-core.md](references/brand-core.md) for typography, color, and logo constraints.
- Read [references/app-ui-guidelines.md](references/app-ui-guidelines.md) when the user wants layout, cards, forms, tables, filters, scheduling screens, or overall application styling.
- Read [references/html-samples.md](references/html-samples.md) when the user wants HTML, CSS, web UI samples, browser-based planner layouts, or implementation-ready web styling guidance.
- Read [references/wpf-samples.md](references/wpf-samples.md) when the user wants WPF, XAML, ResourceDictionary samples, desktop planner layouts, or implementation-ready desktop styling guidance.
- Read [references/blazor-hybrid-pattern.md](references/blazor-hybrid-pattern.md) when the user wants Blazor Hybrid, BlazorWebView, a WPF host with Razor components, or one ELKW application style mapped across XAML and CSS.

## Core Position

Anchor every answer in the official ELKW brand core:

- Sarabun is the required typeface.
- ELKW violet is the identity accent.
- The official logo must remain unchanged.
- The visual tone should feel calm, editorial, trustworthy, bright, and spacious.

Treat [elk-wue.de](https://www.elk-wue.de/) as a reference for visual calmness and restraint, not as a direct component library.

## Workflow

1. Determine the task type: design review, neutral UI system guidance, or implementation mapping.
2. State the ELKW guardrails first when they materially affect the answer.
3. Keep the design system technology-generic by default.
4. Prefer semantic tokens and structural guidance before stack-specific code.
5. Load only the sample file that matches the requested target platform.
6. Exception: for Blazor Hybrid on WPF or Windows Forms, load the hybrid pattern plus only the surface-specific reference that the task actually needs.
7. Provide CSS or WPF/XAML mappings when the user requests them or when implementation detail is clearly useful.
8. If the request is mixed or platform-agnostic, answer with neutral guidance first and then add only the explicitly requested platform mapping.
9. Keep the same visual intent across web and WPF instead of inventing different styles per stack.

## Trigger And Routing Hints

- Load this skill for German prompts as readily as for English prompts.
- Treat words like `Planer`, `Planungsoberflaeche`, `Dienstplan`, `Gottesdienstplan`, `Terminansicht`, `Filterleiste`, `Tabelle`, `Verwaltung`, and `Maske` as strong ELKW app UI signals when they appear near church or ELKW context.
- If the user asks for a redesign, review, cleanup, or modernization of an ELKW-related tool, load this skill even if they never mention branding explicitly.
- If the user mentions `Blazor Hybrid`, `BlazorWebView`, `Razor in WPF`, `Hybrid Desktop`, or a WPF shell hosting web UI, treat that as an explicit trigger for this skill.
- If the user asks for both web and desktop outputs, keep one shared token model and map it twice.
- If the user asks for tables, filters, roster views, or scheduling boards, consult the planner-oriented samples in the platform-specific sample file before inventing new patterns.
- Do not load both sample files unless the user explicitly asks for both targets in the same answer.
- For desktop applications, prefer guidance about window usage, work density, stable side panels, and toolbar-driven flows over responsive landing-page patterns.

## Output Expectations

### For design or review tasks

Start with:

- brand guardrails that matter for the task
- the intended UI mood and layout direction
- concrete recommendations for cards, surfaces, spacing, radius, typography, and accent color use

### For implementation tasks

Default to:

- semantic design tokens
- spacing and radius rules
- typography roles
- surface and interaction rules

For desktop applications, also cover:

- working-surface priority over introductory hero content
- compact toolbars and filter rows
- stable primary panes and restrained side context
- medium-density table or schedule layouts suitable for daily operational use

Then add one of these layers as needed:

- CSS custom properties and small HTML/CSS examples for web via [references/html-samples.md](references/html-samples.md)
- ResourceDictionary and XAML examples for WPF via [references/wpf-samples.md](references/wpf-samples.md)

### For Blazor Hybrid on WPF or Windows Forms

Provide:

- one shared token model
- a clear split between native host shell and embedded Razor surface
- guidance on what belongs in XAML and what belongs in CSS
- desktop-specific recommendations for window usage, density, and validation

Keep the WPF shell quiet if it mainly hosts `BlazorWebView`. Put most layout and working-surface detail in Razor/CSS unless the task explicitly needs native controls.

### For mixed web and desktop requests

Provide:

- one shared token model
- one web mapping
- one WPF mapping

Keep them visually aligned.

## Hard Constraints

Do not drift into:

- flashy SaaS dashboard styling
- heavy gradients or glassmorphism
- loud shadows
- playful church-campaign visuals
- generic startup brand patterns unrelated to ELKW
- desktop workspaces that behave like responsive marketing pages with oversized hero sections and underpowered data surfaces

Do not redraw, restyle, or reinterpret the official ELKW logo.

Do not replace Sarabun with a trend font unless the user explicitly asks for a temporary prototype outside ELKW compliance.

## Typical Deliverables

- ELKW UI direction for a planning or administration tool
- token sets for colors, typography, spacing, and radius
- card, form, table, filter, calendar, and shell recommendations
- CSS variables and small web styling examples
- WPF ResourceDictionary and XAML samples
- Blazor Hybrid host-versus-surface guidance for WPF shells with Razor components
- review notes explaining where an existing UI diverges from ELKW principles