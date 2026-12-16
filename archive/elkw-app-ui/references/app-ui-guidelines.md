# ELKW Application UI Guidelines

These guidelines translate the ELKW public-facing visual tone into application-interface behavior.

## Overall Character

Aim for a UI that feels:

- calm
- orderly
- open
- restrained
- human and trustworthy

The ELKW website reads as bright, spacious, and editorial. Application UIs should preserve that tone while becoming more functional and task-oriented.

## Layout

Use layouts with generous breathing room.

- Prefer clean section rhythm over dense control clusters.
- Group related content in clearly separated zones.
- Use one primary accent area per view instead of many competing highlights.
- Let typography and spacing do most of the visual work.

### App shell guidance

- Keep the app frame quiet and stable.
- Navigation should be visually clear, but not oversized or theatrical.
- Use broad content gutters and steady section spacing.
- Avoid overly dark shells unless the user explicitly asks for a dark theme.

### Desktop application emphasis

- Let the main working surface appear immediately in the first viewport.
- Prefer a compact toolbar or filter row over a large introductory hero block.
- Keep summary information in a short strip or small counters, not large marketing-style cards, when the screen is primarily operational.
- Use the available window width for the primary schedule, table, or roster before expanding narrative side content.
- Treat responsive collapse as a fallback, not as the main layout strategy, for WPF and desktop-first applications.

## Surfaces and Cards

Cards should feel quiet and serviceable.

- Prefer white cards on light neutral backgrounds.
- Use subtle borders before shadows.
- If you use a shadow, keep it shallow and soft.
- Use moderate corner radii, not sharp rectangles and not oversized pills.

### Recommended corner treatment

- Major containers and cards: 12 px equivalent
- Inputs and buttons: 10 px equivalent
- Small badges and pills: 999 px only when a pill shape is semantically useful

### Surface hierarchy

- Canvas: very light neutral
- Card surface: white
- Card border: soft neutral gray
- Active or selected state: violet accent plus a quiet supporting tint or outline

## Typography in UI

- Let headings establish hierarchy without becoming oversized.
- Keep labels clear and direct.
- Use body copy sparingly and with enough line height to feel open.
- Avoid all-caps for major headings.
- Do not introduce a second decorative typeface.

## Forms

Forms should feel dependable and easy to scan.

- Prefer labels above fields.
- Use short helper text below fields when needed.
- Separate sections with spacing first and lines second.
- Highlight focus with a clear violet state.
- Keep validation readable and calm, not alarmist.

### Multi-step flows

- Keep each step visually quiet.
- Show progress in a restrained way.
- Avoid oversized wizard chrome.
- Use section cards only when they help comprehension.

## Tables and Lists

- Prefer medium density over cramped density.
- Make column labels strong enough to support scanning.
- Keep filters and bulk actions visually organized above the table.
- Use subtle row dividers instead of heavy gridlines.
- Selected rows can use a quiet violet-tinted state, but not a saturated fill.

### Filter bars

- Keep filter bars compact but not cramped.
- Use one quiet surface for the full filter row instead of styling each filter as a separate loud badge.
- Make the primary date range, location, or status filter easy to scan first.
- Put reset and apply actions at the edge of the filter row, not in the middle of the control cluster.

### Planning and scheduling views

- Planning screens should feel operational and calm, not like a consumer calendar app.
- Combine summary, filters, and the main schedule surface in a clear top-to-bottom order.
- Keep calendar cells, list rows, or roster slots visually light and evenly spaced.
- Use violet to indicate current selection, active focus, or key assignments, not every event block.
- Differentiate informational states with typography, borders, and soft tints before reaching for saturated fills.

### Hybrid planner layouts

- For service planning tools, a useful default is: page header, filter row, status summary, then either a table or a calendar/list hybrid.
- Keep side panels narrow and purposeful so the main planning surface remains dominant.
- If both table and calendar views exist, keep controls and selection states visually aligned across both.

## Hybrid desktop shells

- When a WPF shell hosts Razor components through `BlazorWebView`, keep the native shell visually quiet and let the working layout live in the Razor surface.
- Share semantic color, spacing, and typography tokens across XAML and CSS so the host background and embedded UI do not drift apart.
- Use desktop window size and density consciously. The goal is stable work rhythm, not a mobile-first or browser-first responsive demo.
- Validate screenshots at realistic desktop sizes and check that the primary work surface is visible without scrolling past large explanatory sections.

## Buttons and Actions

- Primary action: house violet fill or equivalent strong accent treatment
- Secondary action: quiet outline or neutral fill
- Tertiary action: text-style action with clear hover and focus states

Do not fill every action with violet. The accent should keep its meaning.

## States

- Focus: clear, accessible violet emphasis
- Hover: small contrast increase, not dramatic motion
- Selected: violet-led but restrained
- Disabled: low emphasis, still readable

Success, warning, and error states may use conventional semantic colors, but they should remain quieter than the ELKW identity accent.

## Motion

- Keep motion minimal and purposeful.
- Use quick fades or small position shifts.
- Avoid bouncy, glossy, or theatrical transitions.

## Anti-Patterns

Avoid these patterns unless the user explicitly requests an intentional deviation:

- glassmorphism
- strong gradients as the primary brand device
- neon accents
- oversized drop shadows
- overly compact enterprise density
- overly playful consumer-app styling
- hero-banner thinking inside business screens