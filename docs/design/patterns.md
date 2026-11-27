# Modern Product UI Patterns

Patterns distilled from high-end mobile redesigns (reference: Gmail inbox redesign reel — search, promotions containment, time-chunked list, extended Compose FAB, floating glass nav, attachment previews, progressive chips).

---

## 1. App shell

```
┌─────────────────────────────┐
│ status / dynamic island     │
│ [menu]  ( search )   (A)    │  ← pill search; avatar outside or inside
│                             │
│ ┌ Promotions ── 4 new ──┐   │  ← category containment
│ └───────────────────────┘   │
│                             │
│ This evening                │  ← chunk header
│  ○  Sam ……… 6:11 ●          │
│     Photos…  [thumb ×3]     │
│  ○  Square …                │
│ Afternoon                   │
│  ○  …                       │
│                             │
│              ( ✎ Compose )  │  ← extended FAB / primary
│ ┌───── glass nav ─────┐     │
│ │ Mail● Chat  Meet    │     │
│ └─────────────────────┘     │
└─────────────────────────────┘
```

---

## 2. Search bar

- Pill / stadium shape
- Leading: menu or back
- Trailing: profile avatar
- Placeholder action-oriented (“Search in mail”)
- Slightly elevated or tonal vs page background

---

## 3. Category / promotions card

- Separate common-region card above primary list
- Icon + label + muted preview + count badge
- Badge uses semantic color (promo green ≠ error red)
- Tappable as a whole; optional drag-to-reorder affordance

---

## 4. Time-chunked list

- Section labels: “This evening”, “Afternoon”, “Yesterday”
- Reduces cognitive load (Miller / Chunking)
- Unread: small high-contrast dot near time (not only bold text)
- Avatar left rail for continuity / scan
- Optional avatar adornment (photo, shield, package) for scent

---

## 5. Row anatomy

```
[Avatar]  Sender (bold)          time  ●
          Subject
          Snippet (muted, 1–2 lines)
          [attachment chip / preview]
                                    ★
```

- Snippet never louder than sender
- Attachment: thumbnail or chip with count
- Star / archive as secondary; don’t steal primary scan path

---

## 6. Floating primary action (Compose)

- Extended FAB: icon + label when space allows
- Thumb-zone bottom-right (LTR)
- Elevation above list; must not fight nav hit targets
- One high-emphasis action only

---

## 7. Floating / glass bottom nav

- 3–5 destinations
- Active state clear (color + weight, not color alone)
- Badge on Mail/Inbox for counts (`99+`)
- Optional glass/blur material; opaque fallback required
- Narrower floating pill can free content edges; keep targets ≥ 44px

---

## 8. Progressive metadata

Show on demand or as compact chips:

- Delivery / expected date
- Security alert marker
- Order / promo type
- “Open” / quick action near calendar-like metadata

Don’t dump all metadata in every row.

---

## 9. Selection & multi-select

- Clear selected surface (tonal fill or outline)
- Count in app bar when selecting
- Batch actions in contextual bar (archive, delete, mark read)
- Expressive press/drag feedback allowed; keep < 400ms to usable state

---

## 10. Empty / loading / error

| State | Pattern |
|-------|---------|
| Loading | Soft skeletons matching row anatomy |
| Empty | Short message + one action |
| Error | Plain language + retry |
| Offline | Persistent non-blocking banner |

---

## 11. Desktop vs mobile

- Mobile: bottom nav + FAB
- Desktop/web: denser optional; keep hierarchy; mouse hover for progressive chips
- Don’t put mouse-only affordances as the only path on mobile

---

## 12. LMS / product mapping (examples)

| Gmail pattern | LMS analogue |
|---------------|--------------|
| Inbox rows | Course feed / announcements / submissions |
| Promotions card | Deadlines / “Action needed” cluster |
| Unread dots | Unseen grades / new materials |
| Compose FAB | Create post / submit / ask |
| Attachment thumbs | File / PDF / video previews |
| Time chunks | Today / This week |

Same principles; swap domain content.
