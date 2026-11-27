# Design Systems Reference

Blend deliberately. Don’t paste every trend onto every screen.

---

## 1. Material Design 3 / Material You

**Core ideas:** dynamic color, tonal surfaces, expressive shape, clear roles.

### Building blocks
- **Color roles:** primary, secondary, tertiary, error, surface, on-surface, outline
- **Typography scale:** display / headline / title / body / label
- **Shape:** small / medium / large corner radii; pills for search & chips
- **Elevation:** tonal layering first; shadow when overlapping (FAB, menus, sheets)
- **Components:** Navigation bar, FAB / extended FAB, Search bar, Lists, Cards, Badges, Chips

### Material 3 Expressive (newer emphasis)
- Larger, friendlier shapes
- Pill / “gooey” gesture feedback
- Stronger emphasis on primary actions
- Contained content regions (list inside rounded surface)
- Short bottom nav variants; floating toolbars for contextual actions (not always for primary nav)

### When to use MD3
- Android-first or Google-like products
- Productivity apps (mail, chat, drive, LMS tools)
- Systems that need strong component semantics

### MD3 pitfalls
- Over-containerizing every list row
- Glass everywhere (Material prefers stable opaque surfaces for content)
- Multiple filled high-emphasis buttons in one region

---

## 2. Apple Human Interface Guidelines (HIG)

**Core ideas:** Clarity, Deference, Depth.

### Clarity
- Legible type, precise icons, enough margin
- Content primary; chrome secondary

### Deference
- UI supports content; doesn’t compete
- Controls appear when needed

### Depth
- Layers communicate hierarchy (sheets, bars, modals)
- Motion explains spatial relationships

### When to use HIG
- iOS-first products
- Content-forward reading experiences
- Large-title / inset grouped list patterns

---

## 3. Liquid Glass (Apple materials direction)

**What it is:** translucent, refractive functional layer for navigation/controls — not a content fill.

### Correct use
- Tab bars, toolbars, floating control docks
- Clear separation: glass chrome **above** opaque content
- Fallback to solid when Reduce Transparency is on

### Incorrect use
- Frosted list rows / frosted email cards
- Low-contrast text on busy blur
- Glass as brand wallpaper

### Practical rule
> Glass = chrome. Content = opaque.

---

## 4. Recommended blend for cross-platform product UI

Used for “modern redesign reel” quality (e.g. Gmail-style inbox concepts):

| Layer | Approach |
|-------|----------|
| Content list / body | Opaque surfaces, MD3 hierarchy + HIG clarity |
| Category blocks | Soft rounded containment (common region) |
| Primary action | Extended FAB or prominent compose control |
| Bottom chrome | Floating pill nav; optional light glass |
| Feedback | Expressive micro-interactions (select, drag, badges) |
| Density | More whitespace than stock dense Gmail; still scannable |

### Token starter (map to CSS variables)

```css
:root {
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 24px;
  --radius-sm: 8px;
  --radius-md: 16px;
  --radius-lg: 24px;
  --radius-pill: 999px;
  --surface: #f2f2f7;      /* page */
  --surface-elevated: #fff; /* cards/list */
  --on-surface: #1c1c1e;
  --on-surface-muted: #8e8e93;
  --primary: /* brand — avoid default purple */;
  --danger: #ff3b30;
  --success: #34c759;
  --promo: #34c759;
  --elevation-fab: 0 4px 16px rgba(0,0,0,.12);
  --nav-glass: rgba(30,30,30,.72); /* + backdrop-filter when allowed */
  --motion-fast: 150ms;
  --motion-base: 250ms;
}
```

Pick brand primary from product identity — do not default to purple/indigo AI clichés.

---

## 5. Soft UI vs Neumorphism vs Glass

| Style | Use | Avoid |
|-------|-----|-------|
| **Soft UI** (large radii, soft shadow, calm surfaces) | Default modern product look | Over-padding that kills scan speed |
| **Neumorphism** | Rare accents | Forms, dense data, a11y-critical UI |
| **Glassmorphism** | Floating chrome | Content surfaces, long reading |

---

## 6. Platform thumb & reach

- Primary actions in lower half on mobile
- Destructive actions confirm; don’t put flush against Compose
- Bottom nav: 3–5 destinations max (Hick)
