# ELKW Blazor Hybrid Pattern

Use this reference when the application is a desktop shell with `BlazorWebView` and the working interface is rendered by Razor components.

## Goal

Keep one ELKW visual system across:

- native host shell behavior in WPF or Windows Forms
- embedded Razor components and CSS for the operational surface

## Recommended responsibility split

### Native host shell

- app lifetime and startup behavior
- window title, size, min-size, and native chrome
- host background, icon, and a quiet frame
- truly native integrations such as dialogs, tray, menus, or file pickers when needed

### Razor surface

- page layout and content hierarchy
- desktop toolbar and filter design
- tables, schedule lists, cards, and side panels
- the majority of typography and spacing rules

## Desktop-first layout guidance

- Put the primary working surface near the top of the view.
- Replace large hero introductions with a compact focus or status panel.
- Use a toolbar row for filters and primary actions.
- Keep summary metrics compact so the main table or planning board remains dominant.
- Reserve the right side for context, coordination, or detail information, not generic explanatory text.

## Shared token strategy

Keep the same semantic tokens in both XAML and CSS.

Recommended shared concepts:

- brand accent and deep accent
- canvas, card surface, filter surface, and soft border
- selected, hover, and focus states
- spacing scale and radius scale
- Sarabun typography roles

The implementation does not have to share one physical file, but the values should be intentionally mirrored.

## Validation expectations

- Validate the embedded surface at realistic desktop sizes such as 1280 px to 1440 px widths.
- Check that the primary planning surface is visible without scrolling past large explanatory regions.
- Confirm that the host shell and Razor surface still feel like one ELKW application.
- When reviewing, call out any places where the desktop shell still behaves like a responsive web landing page.

## Anti-patterns

- using responsive collapse as the main strategy for a fixed desktop window
- oversized summary cards that push the work surface down
- duplicating styling logic across WPF and CSS without a shared token model
- trying to solve all layout concerns in XAML when the UI is actually implemented in Razor