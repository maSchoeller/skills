---
name: ux-interface-design
description: Design, implement, and review usable, accessible interfaces for desktop applications and HTML websites. Use for UI/UX design, HTML/CSS work, WPF, WinUI, Qt, Electron, or other desktop UIs, forms, navigation, dashboards, tables, dialogs, design systems, accessibility, keyboard operation, and prioritizing concrete UX issues.
---

# UX Interface Design

Turn psychology-informed UX heuristics into concrete, testable UI decisions. Prioritize user tasks, platform conventions, and accessibility over decorative novelty.

## Read the right references

- Read [desktop.md](references/desktop.md) for native or hybrid desktop interfaces.
- Read [web-html.md](references/web-html.md) for HTML and browser-based applications.
- For Electron or similar hybrids, read both platform references.
- Read only the individual law files relevant to a concrete decision. Use the table below to select them; do not load every law mechanically.

## Laws at a glance

| Law | Use it for | Reference |
| --- | --- | --- |
| Aesthetic-Usability Effect | visual trust and perceived ease | [file](references/laws/aesthetic-usability-effect.md) |
| Choice Overload | narrowing large option sets | [file](references/laws/choice-overload.md) |
| Chunking | grouping information and tasks | [file](references/laws/chunking.md) |
| Cognitive Bias | testing assumptions and defaults | [file](references/laws/cognitive-bias.md) |
| Cognitive Load | removing needless mental work | [file](references/laws/cognitive-load.md) |
| Doherty Threshold | immediate feedback and perceived speed | [file](references/laws/doherty-threshold.md) |
| Fitts's Law | target size, spacing, and reach | [file](references/laws/fittss-law.md) |
| Flow | focused routine work | [file](references/laws/flow.md) |
| Goal-Gradient Effect | honest progress and completion | [file](references/laws/goal-gradient-effect.md) |
| Hick's Law | reducing decision complexity | [file](references/laws/hicks-law.md) |
| Jakob's Law | familiar platform conventions | [file](references/laws/jakobs-law.md) |
| Law of Common Region | visual grouping by containers | [file](references/laws/law-of-common-region.md) |
| Law of Proximity | spacing and related controls | [file](references/laws/law-of-proximity.md) |
| Law of Prägnanz | simple visual structure | [file](references/laws/law-of-pregnanz.md) |
| Law of Similarity | consistent meaning and appearance | [file](references/laws/law-of-similarity.md) |
| Law of Uniform Connectedness | visual relationships | [file](references/laws/law-of-uniform-connectedness.md) |
| Mental Model | task-oriented concepts and labels | [file](references/laws/mental-model.md) |
| Miller's Law | working-memory-aware grouping | [file](references/laws/millers-law.md) |
| Occam's Razor | removing unneeded complexity | [file](references/laws/occams-razor.md) |
| Paradox of the Active User | contextual help and safe exploration | [file](references/laws/paradox-of-the-active-user.md) |
| Pareto Principle | prioritizing high-value workflows | [file](references/laws/pareto-principle.md) |
| Parkinson's Law | efficient routine completion | [file](references/laws/parkinsons-law.md) |
| Peak-End Rule | critical and closing moments | [file](references/laws/peak-end-rule.md) |
| Postel's Law | resilient input handling | [file](references/laws/postels-law.md) |
| Selective Attention | directing focus and avoiding noise | [file](references/laws/selective-attention.md) |
| Serial Position Effect | ordering lists and commands | [file](references/laws/serial-position-effect.md) |
| Tesler's Law | assigning inherent complexity | [file](references/laws/teslers-law.md) |
| Von Restorff Effect | restrained visual emphasis | [file](references/laws/von-restorff-effect.md) |
| Working Memory | recognition over recall | [file](references/laws/working-memory.md) |
| Zeigarnik Effect | resuming incomplete work | [file](references/laws/zeigarnik-effect.md) |

## Workflow

1. **Establish context.** Inspect the repository, existing components, tokens, and platform conventions. Determine audience, core tasks, input devices, viewport/window constraints, and risk. Ask only when missing information changes a material product decision; otherwise state assumptions.
2. **Model structure.** Prioritize primary tasks. Derive information architecture, navigation, focus order, and relevant normal, empty, loading, success, error, offline, and permission states.
3. **Design interaction.** Use familiar controls. Make the primary action, next useful action, and system status unambiguous. Progressively disclose complexity while keeping routine work efficient and infrequent options reachable.
4. **Choose laws deliberately.** Use only laws that explain a specific decision. Treat them as context-dependent heuristics, never as fixed numeric rules.
5. **Implement accessibly.** Prefer native semantics and standard controls. Support core tasks by keyboard. Never make colour, location, shape, sound, or motion the only signal. Account for zoom/DPI, high contrast, reduced motion, and assistive technology.
6. **Verify task paths.** Test complete user tasks, not isolated screens. Combine automated checks with keyboard, zoom, contrast, and screen-reader tests. Prioritize each finding by impact and provide a verifiable fix.

## Non-negotiable rules

- Prefer recognition over recall; preserve or expose context, selection, history, and relevant values.
- Keep terminology, placement, icons, and interaction consistent within the platform.
- Acknowledge input immediately; communicate long-running work honestly as activity or progress.
- Name destructive actions precisely, confirm them proportionately, and offer undo where possible.
- Explain errors near their cause, retain entered data, and provide a recovery path.
- Make primary actions clear but use emphasis sparingly.
- Use aesthetics to support hierarchy, trust, and comprehension, never to replace usability.
- Do not treat desktop applications as enlarged mobile UIs; use density, windows, pointer precision, keyboard work, and multi-selection where useful.
- Do not derive dark patterns, artificial urgency, or deceptive defaults from psychology effects.

## Output format

### New design

1. **Target and assumptions:** audience, tasks, platform, success criteria.
2. **Structure:** navigation, regions, hierarchy, and controls.
3. **Interaction model:** task paths, keyboard/pointer behavior, progressive disclosure.
4. **States and failures:** feedback and recovery.
5. **Accessibility:** concrete semantics and requirements.
6. **Acceptance criteria:** observable, testable statements.

### UX review

Order findings by severity. For every finding provide **severity**, **finding**, **impact**, **reasoning**, **fix**, and **verification**. Use `critical` for blocked core tasks, data loss, or core accessibility blockers; `high` for serious errors or major inefficiency; `medium` for recurring friction; and `low` for limited refinements. Name a law only when it explains the finding.

### Implementation

Reuse the existing stack, design system, and components. Translate decisions into code and state behavior. Prefer native HTML/framework controls; create custom widgets only with complete semantics, focus handling, and keyboard support. Verify with stack-appropriate automated and manual tests.

## Final check

- Do frequent tasks succeed without needless decisions or memory load?
- Are context, status, selection, and the next action apparent?
- Do core tasks work by keyboard and at enlarged zoom/DPI?
- Are failures preventable, understandable, and recoverable?
- Is every recommendation contextual, implementable, and testable?
