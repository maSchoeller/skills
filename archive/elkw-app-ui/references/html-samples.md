# ELKW HTML Samples

Use this file when the user wants implementation-ready guidance for web interfaces.

This file is self-contained so the skill can read only one sample file for HTML and CSS work.

## Shared Semantic Tokens For Web

The values below combine official ELKW brand colors with neutral implementation scaffolding for application surfaces.

### Core tokens

| Token | Value | Purpose |
| --- | --- | --- |
| `font.family.base` | `Sarabun, sans-serif` | Base UI typeface |
| `font.weight.light` | `300` | Light support copy |
| `font.weight.regular` | `400` | Body text |
| `font.weight.semibold` | `600` | Labels and section titles |
| `font.weight.bold` | `700` | Page titles |
| `color.brand.primary` | `#8D197C` | Primary ELKW accent |
| `color.brand.deep` | `#591855` | Strong accent or anchor color |
| `color.neutral.700` | `#474F60` | Neutral structure and supporting text |
| `color.surface.canvas` | `#F5F6F8` | App background |
| `color.surface.card` | `#FFFFFF` | Card and panel background |
| `color.border.soft` | `#D8DCE2` | Quiet borders and separators |
| `color.text.primary` | `#000000` | Main text |
| `color.text.secondary` | `#474F60` | Secondary text |
| `color.surface.filter` | `#EEF1F4` | Quiet filter row background |
| `color.state.selected` | `#F3E7F0` | Soft selected background |
| `color.state.focus` | `#8D197C` | Focus outline and active ring |
| `radius.control` | `10px` | Inputs and buttons |
| `radius.card` | `12px` | Cards and large panels |
| `space.1` | `4px` | Tight spacing |
| `space.2` | `8px` | Small spacing |
| `space.3` | `12px` | Compact rhythm |
| `space.4` | `16px` | Base spacing |
| `space.5` | `24px` | Section interior spacing |
| `space.6` | `32px` | Major layout spacing |
| `space.7` | `40px` | Wide page breathing room |

## CSS Custom Properties

```css
:root {
  --elkw-font-family: "Sarabun", sans-serif;
  --elkw-font-weight-light: 300;
  --elkw-font-weight-regular: 400;
  --elkw-font-weight-semibold: 600;
  --elkw-font-weight-bold: 700;

  --elkw-color-brand-primary: #8d197c;
  --elkw-color-brand-deep: #591855;
  --elkw-color-neutral-700: #474f60;

  --elkw-color-canvas: #f5f6f8;
  --elkw-color-surface: #ffffff;
  --elkw-color-border-soft: #d8dce2;
  --elkw-color-text-primary: #000000;
  --elkw-color-text-secondary: #474f60;
  --elkw-color-filter-surface: #eef1f4;
  --elkw-color-selected-surface: #f3e7f0;

  --elkw-radius-control: 10px;
  --elkw-radius-card: 12px;

  --elkw-space-1: 4px;
  --elkw-space-2: 8px;
  --elkw-space-3: 12px;
  --elkw-space-4: 16px;
  --elkw-space-5: 24px;
  --elkw-space-6: 32px;
  --elkw-space-7: 40px;
}
```

## Minimal Card And Form Shell Sample

### HTML

```html
<section class="elkw-page">
  <header class="elkw-page-header">
    <h1>Service Planning</h1>
    <button class="elkw-button-primary">Create plan</button>
  </header>

  <div class="elkw-card">
    <h2>Sunday Service</h2>
    <p>Assign liturgy, music, volunteers, and room details.</p>
  </div>
</section>
```

### CSS

```css
body {
  margin: 0;
  font-family: var(--elkw-font-family);
  color: var(--elkw-color-text-primary);
  background: var(--elkw-color-canvas);
}

.elkw-page {
  padding: var(--elkw-space-6);
}

.elkw-page-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: var(--elkw-space-4);
  margin-bottom: var(--elkw-space-5);
}

.elkw-page-header h1 {
  margin: 0;
  font-weight: var(--elkw-font-weight-bold);
}

.elkw-card {
  padding: var(--elkw-space-5);
  background: var(--elkw-color-surface);
  border: 1px solid var(--elkw-color-border-soft);
  border-radius: var(--elkw-radius-card);
  box-shadow: 0 2px 8px rgba(71, 79, 96, 0.06);
}

.elkw-card h2 {
  margin: 0 0 var(--elkw-space-2);
  font-weight: var(--elkw-font-weight-semibold);
}

.elkw-card p {
  margin: 0;
  color: var(--elkw-color-text-secondary);
}

.elkw-button-primary {
  border: 0;
  border-radius: var(--elkw-radius-control);
  padding: 10px 16px;
  font: inherit;
  font-weight: var(--elkw-font-weight-semibold);
  color: #ffffff;
  background: var(--elkw-color-brand-primary);
}
```

## Planning, Table, And Filter Sample

Use this pattern for church planning tools, volunteer scheduling, room assignment, or service coordination screens.

### Structural pattern

Use this order:

1. page title and primary action
2. filter bar
3. small status or summary strip
4. primary planning surface such as table, schedule list, or calendar/list hybrid

### HTML

```html
<section class="elkw-planner-page">
  <header class="elkw-page-header">
    <div>
      <h1>Service Planner</h1>
      <p class="elkw-subtle">Coordinate volunteers, rooms, music, and liturgy.</p>
    </div>
    <button class="elkw-button-primary">New service</button>
  </header>

  <div class="elkw-filter-bar">
    <label>
      <span>Period</span>
      <select>
        <option>May 2026</option>
      </select>
    </label>
    <label>
      <span>Location</span>
      <select>
        <option>Stuttgart Center</option>
      </select>
    </label>
    <label>
      <span>Status</span>
      <select>
        <option>Open assignments</option>
      </select>
    </label>
    <button class="elkw-button-secondary">Reset</button>
  </div>

  <div class="elkw-summary-strip">
    <div class="elkw-summary-card">
      <strong>12</strong>
      <span>Upcoming services</span>
    </div>
    <div class="elkw-summary-card">
      <strong>8</strong>
      <span>Open volunteer roles</span>
    </div>
  </div>

  <div class="elkw-card">
    <table class="elkw-table">
      <thead>
        <tr>
          <th>Date</th>
          <th>Service</th>
          <th>Location</th>
          <th>Assignments</th>
        </tr>
      </thead>
      <tbody>
        <tr class="is-selected">
          <td>Sun 24 May</td>
          <td>Pentecost Service</td>
          <td>Stiftskirche</td>
          <td>3 open</td>
        </tr>
        <tr>
          <td>Thu 28 May</td>
          <td>Evening Prayer</td>
          <td>Gemeindehaus</td>
          <td>Complete</td>
        </tr>
      </tbody>
    </table>
  </div>
</section>
```

### CSS

```css
.elkw-planner-page {
  padding: var(--elkw-space-6);
}

.elkw-subtle {
  margin: 4px 0 0;
  color: var(--elkw-color-text-secondary);
}

.elkw-filter-bar {
  display: grid;
  grid-template-columns: repeat(3, minmax(140px, 1fr)) auto;
  gap: var(--elkw-space-3);
  margin-bottom: var(--elkw-space-4);
  padding: var(--elkw-space-4);
  background: var(--elkw-color-filter-surface);
  border: 1px solid var(--elkw-color-border-soft);
  border-radius: var(--elkw-radius-card);
}

.elkw-filter-bar label {
  display: grid;
  gap: 6px;
  font-weight: var(--elkw-font-weight-semibold);
}

.elkw-filter-bar select {
  min-height: 40px;
  border: 1px solid var(--elkw-color-border-soft);
  border-radius: var(--elkw-radius-control);
  padding: 0 12px;
  font: inherit;
  background: #ffffff;
}

.elkw-button-secondary {
  align-self: end;
  min-height: 40px;
  border: 1px solid var(--elkw-color-border-soft);
  border-radius: var(--elkw-radius-control);
  padding: 0 14px;
  font: inherit;
  background: #ffffff;
}

.elkw-summary-strip {
  display: flex;
  gap: var(--elkw-space-3);
  margin-bottom: var(--elkw-space-4);
}

.elkw-summary-card {
  display: grid;
  gap: 2px;
  min-width: 180px;
  padding: var(--elkw-space-4);
  background: #ffffff;
  border: 1px solid var(--elkw-color-border-soft);
  border-radius: var(--elkw-radius-card);
}

.elkw-table {
  width: 100%;
  border-collapse: collapse;
}

.elkw-table th,
.elkw-table td {
  padding: 14px 12px;
  text-align: left;
}

.elkw-table thead th {
  font-weight: var(--elkw-font-weight-semibold);
  border-bottom: 1px solid var(--elkw-color-border-soft);
}

.elkw-table tbody tr {
  border-bottom: 1px solid var(--elkw-color-border-soft);
}

.elkw-table tbody tr.is-selected {
  background: var(--elkw-color-selected-surface);
}
```

## Usage Notes

- Treat these tokens as the web expression of the ELKW design system.
- If the user asks for more components, extend the token model before extending the examples.
- Keep HTML and CSS examples calm, bright, and low-noise.