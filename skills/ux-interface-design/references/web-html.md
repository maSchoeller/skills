# HTML Web Interfaces

Use WCAG 2.2 AA as the minimum target unless a stricter requirement applies. Prefer semantic HTML over ARIA and native controls over reconstructed widgets.

Sources: [WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/), [WAI-ARIA Patterns](https://www.w3.org/WAI/ARIA/apg/patterns/), and [keyboard interface guidance](https://www.w3.org/WAI/ARIA/apg/practices/keyboard-interface/).

## Structure and navigation

- Set document language, a unique title, heading hierarchy, landmarks, and a skip link where repeated navigation precedes main content.
- Use links for navigation and buttons for actions; align visible labels with accessible names.
- Mark the current location visually and semantically in navigation, breadcrumbs, or steps.
- Keep DOM and focus order aligned; avoid positive `tabindex` values.
- On SPA route changes, update title, focus, and appropriate status communication.

## Responsive layout and reflow

- Remain usable at 400% zoom or narrow view without two-dimensional page scrolling, except for genuinely two-dimensional content.
- Adapt layout to content rather than device widths; support enlarged text and text spacing without loss.
- Do not lock orientation without functional necessity.
- For data tables, choose scrolling, key columns, or a detail view based on the task; do not distort meaning by blindly turning tables into cards.

## Forms

- Use persistent, programmatically associated labels; do not use placeholders as labels.
- Group options with `fieldset`/`legend` or equivalent semantics.
- Explain purpose, format, required status, and limits before input; use autocomplete and suitable types where appropriate.
- Validate at an appropriate moment; give long forms an error summary plus inline errors.
- Explain errors concretely, retain input, suggest correction, and move focus purposefully.
- Make legal, financial, or data-changing input reviewable, correctable, or reversible.

## Dialogs and widgets

- Prefer native controls; use WAI-ARIA roles only with their complete keyboard model.
- In modals, set and contain focus, make the background inert, and return focus logically on close.
- Support `Esc` without data loss and provide a visible close action.
- Programmatically expose open, selected, expanded, invalid, and disabled states.
- Keep hover/focus content dismissible, reachable, and stable.

## Status and dynamic content

- Acknowledge activation immediately and prevent duplicate submission.
- Announce confirmations, asynchronous results, and errors with appropriate live regions or focus movement.
- Distinguish loading, empty, no-results, error, and offline states.
- Represent determinate and indeterminate progress honestly; offer cancel/retry where appropriate.
- Avoid disruptive layout shifts.

## Visual and semantic accessibility

- Meet contrast: 4.5:1 for normal text, 3:1 for large text, and sufficient non-text contrast for controls and meaningful graphics.
- Keep focus clearly visible and unobscured by overlays or sticky regions.
- Make targets sufficiently large or spaced under WCAG 2.2; give important targets more room.
- Never communicate meaning through colour, form, position, sound, or motion alone.
- Respect `prefers-reduced-motion`, Forced Colors, and user preferences.
- Choose native elements; ARIA adds semantics but not keyboard behavior.
- Build names from visible text/labels, describe images by purpose, and use genuine table headers.

## Test matrix and acceptance

1. Exercise core paths with `Tab`, `Shift+Tab`, arrows, `Enter`, `Space`, and `Esc`: no trap, logical order, visible focus.
2. Test 200% text enlargement and 400% zoom: no content or function loss.
3. Measure text, control, and focus contrast; verify meaning without colour.
4. Use a screen reader to verify names, roles, values, headings, landmarks, errors, dialogs, and status.
5. Test required fields, invalid input, correction, retention, and completion.
6. Test reduced motion, pause/stop, captions, and alternatives where relevant.
7. Run axe, Lighthouse, or equivalent and manually verify the results.

Accept only when native semantics provide standard interaction, core tasks work with keyboard, screen reader, and 400% zoom, focus stays controlled, errors are recoverable, and responsive variants retain content, order, meaning, and function.
