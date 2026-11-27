# Reference: Gmail Redesign Reel — Extracted Decisions

> Source video (local): `C:\Users\Davlat\Videos\ui\SaveVid_Net_…mp4`  
> Duration ~58s · 720×1280 · studied 2026-11-28  
> Instagram reel id: `DgNkOpiA2_S`

This is not a copy of Gmail. It is a **case study** of modern optimization moves the agent must be able to reproduce in other products (including JizPi-LMS).

---

## Intent of the redesign

Take a familiar dense mail inbox and re-express it with:

1. Clearer **visual hierarchy**
2. **Containment** for categories
3. **Time chunking**
4. Stronger **primary action**
5. Modern **floating chrome** (glass nav)
6. **Progressive** metadata and media previews
7. Expressive but short **micro-interactions**

Umbrella labels: UI redesign, Material You / M3 Expressive influence, Apple Liquid Glass chrome, Soft UI spacing.

---

## Beat-by-beat structure

| Time (approx) | Beat | Design lesson |
|---------------|------|---------------|
| 0–3s | Hook + “redesigning Gmail” | State the problem (redesign), not random polish |
| ~3–12s | Baseline inbox | Show starting density / stock patterns |
| ~12–25s | Re-layout begins | Whitespace, selection, bottom chrome emphasis |
| ~25–40s | Containment + chunks | Promotions card, “This evening” / “Afternoon” |
| ~40–50s | Rich row UX | Attachment thumbs, order/security scent, glass dock |
| ~50–58s | Closer | PiP / “which app next?” — peak-end memorable finish |

---

## Concrete optimizations observed

### Hierarchy
- Sender bold/dark; snippet muted gray
- Unread = red dot near time (shape + color)
- Avatars as scan anchors (picture superiority)

### Grouping
- Promotions lifted into its own rounded card + `4 new` badge
- Primary mail in elevated list surface vs page fill
- Time section headers as chunks (Miller)

### Action model
- Extended **Compose** FAB (icon + label), thumb zone
- Bottom destinations limited (Mail / Chat / Meet…) — Hick

### Chrome
- Floating dark pill nav with blur/glass label in reel
- Content remains opaque white/light gray

### Progressive disclosure
- Attachment image chip / thumbnail + count
- Contextual “Expected by Tue, Jan 14”
- Hover/select callouts (“open”, category drag)

### Motion / tool UX
- Selection bounding boxes, drag “Promotions” ghost label
- Feedback is visible and quick (Doherty)

---

## What to copy vs avoid

### Copy
- Hierarchy, chunking, containment for *categories*
- FAB emphasis, badge semantics, attachment scent
- Glass on **nav only**
- Soft radii + 8pt rhythm
- Domain remapping (inbox → LMS feed)

### Avoid blind-copying
- Mouse cursor / Figma selection chrome in production UI
- Influencer face intro as product pattern
- Cat PiP as a required product feature
- Over-animating every row
- Breaking Jakob’s Law so hard users can’t find Search/Compose

---

## Agent reproduction recipe

When asked for “shu videodagidek dizayn”:

1. Load `modern-ui-design` skill + this reference  
2. Keep domain IA (mail → courses/announcements/etc.)  
3. Apply shell pattern from `patterns.md`  
4. Choose brand tokens (not purple default)  
5. Implement states + a11y from `checklist.md`  
6. Deliver with brief system/hierarchy/action/a11y notes  
