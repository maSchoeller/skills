# Desktop Interfaces

Work framework-neutrally and prefer operating-system conventions and standard controls. Apply Windows examples analogically, not mechanically, to other desktop platforms.

## Windows and layout

- Make windows resizable; derive the minimum size from the smallest usable layout.
- Support DPI scaling, long translations, and large text without overlays or hidden core actions.
- Use primary windows for ongoing work, dialogs for bounded decisions, and panels for contextual detail.
- Use modal dialogs sparingly; provide a clear question, a safe default, and specifically named actions.
- Keep restored windows visible on the current monitor arrangement.
- Data-dense workspaces may be compact but must preserve hierarchy and target size.

## Commands, menus, and toolbars

- Keep frequent commands visible and rare commands available through menus or overflow.
- Use context menus as shortcuts, never as the sole path to a core action.
- Use established icons; label unfamiliar ones and treat tooltips as supplementary.
- Disable actions when their existence helps orientation, and explain why when needed.
- Separate destructive commands, name them precisely, and provide undo or proportionate confirmation.

## Tables, trees, and selection

- Expose headings, sort order, filters, selection, and result count.
- Support arrow keys within a widget, `Tab` between regions, and control-appropriate `Space`/`Enter` activation.
- Follow platform conventions for single, range, and multi-selection; preserve selection on refresh where possible.
- Do not put row actions only on hover or in a context menu.
- Handle wide datasets with frozen key columns, scrolling, or details rather than unreadable compression.
- Distinguish no data, no results, and error states.

## Keyboard and focus

- Make every core task possible without a mouse.
- Derive tab order from visual and semantic structure; avoid positive tab indexes.
- Keep focus visible and move it predictably after dialogs, deletion, or dynamic updates.
- Preserve standard shortcuts for copy, save, undo, search, and tab/window navigation.
- Document extra shortcuts and avoid conflicts with the OS, screen readers, and input methods.
- Localize access keys or mnemonics when the platform supports them.
- Let `Esc` cancel only when it cannot silently discard data.

See [Windows keyboard interactions](https://learn.microsoft.com/en-us/windows/apps/develop/input/keyboard-interactions) and [accessibility overview](https://learn.microsoft.com/en-us/windows/apps/design/accessibility/accessibility-overview).

## Pointer, touch, and status

- Size targets by importance and frequency; give small icons larger active areas.
- Do not make hover, double-click, context-click, gestures, or drag-and-drop the only access path.
- Pair drag-and-drop with an alternative, valid-target cues, and result feedback.
- Acknowledge input immediately; show honest activity, progress, and cancellation where appropriate.
- Avoid globally blocking the app for background work; distinguish save, sync, conflict, offline, and unsaved states.
- Use inline feedback for local issues, a status area for passive information, and dialogs only for necessary interruption.

## Accessibility and acceptance

- Use standard controls so name, role, value, state, and actions reach the platform accessibility API; fully automate custom controls.
- Expose labels, icons, table structure, and status changes programmatically.
- Test High Contrast/Forced Colors, 200% DPI, multiple monitors, reduced motion, and a screen reader.
- Accept only when core paths work by mouse and keyboard, focus is stable, the minimum-size/DPI layout is usable, core commands are reachable without hover/context menu, and automation semantics are complete.
