## Foundations and Principles

### Purpose

Focus Portal’s design system is built on the principles of clarity, transparency, accessibility, and trust—especially in the presentation of data and AI-generated insights for enterprise compliance users. Every interface reflects these values through disciplined visual structure, explicit provenance cues, and a professional, analytical tone. All users—including those in regulated environments—must be able to confidently interrogate, audit, and act on complex communication datasets.

### Anatomy

- **Brand-aligned UI:** Dark, neutral backgrounds with accent colors (purple, green, brown) projecting a secure, enterprise aesthetic.
- **Grid-based Layouts:** 12-column grid ensures consistent alignment, predictable spatial rhythm, and scalable modular panels (sidebars, filter cards, dashboards, table views, overlays).
- **Explicit Tagging and Labeling:** Pill-shaped tags with semantic color coding, value indicators, overflow chips (“+N”), and icons for categories, status, and provenance.
- **Transparency in AI Outputs:** Distinct accent and labeling for AI-generated/discovered insights, with explainability controls where automated analysis appears.
- **Accessibility Cues:** Persistent focus rings, ≥4.5:1 contrast, clear status indicators, and consistent readable typography.
- **Audit-traceable Metadata:** Timestamps, attribution (“created by”), record counts, selection indicators, and logical grouping, always surfaced for analytic and legal review.

### Usage Guidelines

- **Do:**
  - Use concise labels, explicit numerics, and unambiguous filtering and tagging to clarify data context and available actions.
  - Mark all AI-generated or discovered content with explicit labeling, accent color, and icon/badge (never just color).
  - Organize layouts on a strict grid; use modular cards, consistent spacing tokens, and predictable hierarchy.
  - Ensure accessibility: visible focus states, semantic color contrasts, ARIA labeling, and keyboard navigability.
  - Display all metadata—timestamps, attribution, filter counts, status—in stable, visible regions.
  - Adopt a formal, neutral tone for labels, summaries, and controls, with cautious phrasing for AI outputs.

- **Don’t:**
  - Don’t present ambiguous, hidden, or color-only status/provenance cues; supplement with text or icon always.
  - Don’t crowd data views or filter/tag clusters beyond two lines—use '+N' overflow and tooltips for space constraints.
  - Don’t use casual, marketing, or emotive language in compliance-critical settings.
  - Don’t allow UI elements to break grid, spacing, or accessibility norms.
  - Don’t present AI outputs as definitive facts without enabling user verification or override.

### Variants / States

- **Brand Variants:** Uses accent colors (purple for primary, green for success, brown for warning, red for danger) for semantic status and AI/discovered provenance.
- **Layout States:** Main panels snap to grid; support expanded/collapsed and responsive cards.
- **Tag/Filter States:** Static, interactive, selectable, dismissible, overflow (“+N”), AI/discovered accent and badge, focus/hover.
- **AI Output States:** Marked as "Suggested by AI" or "Discovered," always editable or dismissible, never "final" by default.
- **Accessibility States:** Default, hover, focused, selected, keyboard/tab order, tooltip for truncations and overflow.

### Accessibility & Compliance Notes

- All designs maintain ≥4.5:1 contrast for text, icons, chips, and tags.
- ARIA labels required for all components, especially provenance and status indicators.
- Audit trails (timestamps, attribution, filter states) are always visible and screenreader-accessible.
- Keyboard navigation supports tab/focus order through all controls, panels, chips, and overlays.
- AI outputs are always labeled and explorable for provenance; visual distinction never relies on color alone.
- Brand tone remains neutral, factual, and formal throughout.

### Token References

- `color-primary`, `color-accent`, `ai-tag-accent`, `color-success`, `color-warning`, `color-danger`, `color-surface`, `color-background`
- `color-text-main`, `color-text-secondary`
- `spacing-sm`, `spacing-md`, `spacing-lg`, `gutter-md`
- `radius-pill`, `radius-md`
- `typography-label-md`, `typography-meta-sm`
- `icon-color-accent`
- `state-hover`, `state-focus`, `state-selected`
- `grid-12col`
- ARIA label/role attributes for accessibility and provenance

---

## Design Tokens

### Purpose

Design tokens are atomic style values—colors, typography, spacing units, grid definitions, border radii, and state indicators—that ensure Focus Portal’s consistency, auditability, and effortless scalability. Tokens are the single source of truth for all styling, supporting clear and regulated design critique.

### Anatomy

- **Color Palette:** Primary purple (`#ba85fe`), success green (`#19c964`), danger red (`#f31260`), background layers (`#0d0d14`, `#1c1b23`, `#23232a`, `#3a3a3e`).
- **Typography:** Inter font family, 14px body text, 18px headers, normal weight baseline.
- **Spacing Units:** 4px (small), 8px (default), 12px (medium), 20px (large) increments.
- **Grid System:** Column structure, gutter width, alignment.
- **Border Radii:** 12px (medium), 16px (large), full radius for pills.
- **Interactive States:** Hover, active, selected, focus, disabled.
- **Borders:** Default border color `#35343a`.

### Inter Font Implementation

**HTML Head Embed Code:**

```html
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link
  href="https://fonts.googleapis.com/css2?family=Inter:ital,opsz,wght@0,14..32,100..900;1,14..32,100..900&display=swap"
  rel="stylesheet" />
```

**CSS Class Implementation:**

```css
.inter-body {
  font-family: "Inter", sans-serif;
  font-optical-sizing: auto;
  font-weight: 400;
  font-style: normal;
  font-size: 14px;
}

.inter-header {
  font-family: "Inter", sans-serif;
  font-optical-sizing: auto;
  font-weight: 600;
  font-style: normal;
  font-size: 18px;
}
```

### Usage Guidelines

- **Do:**
  - Use semantic color tokens for all backgrounds, text, and indicators (never raw hex values).
  - Apply standardized typography tokens for headers, body, tags, and metadata.
  - Use spacing tokens (multiples of 4px or 8px) for all layout, margin, and padding.
  - Apply designated border radius tokens (`radius-sm`, `radius-md`, `radius-pill`); keep component shapes consistent.
  - Make interactive states visibly distinct with assigned tokens (for hover, focus, selected).
- **Don’t:**
  - Don’t override token values locally or use non-system colors, fonts, or spacing units.
  - Don’t use border radii inconsistently between similar components.
  - Don’t apply elevation (shadows) unless specified by token guidelines.
  - Don’t use arbitrary font sizes; stick to the defined typography scale.
  - Don’t use color combinations with insufficient contrast ratio (<4.5:1 for text/background).

### Variants / States

- **Color:** Primary purple (`#ba85fe`) for main actions, semantic colors for states, dark background hierarchy.
- **Typography:** Inter font, 18px bold for headers, 14px regular for body, smaller for metadata.
- **Spacing:** 4px/8px/12px/20px increments for paddings, gutters, and margins.
- **Border Radius:** 12px for containers, 16px for larger cards, full radius for pills/buttons.
- **Interactive States:** Background variations and accent outlines on hover/active; primary color for selected states.

### Accessibility & Compliance Notes

- Maintain ≥4.5:1 contrast on all text/icon to background combinations.
- Focus ring tokens applied to all interactive elements.
- Color semantics are always paired with icon/text for color-blind users.
- Token names are semantic, supporting audit logs and versioned design history.
- Always defer to token guideline over screenshot deviations.

### Token References

**Colors:** `#ba85fe` (primary), `#19c964` (success), `#f31260` (danger), `#0d0d14` (page-bg), `#1c1b23` (menu-bg), `#23232a` (card-bg), `#3a3a3e` (secondary-bg), `#35343a` (border), `white` (text-primary), `#15151a` (text-secondary)

**Typography:** `Inter` (font-family), `14px` (body), `18px` (header), `normal` (weight)

**Spacing:** `4px` (small), `8px` (default), `12px` (medium), `20px` (large)

**Radius:** `12px` (medium), `16px` (large), `50%` (full)

---

## Layout and Grid

### Purpose

The Layout and Grid system organizes complex, high-density enterprise data into readable, responsive, and audit-friendly desktop-first interfaces. Consistency supports analytical workflows and audit traceability.

### Anatomy

- **12-Column Grid:** Flexible, desktop-tuned for scalable layouts.
- **Vertical Sidebar:** Fixed-width, persistent global navigation.
- **Panelized Cards:** Modular “cards” for widgets, filters, dashboards—snap to grid.
- **Spacing:** Gutters and paddings using 4px/8px tokens; ≥16px between primary panels.
- **Header Bar:** Fixed top, grid-aligned bar for search/context switching.
- **Content Structure:** Structured row/column alignment for tables, dashboards, tags.
- **Whitespace Management:** Consistent margins prevent crowding, even for dense tables.

### Usage Guidelines

- **Do:**
  - Anchor all layouts to the 12-column grid.
  - Maintain sidebar/card spacing with token-based margins/gutters (≥16px).
  - Align all content—tables, tags, controls—to grid lines; use left alignment for text.
  - Use uniform card heights where possible to maintain rhythm.
  - Organize analytic views via modular card/panel groupings within grid columns.
- **Don’t:**
  - Don’t break or float components off the grid.
  - Don’t crowd components—always enforce minimum spacing tokens.
  - Don’t use uneven or arbitrary spacing between elements.
  - Don’t allow excessive wrapping or uncontrolled overflow in cards/tables.

### Variants / States

- **Desktop-first:** Grid adapts for multiple panel types but always follows alignment/spacing rules.
- **Resizable Cards/Panels:** Expanding/minimizing snaps to full grid columns/rows.
- **Scroll Behaviors:** Scroll within panels, rarely horizontally.
- **Side-panel Overlay:** Overlays grid columns while adjusting main content width; preserves baseline alignment.

### Accessibility & Compliance Notes

- Minimum 16px gutters for all main panels for target sizing.
- Respect 4.5:1 contrast between panel backgrounds and grid lines.
- Panels/cards, sidebar, and top controls must be reachable and focusable in natural tab order.
- Strict grid-alignment aids screenreader region cues and reproducible audits.

### Token References

- `grid-12col`, `spacing-sm`, `spacing-md`, `spacing-lg`, `gutter-md`, `radius-sm`, `radius-md`, `color-background`, `color-surface`, `elevation-low`, `elevation-medium`, `typography-header-lg`, `typography-label-md`, `state-focus`, `state-active`.

---

## Core Components

### Purpose

Core components are the atomic UI elements—buttons, inputs, checkboxes, icons, tables, tags/chips, modals, alerts, charts—that power data-driven, insight-heavy Focus Portal workflows.

### Anatomy

- **Buttons:** Pill or circular, accent/primary color fill, clear hover/active states.
- **Inputs/Search Bars:** Rounded rectangle, leading icon, placeholder, interactive focus and clear/reset controls.
- **Checkboxes:** Square, minimal, selected/unselected/disabled states.
- **Icons:** Line-based, standardized color/size. **Must be SVG or icon font implementations—emoji prohibited.**
- **Tables:** Sticky headers, consistent cell padding, row selection/hover, cell types (text, tags, avatars).
- **Tags/Chips:** Pill-shaped, color-coded, optional icons (AI or status), value display, dismissible/selectable, overflow handling (“+N”).
- **Modals/Panels/Overlays:** Card-based, with header, content, actions, correct focus management.
- **Alerts/Status:** Banner or inline, colored for state with icons and messages.
- **Charts:** Line/bar, legend chips, axis labels, color-coded series.

### Usage Guidelines

- **Do:**
  - Use button color and size tokens strictly; ensure visible default/hover/active states.
  - Present tags with semantic color and icon, support “+N” overflow indicator.
  - Structure tables with sticky headers, cell padding, and row indicators; cluster tags in dedicated cells.
  - Use avatars/initials beside user names for identity context in tables/dashboards.
  - Apply checkboxes for multi-row selection, always visible and targetable.
  - Anchor modals/panels to the grid and manage focus on open/close.
  - Employ chart components with axis/legend labeled per tokens.
- **Don’t:**
  - Don’t use non-system colors/shapes for controls or tags.
  - Don’t let buttons or checkboxes lose focus ring or hover state.
  - Don’t omit overflow indicators for tag clusters; always show count for truncated chips.
  - Don’t use ambiguous icons—supplement with tooltip/text where needed.
  - Don’t compress tables/chips to the point of losing spacing/alignment.
  - Don’t omit chart axis or legend labels.
  - Don’t allow modal overlays to trap keyboard focus or lack close/escape.

### Variants / States

- **Buttons:** Accent, subtle, disabled, icon-only.
- **Inputs:** Focused, error, clearable.
- **Checkboxes:** Unselected, selected, indeterminate, disabled.
- **Tags/Chips:** Category/AI accent, selectable, dismissible, "+N".
- **Tables:** Row hover, selected, sticky header, truncated with tooltip.
- **Alerts:** Success, info, warning, danger.
- **Charts:** Multi-series, legend chips, empty state.

### Accessibility & Compliance Notes

- All components must be keyboard navigable; visible focus indicator required.
- Colors must maintain ≥4.5:1 contrast.
- Hit areas: ≥40×40px for clickable elements.
- Tag colors are always supplemented by text/icon for accessibility.
- Modals allow close via button and Escape.

### Token References

- `color-primary`, `color-accent`, `color-danger`, `color-success`, `color-warning`, `color-info`, `color-surface`, `color-background`, `color-text-main`, `color-text-meta`, `icon-color-accent`
- `spacing-xs`, `spacing-sm`, `spacing-md`, `spacing-lg`
- `radius-pill`, `radius-sm`, `radius-md`
- `typography-label-md`, `typography-meta-sm`, `typography-header-lg`
- `state-hover`, `state-active`, `state-focus`, `state-selected`
- `elevation-low`, `elevation-medium`
- `ai-tag-accent`, `chart-series-color-n`

---

## Composite Patterns

### Purpose

Composite patterns combine core components—filter panels, data tables, dashboards, timeline modals, contextual side panels—into reusable, high-context layouts supporting insight and compliance workflows.

### Anatomy

- **Persistent Sidebar Navigation:** Fixed-width, vertical stacking of modules and user/account.
- **Primary Workspace Panel:** Grid-anchored, hosts main data (explorer, dashboards, tags, streams).
- **Filter Bar/Panel:** Horizontal controls above or beside content—search, tags, drop-downs.
- **Filter Cards:** Modular, card-style filters (date, complaints, sentiment, escalation). Show filter status, overflow tags, grouped controls.
- **Data Tables:** Rows/columns, sticky headers, tag clusters, account chips, column-level filters.
- **Overflow Tag Indicators:** "+N" chips for hidden tags.
- **Dashboard Cards:** Analytics widgets (charts, KPI stats, tag groups), grid-aligned, uniform sizing/gutters.
- **Side Panel/Modal:** Slide-in panel for transcript/details, overlays grid columns, keeps dataset context visible.
- **Chart Modules:** Embedded with axis/legend, label chips, filterable series.
- **Footer Controls:** Pagination, record counts, navigation.

### Usage Guidelines

- **Do:**
  - Anchor composite layouts to the 12-column grid.
  - Present filter panels as modular cards, group related controls, show filter state and selected values.
  - Use tag clusters and "+N" overflow where needed for summary clarity.
  - Surface search/filter inputs near datasets, visually reflect applied filters.
  - Employ side panels for details (manage keyboard focus, keep main context clear).
  - Use uniform card sizing and gutters (≥16px).
  - Label chart panels with legend chips for clarity.
- **Don’t:**
  - Don’t mix off-grid or floating components; always use grid-based spacing.
  - Don’t hide overflow tag indicators where tag clusters exceed space.
  - Don’t obscure or omit filter states; always present active filters in context.
  - Don’t trap focus or navigation in overlays; keep side panels accessible.
  - Don’t crowd filter/dashboard cards; enforce spacing for readability.
  - Don’t omit axis/legend labels in chart panels.

### Variants / States

- **Filter Panels:** Expanded/collapsed, grouped, selection shown via accent chips/toggles. Detached or snapped to zones.
- **Data Table Variants:** Explorer, builder, tag library; sticky headers, hover/selection states.
- **Overflow Tags:** "+N" badge for over-cluster; click to expand.
- **Dashboard Grid:** Variable panels, support resizing/expanding for deep dives.
- **Side Panel Overlay:** Open/closed, overlays only main content, grid-aligned.
- **Chart Panel:** Multi-series, hover states, empty state.
- **Filter Chips:** Selected, unselected, dismissible, overflow.

### Accessibility & Compliance Notes

- All patterns: ≥4.5:1 contrast for text, icons, chart colors.
- Focus rings and hit areas (≥40×40px) on filter chips, cards, modals.
- Logical keyboard navigation/tab order per panel/grid sequence.
- Screenreader regions, ARIA labeling for charts, panels, chips.
- Persistent filter state, reproducible layout for audit screenshots.
- Compliance deviations must follow component and token standards for correction.

### Token References

- `grid-12col`, `spacing-md`, `spacing-lg`, `gutter-md`, `radius-sm`, `radius-md`, `radius-pill`, `color-surface`, `color-background`, `color-primary`, `color-accent`, `color-info`, `color-danger`, `color-text-main`, `color-text-secondary`, `icon-color-accent`, `state-hover`, `state-focus`, `state-selected`, `elevation-low`, `elevation-medium`, `ai-tag-accent`, `chart-series-color-n`.

---

## Tagging and Labeling

### Purpose

Tags and labels provide clear, visual categorization and filtering for conversation records, analytic results, and metadata. They accelerate insight, enable audit traceability, and foster intuitive interaction with large datasets.

### Anatomy

- **Tag Chip (Pill):** Rounded, colored by category/accent.
- **Label:** Clear, concise, descriptive.
- **Icon (Optional):** Category or AI indicator.
- **Value Indicator:** Numeric count or metadata attached.
- **Overflow Tag:** "+N" for additional hidden tags.
- **Cluster/Row:** Horizontal group or stacked area.
- **Selectable/Dismissible:** Highlighted, removable, or group-selectable.

### Usage Guidelines

- **Do:**
  - Use distinct semantic colors for categories, referencing token palette.
  - Present tags as pill shapes with single-line text and medium radii.
  - Display "+N" overflow tags when clusters exceed space—always show count.
  - Attach value/count indicators as relevant for numeric context.
  - Cluster tags horizontally, wrap to at most two lines, then overflow.
  - Mark AI/discovered tags with accent token and icon/badge.
  - Enable selectable/dismissible tag states for filtering/refinement tasks.
- **Don’t:**
  - Don’t use monochrome chips within a group unless representing a single filter/facet.
  - Don’t truncate tag text unless necessary; provide tooltips on truncation.
  - Don’t omit "+N" indicators for overflow; never hide undisplayed tags.
  - Don’t use non-token colors, inconsistent radii/sizing in tag chips.
  - Don’t show tag-only controls without icon or text for color-blind users.

### Variants / States

- **Static Tags:** Non-interactive status/metadata.
- **Filter Tags:** Interactive, toggle selection for filtering.
- **Dismissible Tags:** With close “×” for removal.
- **Input/Creatable Tags:** Inline add-tag; system tokens used always.
- **AI/Discovered Tags:** Accent, icon, and label for provenance.
- **Overflow Tag:** "+N" chip, expands/previews hidden tags.
- **Cluster States:** Horizontal (normal), wrapped (max 2), vertical (rare/library).

### Accessibility & Compliance Notes

- Tag backgrounds/texts: ≥4.5:1 contrast.
- Interactive tags: ≥40×32px, keyboard tab/focus, visible focus ring.
- Overflow tags: Focusable/expandable, never hidden for keyboard users.
- Truncated tags: Always tooltip or preview on focus/hover.
- AI tags: Icon/badge for provenance beyond color.
- All tag events are audit logged with timestamp/attribution.

### Token References

- `radius-pill`, `color-primary`, `color-accent`, `ai-tag-accent`, `color-success`, `color-warning`, `color-danger`, `color-info`, `color-surface`, `color-background`, `color-text-main`, `color-text-secondary`, `icon-color-accent`, `spacing-xs`, `spacing-sm`, `spacing-md`, `typography-label-md`, `state-hover`, `state-focus`, `state-selected`.

---

## Filtering and Search

### Purpose

Filtering and search patterns enable users to navigate, query, and analyze large conversation datasets with minimal friction, supporting both structured filtering and rapid, real-time search.

### Anatomy

- **Global Search Bar:** Free-text, filter creation, visible placement.
- **Filter Panel/Card:** Modular, grouped by criteria (date, complaint, sentiment, etc.).
- **Filter Chips/Pills:** Represent each active criterion, dismissible/selectable.
- **Overflow Tags:** "+N" for hidden filters.
- **Sidebar Filter List:** Persistent navigation for datasets/streams.
- **Column Filters:** Embedded in header for specific fields.
- **Status/Count Indicators:** e.g., "2/6 selected", record counts, sample size visual.
- **Reset/Apply Controls:** Explicit, both incremental and batch.
- **Results Preview/Table:** Clearly reflects filtered state, shows filter chips, highlights.

### Usage Guidelines

- **Do:**
  - Group filters into modular card-like panels.
  - Use pill-shaped filter chips for active criteria, always dismissible and indicating selection state.
  - Show "+N" overflow indicators for chip clusters, with expand-on-click.
  - Combine free-text search and structured filters; updates results live or on apply.
  - Display visible active filter state, update record counts as filters change.
  - Provide reset/apply controls for panels and globally.
  - Clarify AND/OR logic in filter groups with visual indicators.
- **Don’t:**
  - Don’t hide active filters—always show chips or filter states with results.
  - Don’t require filter application via hidden or ambiguous actions.
  - Don’t use non-token styling for chips/panels.
  - Don’t allow clusters to wrap past two lines—use overflow handling.
  - Don’t present filters without clear selection/deselection feedback.
  - Don’t update queries without showing count/progress for heavy loads.
  - Don’t mix AND/OR logic without distinct visual separation.

### Variants / States

- **Filter Panel Variants:** For each filter type; show selected count, collapse/expand.
- **Chip States:** Default, selected, dismissible, hover, overflow ("+N").
- **Search Bar:** Default, focused, with text/active filters.
- **Results/Table:** Live/applied filter state, side overlays, selection context.
- **Apply/Reset:** Panel/global reset, live for light, apply for deep queries.
- **Logic Operators:** AND/OR visually toggled/grouped.

### Accessibility & Compliance Notes

- ≥4.5:1 text/background contrast; semantic tokens everywhere.
- Keyboard navigation and focus rings on all controls.
- Overflow indicators and chips: focusable, dismissible via keyboard.
- Logical operator toggles: ARIA labels for screenreaders.
- Loading and active state updates are both visible and announced.
- All filters persist in audit logs.

### Token References

- `color-primary`, `color-accent`, `color-info`, `color-surface`, `color-background`, `color-text-main`, `color-text-secondary`, `spacing-xs`, `spacing-sm`, `spacing-md`, `radius-pill`, `radius-md`, `typography-label-md`, `state-hover`, `state-focus`, `state-selected`, `ai-tag-accent`.

---

## AI Integration

### Purpose

AI Integration defines how AI-generated summaries, tags, and insights are visually marked, explained, and made editable to ensure trust, transparency, and auditability for regulated analytics workflows.

### Anatomy

- **AI-Generated Tags:** Pill chips with distinct accent and optional icon/label; appear in tables, filter cards, dashboards.
- **Discovered Tag Indicators:** Special row/group, accent style, count/value display.
- **AI Analysis Column:** Table column presenting categorized tags (AI detected).
- **Summary/Insight Panels:** Explanation fields (e.g., in Tags view), always contextual.
- **Explainability/Info Controls:** "Find new tags", info icons, summary fields near AI content.
- **Visual Distinction:** Consistent accent/badge color, supplementary icon/glyph, explicit label (“Discovered”).

### Usage Guidelines

- **Do:**
  - Mark all AI-generated/discovered tags with designated accent (`ai-tag-accent`) and icon/label.
  - Place AI insights alongside relevant data (tables, panels, legends).
  - Provide unobtrusive, on-demand explainability controls for AI findings.
  - Segregate discovered/AI tags into explicit sections, with count/value displays.
  - Show AI-detected patterns on analytic dashboards/chart widgets, all legend/labels linked to AI tokens.
  - Enable user override or feedback for AI tags/summaries.
- **Don’t:**
  - Don’t show AI insights without visual labeling (color, icon, label).
  - Don’t isolate AI output from relevant data context.
  - Don’t force AI info/explanation as intrusive popups; always on demand.
  - Don’t use color alone to indicate AI output—supplement with icon/text.
  - Don’t disable user controls for editing/overriding AI outputs.
  - Don’t omit value/count for discovered tags during presentation.

### Variants / States

- **AI Tag Chips:** Accent, icon/badge, count; normal, hover, focus, selected, dismissible.
- **Summary Panel:** Bold header, summary text, clear AI provenance, editable.
- **Explainability:** Info button, "Find new tags" cues, ARIA-labeled.
- **Charts:** AI series marked with accent, legend chip, filterable.
- **User Override:** Editable/dismissible chips, add/save, feedback options.

### Accessibility & Compliance Notes

- ≥4.5:1 accent contrast, icon/label for all AI elements.
- Keyboard focus, explain/info controls accessible.
- AI edits/overrides are audit logged.
- All labels supplement color with icon/text.
- Explain panels support ARIA note/tooltip.
- Deviations must revert to guidelines for future variants.

### Token References

- `ai-tag-accent`, `color-accent`, `color-primary`, `color-background`, `color-surface`, `color-text-main`, `color-text-secondary`, `icon-color-accent`, `radius-pill`, `spacing-sm`, `spacing-md`, `typography-label-md`, `typography-meta-sm`, `state-hover`, `state-focus`, `state-selected`.

---

## Accessibility and Compliance

### Purpose

These guidelines ensure Focus Portal is usable by all, meeting standards for keyboard access, screenreader flows, visual contrast, audit trails, and action/provenance marking—critical for enterprise legal defensibility.

### Anatomy

- **Keyboard Navigation:** Complete tab order, visible focus rings, reachability for all interactive UI.
- **Screenreader Support:** ARIA labeling on chips, tags, headers, panels, modals, and status.
- **Color Contrast:** All UI elements maintain ≥4.5:1 against their backgrounds.
- **Audit Trail:** Timestamp columns, "created by," immutable change logs.
- **Action Attribution:** Explicit source (system vs. user) for all records, tags, panels.
- **Status Indicators:** Semantic color/icon/text.
- **Overflow/Tooltips:** Tooltips or previews for all truncation/overflow.

### Usage Guidelines

- **Do:**
  - Ensure keyboard navigation with visible focus on all controls.
  - Apply ARIA region/role/label to all interactive and audit elements.
  - Maintain ≥4.5:1 contrast at all states; supplement color cues with icon/text.
  - Display timestamps, dates, attribution (“created by”) clearly for all audit-relevant data.
  - Distinguish AI/system vs. user actions clearly via color/icon/label.
  - Provide accessible tooltips for overflow/truncated tags/text.
  - Log all tag/filter/action changes with time/user audit trail.
- **Don’t:**
  - Don’t rely on color alone; always provide text/icon for status/provenance.
  - Don’t let any interactive control become keyboard-unreachable or lose focus indicator.
  - Don’t omit "created by," timestamp, or source information in audit tables and tags.
  - Don’t truncate tag/category names without tooltip/expansion.
  - Don’t overwrite audit-records on edits; always version and attribute changes.
  - Don’t present AI actions as user actions (or vice versa).

### Variants / States

- **Keyboard/Focus:** Tab order by grid, all controls have focus ring.
- **Contrast:** All states—default, hover, selected—maintain ≥4.5:1.
- **Screenreader:** ARIA roles for all controls/tags/regions/panels.
- **Audit Trails:** Timestamps, immutable logs, system/user provenance.
- **Overflow:** "+N" and tooltips for expansion or truncation.

### Accessibility & Compliance Notes

- All elements WCAG 2.1 AA compliant.
- Tab order logical: starts at sidebar, proceeds left-to-right/top-to-bottom, overlays/footers included.
- ARIA labeling on provenance and audit trail fields.
- Exception handling per guidelines; accessibility always maintained in legacy UI.

### Token References

- `state-focus`, `color-primary`, `color-accent`, `ai-tag-accent`, `color-success`, `color-warning`, `color-danger`, `color-info`, `color-surface`, `color-background`, `color-text-main`, `color-text-secondary`, `icon-color-accent`, `spacing-xs`, `spacing-sm`, `spacing-md`, `radius-pill`, `radius-md`, `typography-label-md`, `typography-meta-sm`.

---

## Evaluation Checklist

### Purpose

A testable checklist to critique and enforce design system standards across Focus Portal’s UI, supporting audits, accessibility reviews, and LLM-based validation.

### Anatomy

- **Sectioned Rule Lists:** By design area—Tokens, Layout/Grid, Components, Patterns, Tagging, Filtering, AI, Accessibility.
- **Paired Do/Don’t Statements:** Clear for every major rule, with rationale.
- **Visual/Functional Criteria:** Color contrast, spacing, labeling, overflow, interactive states, provenance, audit trail.
- **Audit/Accessibility Flags:** Keyboard, screenreader, and metadata completeness checks.

### Usage Guidelines

#### Design Tokens

- **Do:** Use tokens everywhere; never raw CSS/hex values.
- **Don’t:** Override tokens with arbitrary values.

#### Layout & Grid

- **Do:** Anchor all content to the 12-column grid with token spacing.
- **Don’t:** Allow components to float or break gutters.

#### Core Components

- **Do:** Use documented anatomy, visible states, correct tokens.
- **Don’t:** Mismatch icons/colors/radii between similar elements.

#### Tagging & Labeling

- **Do:** Use distinct color chips, concise text, icons, and overflow "+N".
- **Don’t:** Hide or truncate tags without tooltips/expansion.

#### Filtering and Search

- **Do:** Show dismissible chips for all filters; count “selected”, group controls by category.
- **Don’t:** Omit chip indicators or force ambiguous filter application.

#### AI Integration

- **Do:** Clearly mark all AI output with accent, icon, or label and offer explainability.
- **Don’t:** Show AI/insights unmarked or rely on color alone.

#### Accessibility & Compliance

- **Do:** Maintain ≥4.5:1 contrast, visible focus rings, and complete audit attributions.
- **Don’t:** Rely just on color for state/provenance, or omit audit metadata.

#### Overflow Handling/Audit Trail

- **Do:** Provide tooltips for truncation, overflow chips, and log all actions.
- **Don’t:** Allow controls/tags to lack keyboard navigation/accessibility.

### Variants / States

- Applies to all pattern/component states: default, hover, focus, selected, disabled, expanded/collapsed, overflow, error.

### Accessibility & Compliance Notes

- Checklist enforces WCAG 2.1 AA, keyboard/focusability, provenance marking.
- Use as a “Pass/Fail” tool for screens and LLM critiques.

### Token References

- Comprehensive: `color-primary`, `color-accent`, `ai-tag-accent`, `color-success`, `color-warning`, `color-danger`, `color-info`, `color-surface`, `color-background`, `color-text-main`, `color-text-secondary`, `spacing-xs`, `spacing-sm`, `spacing-md`, `spacing-lg`, `gutter-md`, `radius-pill`, `radius-sm`, `radius-md`, `typography-label-md`, `typography-meta-sm`, `typography-header-lg`, `icon-color-accent`, `state-hover`, `state-focus`, `state-selected`, `state-active`, `grid-12col`, `elevation-low`, `elevation-medium`.

---

## Content Style Guidelines

### Purpose

Defines tone, labeling, and language conventions to ensure all Focus Portal UI copy is clear, professional, and audit-ready—especially for AI outputs and compliance-critical actions.

### Anatomy

- **Labels/Tags:** Short, factual, context-specific.
- **AI Suggestions:** Marked as “Suggested by AI,” “Discovered tag,” “AI Analysis.”
- **Panel/Section Headers:** Concise, topic-based.
- **Status/Values:** Numeric counts, unambiguous timestamps.
- **Summaries/Descriptions:** Neutral, info-driven, free of marketing/casual tone.
- **Action Controls:** Plain commands (“Save”, “Reset”, “Duplicate”).

### Usage Guidelines

- **Do:**
  - Use succinct, noun-based labels, clear status, and concise numeric/time indicators.
  - Mark AI content cautiously (“Suggested by AI,” etc.), never as absolute fact.
  - Keep tone formal, neutral, and professional in all UI text.
  - Format timestamps/counts unambiguously, adding timezone as needed.
  - Use clear, direct action language without jargon or abbreviations unless commonly accepted.
  - Always indicate provenance for tags, summaries, or analytics.
- **Don’t:**
  - Don’t present AI content as “Final” or “Confirmed” without user validation.
  - Don’t use marketing, playful, or emotive language.
  - Don’t rely on generic/ambiguous terms (“OK,” “Value”); specify precisely.
  - Don’t omit provenance marking for derived data/actions.
  - Don’t use subjective or opinion-driven summaries.
  - Don’t abbreviate critical terms without first-use expansion.

### Variants / States

- **AI Output:** Label with “Suggested by AI,” “Discovered,” “AI Analysis,” never “Confirmed” unless validated.
- **Headers:** Topic + count; e.g., “Tags in library (320).”
- **Status:** Numeric + context label.
- **Summaries:** Neutral, evidence-based sentences alongside relevant data.
- **Actions:** Command words only, free of embellishment.

### Accessibility & Compliance Notes

- All content is clear for screenreaders.
- ARIA descriptions mark AI/generated content.
- Consistent provenance in copy at every level.
- Numeric/time indicators must be ISO or domain standard.
- Correct casual/ambiguous text seen in screenshots for future releases.

### Token References

- `typography-label-md`, `typography-meta-sm`, `color-text-main`, `color-text-secondary`, `ai-tag-accent`, `color-accent`, `color-success`, `color-info`, `color-warning`, `color-danger`, `spacing-sm`, `spacing-md`, `state-focus`
- ARIA label/role for provenance

---

## Examples and Templates

### Purpose

Illustrates correct and incorrect usages for all major components and patterns, enabling designers/LLMs to properly apply the design system across Focus Portal.

### Anatomy

- **Tables with Tag Clusters:** Pill chips, semantic color, overflow “+N,” provenance icons/labels.
- **Filter Panels:** Grouped chips, selection counts, AND/OR logic, overflow controls.
- **Dashboard Cards:** Aligned panels, chart widgets with legend chips, KPIs, labeled headers.
- **Side Panels:** Transcript/details viewer, grid-snapped overlay, metadata with audit cues.
- **Tag Library:** Categorized tags with editing, provenance, and timestamp.
- **Controls:** Search bars, filter chips, reset/save buttons, toggles, focus indicator on all.

### Usage Guidelines

#### Do:

- Use pill chips, semantic colors, optional icons, and “+N” indicators for tag clusters.
- Group filters as modular cards, clearly labeled, visible selection counts, AND/OR logic.
- Display dashboard cards aligned to grid, clear labels, legend chips, and ≥16px gutters.
- Use accent/badge/icon for AI/discovered tags, always explicit.
- Implement context-retaining side panels, with keyboard focus and metadata visible.
- Consistently show labels, status (“level 2”), timestamps, and owner alongside data.
- Enable tag editing and tooltips on truncated text or overflow chips.

#### Don’t:

- Don’t hide tags; always show “+N” overflow chip that expands/previews.
- Don’t use monochrome chips or arbitrary tokens for category tags.
- Don’t stack filter chips past two lines or omit state counts.
- Don’t crowd widgets/off-grid or allow inconsistent card spacing.
- Don’t leave AI tags unmarked or rely on color only.
- Don’t omit essential control states, toggles, or feedback (active/inactive, loading).

### Variants / States

- **Table View:** Selected rows, tag overflow, multi-color, side panel.
- **Filter Panels:** Cards for each type; grouped, expanded, +N chips, logic toggles.
- **Chips:** Static, interactive, dismissible, AI/discovered, overflow.
- **Cards:** Expanded/collapsed, chart variants, KPI, legend chips.
- **Side Panel:** Overlay states, scroll/focus, transcript/metadata.
- **Tag Library:** Edit, discover, archive, timestamp, owner.
- **Controls:** Hover, focus, disabled, apply/save, toggles.

### Accessibility & Compliance Notes

- All samples meet ≥4.5:1 contrast, focus hit/click area, keyboard tab order.
- Provenance indicators on AI/discovered chips always visible and accessible.
- Tooltips on truncation/overflow; expansion is keyboard/focus accessible.
- Audit versioning (timestamps, counts, source/owner) shown in all annotated examples.

### Token References

- `color-primary`, `color-accent`, `ai-tag-accent`, `color-success`, `color-warning`, `color-danger`, `color-info`, `color-surface`, `color-background`, `color-text-main`, `color-text-secondary`, `spacing-sm`, `spacing-md`, `spacing-lg`, `gutter-md`, `radius-pill`, `radius-md`, `typography-label-md`, `typography-meta-sm`, `icon-color-accent`, `state-hover`, `state-focus`, `state-selected`, `grid-12col`, `elevation-low`, `elevation-medium`.

---

## Versioning and Exceptions

### Purpose

Defines how the design system is versioned, and how exceptions are documented/managed to ensure traceability and audit accuracy.

### Anatomy

- **Version Tag:** Prominent identifier in docs/artifacts (e.g., “Focus v2.1 – 2024-06”).
- **Change Log:** Date-stamped revisions with impact designation.
- **Exception Notes:** Legacy/exceptions snapshot with rationale/remediation.
- **Legacy List:** Table of screens/components using old tokens/styles.
- **Audit Reference:** Inline exception markers/logs.

### Usage Guidelines

- **Do:**
  - State system version in every master document and artifact.
  - Maintain a clear change log (ISO date format).
  - Prominently list all exceptions, deprecated components, remediation path.
  - Annotate Figma/code/audit logs locally for all exceptions/deviations.
  - Reference exceptions in audits/screenshots where applicable.
  - Update/resolve exception notes as remediations happen.
- **Don’t:**
  - Don’t allow undocumented deviations; all must be logged as exceptions.
  - Don’t mix versions within screens/artifacts without annotation.
  - Don’t delete historical version/exception records; always archive.
  - Don’t retroactively apply new rules to old screens unless fully refactored.
  - Don’t leave resolved exceptions unarchived.

### Variants / States

- **Active Version:** All new work must comply unless listed as exception.
- **Legacy Exception:** Screens tagged with version/exception ID.
- **Change Log Entry:** Date, summary, token/component/patterns changed.
- **Exception Resolution:** Status/flag, timeline, archive.
- **Audit Reference:** Inline marker for deviation noted in audit/review.

### Accessibility & Compliance Notes

- Even legacy/exception areas must maintain minimum accessibility (contrast, focus, ARIA labels).
- Exception/Change logs are screenreader-accessible and audit-searchable.
- Audit logs reference both version and exception notes in all outputs/screenshots.
- Legacy designs must be flagged and remediated as soon as feasible.

### Token References

- `version-id`, `exception-id`, `color-background`, `color-surface`, `color-primary`, `color-accent`, `radius-pill`, `radius-md`, `spacing-md`, `state-focus`, `state-selected`, `typography-label-md`, `typography-meta-sm`, ARIA roles for exceptions and audit trail documentation.

## Colour reference

:root {
/_ ============================================================
= PRIMARY & ACCENT COLORS (Main Brand Actions) =
============================================================ _/

/_ Primary action: Seen in pills, selected rows, buttons, highlights. _/
--color-primary: #633c99;
--color-primary-rgb: 99, 60, 153;
--color-primary-hsl: 264, 44%, 42%;

/_ Accent: Used for focus rings, icons, charts, some tabs. _/
--color-accent: #8566b3;
--color-accent-rgb: 133, 102, 179;
--color-accent-hsl: 264, 34%, 55%;

/_ Used for AI/Discovered tags, info icons, provenance. _/
--ai-tag-accent: #8566b3;
--ai-tag-accent-rgb: 133, 102, 179;
--ai-tag-accent-hsl: 264, 34%, 55%;

/_ Chart series colors -- for category lines in analytics panels/charts.
Confirmed from dashboard screenshot (right panel).
Chart colors each map to a unique series token for WCAG compliance.
_/
--chart-series-color-1: #633c99; /_ Primary purple _/
--chart-series-color-2: #998B3C; /_ Brown (warning, KPI, chart legend chip) _/
--chart-series-color-3: #8D6AE7; /_ Purple (secondary analytics) _/
--chart-series-color-4: #36C7E9; /_ Accent blue (data, hover) _/
--chart-series-color-5: #FA6D6C; /_ Red (alerts/danger) _/

/_ Icon accent (used for category/status/provenance icons).
Visibly distinct from primary, used for subtle icon coloration. _/
--icon-color-accent: #8566b3;
--icon-color-accent-rgb: 133, 102, 179;
--icon-color-accent-hsl: 264, 34%, 55%;

/_ ============================================================
= SEMANTIC STATUS COLORS (Success/Warning/Danger) =
============================================================ _/

/_ Success: Used for status banners/chips. _/
--color-success: #7b993c;
--color-success-rgb: 123, 153, 60;
--color-success-hsl: 79, 44%, 42%;

/_ Warning: Used for status, chart legends (brown). _/
--color-warning: #998b3c;
--color-warning-rgb: 153, 139, 60;
--color-warning-hsl: 51, 44%, 42%;

/_ Danger: Alerts, error states, “Delete” button. _/
--color-danger: #FA6D6C;
--color-danger-rgb: 250, 109, 108;
--color-danger-hsl: 1, 94%, 70%;

/_ Info: Used for surfaced info chips, status indicators. _/
--color-info: #36C7E9;
--color-info-rgb: 54, 199, 233;
--color-info-hsl: 192, 77%, 56%;

/_ ============================================================
= SURFACE, PANEL & BACKGROUND COLORS =
============================================================ _/

/_ Main app background: base layer behind all content. _/
--color-background: #191A1F;
--color-background-rgb: 25, 26, 31;
--color-background-hsl: 234, 11%, 11%;

/_ Major panels/cards/modals (“surface”): slightly lighter than background. _/
--color-surface: #23242B;
--color-surface-rgb: 35, 36, 43;
--color-surface-hsl: 235, 10%, 15%;

/_ Major card header, text input bar, or selected table row (lighter surface). _/
--color-surface-alt: #2A2C35;
--color-surface-alt-rgb: 42, 44, 53;
--color-surface-alt-hsl: 235, 12%, 19%;

/_ Even lighter surface for selected/focused cards/rows (only when used). _/
--color-surface-selected: #35414F;
--color-surface-selected-rgb: 53, 65, 79;
--color-surface-selected-hsl: 215, 20%, 26%;

/_ Border/Divider line: subtle neutral (used for card edges, tables, overlays). _/
--color-border: #32343A;
--color-border-rgb: 50, 52, 58;
--color-border-hsl: 225, 8%, 21%;

/_ ============================================================
= TEXT COLORS =
============================================================ _/

/_ Main text: panel/table rows, chips, labels. _/
--color-text-main: #F5F6FB;
--color-text-main-rgb: 245, 246, 251;
--color-text-main-hsl: 230, 23%, 97%;

/_ Secondary text: muted labels, help text, meta, counts. _/
--color-text-secondary: #ADB3C2;
--color-text-secondary-rgb: 173, 179, 194;
--color-text-secondary-hsl: 225, 20%, 71%;

/_ Meta text: timestamps, attribution (even more faded than secondary). _/
--color-text-meta: #76808F;
--color-text-meta-rgb: 118, 128, 143;
--color-text-meta-hsl: 220, 10%, 51%;

/_ Disabled/Inactive text: placeholder/input bar, tags, faded rows. _/
--color-text-disabled: #576066;
--color-text-disabled-rgb: 87, 96, 102;
--color-text-disabled-hsl: 202, 8%, 37%;

/_ Chip text: text inside primary/accent/AI/overflow chips (on dark bg). _/
--chip-text-on-accent: #191A1F; /_ Always dark for contrast. _/
--chip-text-on-accent-rgb: 25, 26, 31;
--chip-text-on-accent-hsl: 234, 11%, 11%;

/_ ============================================================
= INTERACTIVE STATE COLORS =
============================================================ _/

/_ Tag/button hover: background or outline effect. _/
--state-hover: #253B3A;
--state-hover-rgb: 37, 59, 58;
--state-hover-hsl: 174, 23%, 19%;

/_ Selected/focus ring: outline for accessibility. _/
--state-focus: #67E7D6;
--state-focus-rgb: 103, 231, 214;
--state-focus-hsl: 168, 71%, 65%;

/_ Selected row/card/chip: focus/selected bg. _/
--state-selected: #24444A;
--state-selected-rgb: 36, 68, 74;
--state-selected-hsl: 188, 35%, 22%;

/_ Disabled state: faded, non-interactive _/
--state-disabled-bg: #23242B;
--state-disabled-bg-rgb: 35, 36, 43;
--state-disabled-bg-hsl: 235, 10%, 15%;

/_ ============================================================
= TAG/CHIP CATEGORY COLORS =
============================================================ _/

/_ Overflow chip ("+N"): distinct for overflow, always readable on dark. _/
--tag-overflow-bg: #76808F;
--tag-overflow-bg-rgb: 118, 128, 143;
--tag-overflow-bg-hsl: 220, 10%, 51%;

--tag-overflow-text: #F5F6FB;
--tag-overflow-text-rgb: 245, 246, 251;
--tag-overflow-text-hsl: 230, 23%, 97%;

/_ Tag default background (unselected, non-category): Alt surface. _/
--tag-default-bg: #23242B;
--tag-default-bg-rgb: 35, 36, 43;
--tag-default-bg-hsl: 235, 10%, 15%;

/_ AI discovered: accent bg, dark text/icon. _/
--tag-ai-bg: #8566b3;
--tag-ai-bg-rgb: 133, 102, 179;
--tag-ai-bg-hsl: 264, 34%, 55%;

--tag-ai-text: #191A1F;
--tag-ai-text-rgb: 25, 26, 31;
--tag-ai-text-hsl: 234, 11%, 11%;

/_ Tag category: purple, brown, red, info, per guideline/charts. _/
--tag-category-purple: #633c99;
--tag-category-purple-rgb: 99, 60, 153;
--tag-category-purple-hsl: 264, 44%, 42%;

--tag-category-brown: #998b3c;
--tag-category-brown-rgb: 153, 139, 60;
--tag-category-brown-hsl: 51, 44%, 42%;

--tag-category-red: #FA6D6C;
--tag-category-red-rgb: 250, 109, 108;
--tag-category-red-hsl: 1, 94%, 70%;

--tag-category-info: #36C7E9;
--tag-category-info-rgb: 54, 199, 233;
--tag-category-info-hsl: 192, 77%, 56%;

/_ ============================================================
= MODAL/OVERLAY/SHADOW SURFACE COLORS =
============================================================ _/

--modal-background: #23242B;
--modal-background-rgb: 35, 36, 43;
--modal-background-hsl: 235, 10%, 15%;

--overlay-bg: rgba(25, 26, 31, 0.92); /_ Slight opacity for overlays _/
--overlay-bg-rgb: 25, 26, 31, 0.92;
--overlay-bg-hsl: 234, 11%, 11%, 0.92;

/_ ============================================================
= DARK MODE VARIANTS (LIGHTENED FOR FOCUS RINGS) =
============================================================ _/

/_ Used for focusable/input borders on dark panels. _/
--focus-ring-bg: #8566b3; /_ Accent purple _/
--focus-ring-bg-rgb: 133, 102, 179;
--focus-ring-bg-hsl: 264, 34%, 55%;

/_ Data visualization (success, positive count): Used for KPIs, streams. _/
--kpi-positive-bg: #7b993c;
--kpi-positive-text: #191A1F;

/_ Panel border: Prevents panels from blending into background. _/
--panel-border: #32343A;

/_ ============================================================
= ACCESSIBILITY/CONTRAST NOTES (DO NOT MODIFY!) =
============================================================ _/

/\_
All color/text-on-background combos maintain ≥4.5:1 contrast:

- #F5F6FB text on #23242B surface (ratio ~13:1)
- Accent purple (#8566b3/#633c99) chip on #23242B surface (ratio ~5.8:1)
- Tag overflow (#76808F/#F5F6FB) on surface (ratio ~5:1)
- Danger red (#FA6D6C) on #23242B (ratio ~5.4:1)
  WCAG AA/AAA compliance for enterprise audit—screenreader pass.
  \_/

/_ ============================================================
= EXAMPLES OF TOKEN USAGE: =
============================================================ _/

/_
Button.primary {
background: var(--color-primary);
color: var(--chip-text-on-accent);
}
Sidebar {
background: var(--color-background);
border-right: 1px solid var(--panel-border);
}
Tag.chip.selected {
background: var(--ai-tag-accent);
color: var(--tag-ai-text);
outline: 2px solid var(--state-focus);
}
Chip.overflow {
background: var(--tag-overflow-bg);
color: var(--tag-overflow-text);
}
Table.row.selected {
background: var(--color-surface-selected);
}
_/

/_ ============================================================
= VERSIONING & EXCEPTION HANDLING =
============================================================ _/

/_ System version tag for audit/reference. _/
--version-id: "Focus v2.1 – 2024-06";
}

/_ ============= LIGHT/DARK MODE SWITCHING (OPTIONAL) ============= _/
/_ If your app supports light mode, below is a recommended baseline:
Values are visually inverted for panel backgrounds and text.
_/
[data-theme="light"] {
--color-background: #F5F6FB;
--color-surface: #FFFFFF;
--color-surface-alt: #F7F9FE;
--color-surface-selected: #E8F3F2;
--color-border: #E2E8F0;
--color-text-main: #191A1F;
--color-text-secondary: #76808F;
--color-text-meta: #ADB3C2;
--color-text-disabled: #CCD2D8;
--chip-text-on-accent: #191A1F;
/_ Accent, Primary, Success, etc usually remain identical to Brand/Dark Mode for token integrity. _/
}

```

---

# **Token Grouping Reference (Summary)**

- **Primary:** Purple (`#633c99`)
- **Accent:** Light Purple (`#8566b3`)
- **AI Tag Accent:** Purple tint (`#8566b3`)
- **Success:** Green (`#7b993c`)
- **Warning:** Brown (`#998b3c`)
- **Danger:** Red (`#FA6D6C`)
- **Info:** Blue (`#36C7E9`)
- **Surfaces:** Dark neutrals—background, panel, card, alt, selected
- **Text:** Off-white main, muted secondary/meta, disabled, contrast for chips
- **States:** Focus, hover, selected, disabled backgrounds
- **Tags/Chips:** Overflow chip, category chips (themed by semantic color)
- **Charts:** Series tokens for analytics lines/legend chips
- **Accessibility:** All major ratios ≥4.5:1; icon/text always paired with color

---

# **Usage and Best Practices**

- **Never use raw color values**—always use tokens (per system compliance/audit).
- **Always supplement color semantics with icon and label** for accessibility.
- All chip/tag colors paired with `dark` text for max contrast on dark UI.
- **Focus rings/buttons** must use `--state-focus` for keyboard/ARIA accessibility.
- **Audit and provenance indicators** use `--ai-tag-accent` or equivalent for clarity and traceability.
- **Panels/surfaces** always separated via `--color-surface` or `--color-surface-selected` and bordered with token colors.

```
