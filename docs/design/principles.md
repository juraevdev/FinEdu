# Design Principles Reference

Canonical knowledge for modern product UI. Apply these when redesigning or building screens.

---

## 1. Gestalt (perception grouping)

| Principle | Meaning | UI application |
|-----------|---------|----------------|
| **Proximity** | Near items feel related | Keep sender/subject/snippet tight; separate rows with padding |
| **Similarity** | Same look = same type | Uniform row structure, avatar size, icon style |
| **Common Region** | Shared boundary = group | Card / container around Promotions or section |
| **Continuity** | Eye follows lines/flows | Consistent left rail of avatars; aligned timestamps |
| **Figure–Ground** | Foreground vs background | Elevated FAB/nav over content; scrims for sheets |
| **Prägnanz** | Prefer simplest reading | Clear shapes; avoid ambiguous overlapping chrome |
| **Uniform Connectedness** | Linked elements feel related | Chips under a row; badge attached to icon |

---

## 2. Laws of UX (decision & cognition)

| Law | Rule | Design move |
|-----|------|-------------|
| **Fitts’s Law** | Bigger + closer = faster | Large Compose FAB in thumb zone |
| **Hick’s Law** | More choices = slower | Few top-level nav items; progressive disclosure |
| **Miller’s Law** | ~7±2 in working memory | Chunk lists by time/category |
| **Chunking** | Group into meaningful units | “This evening”, “Afternoon”, Promotions card |
| **Jakob’s Law** | Match known patterns | Keep search, compose, star/unread conventions |
| **Doherty Threshold** | Feedback < ~400ms | Instant press/ripple; optimistic UI |
| **Aesthetic–Usability Effect** | Pretty feels usable | Polish spacing, type, motion — without hiding function |
| **Cognitive Load** | Reduce mental work | Hierarchy, whitespace, fewer competing accents |
| **Von Restorff** | Different item stands out | One primary CTA; unread dots; promo badge |
| **Serial Position** | First/last remembered | Critical actions at top/bottom |
| **Peak–End Rule** | Peak + end shape memory | Satisfying compose/send; clear empty/success ends |
| **Tesler’s Law** | Complexity conserved | Hide complexity in system, not in user path |
| **Occam’s Razor** | Fewest assumptions | Prefer simpler layout that still works |
| **Postel’s Law** | Liberal input, strict output | Forgiving search/forms; consistent UI output |
| **Goal-Gradient** | Closer to goal = more drive | Progress cues in multi-step flows |
| **Zeigarnik** | Incomplete tasks stick | Show unfinished assignments/unread clearly |
| **Selective Attention** | Users see goal-related only | Don’t bury primary action in chrome noise |

---

## 3. Visual hierarchy

Order of attention for list/detail UIs:

1. **Identity** — avatar / brand mark  
2. **Primary text** — sender or title (bold, high contrast)  
3. **Secondary** — subject / key fact  
4. **Tertiary** — snippet (muted)  
5. **Meta** — time, star (smaller, edge-aligned)  
6. **Status** — unread dot, badge (small but high-contrast)

Rules:

- Never make snippet compete with sender
- Use weight + color before adding boxes
- One accent color job per region

---

## 4. Layout & spacing

- **Base unit:** 4px; prefer **8px rhythm**
- **Touch target:** ≥ 44×44 px (prefer 48)
- **List row:** breathing room > maximum density for “modern” redesigns
- **Margins:** consistent horizontal inset (16–20 mobile)
- **Sections:** header label + group; don’t rely only on hairline dividers
- **Containment:** use a container when the group is a distinct interactive region (category card, sheet, floating dock) — not for every row by default

---

## 5. Interaction design

### Affordance
Controls must look actionable (shape, elevation, contrast). Don’t fake buttons as plain text without cue.

### Feedback
Every action → visible response (ripple, highlight, check, toast, skeleton).

### Progressive disclosure
Show summary first; details on hover/expand/open (e.g. delivery date chip, attachment preview).

### Micro-interactions
Short, purposeful: select, drag reorder, badge count, pull-to-refresh. No ornamental looping motion.

### Required states
`default | hover/focus | pressed | selected | disabled | loading | empty | error | success`

---

## 6. Content UX

- **Scannability:** avatars + bold names beat walls of text
- **Picture superiority:** thumbnails for attachments when useful
- **Information scent:** chips/icons hint type (security, order, promo, photo)
- **Non-color status:** pair red unread with shape (dot) + weight, not color alone
- **Labels:** critical nav icons need text or very strong convention

---

## 7. Accessibility (baseline)

- Text contrast WCAG **AA** (normal ≥ 4.5:1, large ≥ 3:1)
- Don’t rely on color alone for meaning
- Focus rings for keyboard
- `prefers-reduced-motion` → cut/simplify animation
- `prefers-reduced-transparency` → opaque chrome instead of glass
- Hit targets and spacing usable one-handed on mobile

---

## 8. Motion principles

| Use | Duration | Notes |
|-----|----------|-------|
| Color/opacity feedback | 100–150ms | Instant feel |
| Component move/expand | 200–300ms | Standard UI |
| Expressive gesture (drag, morph) | spring / 300–450ms | Material Expressive |
| Page transition | 300–400ms | Shared axis / fade+slide |

Easing: prefer standard decelerate for enter; accelerate for exit. Never block input with long animation.
