# JizPi-LMS — Loyiha hujjatlari

> Custom LMS for Jizzakh Polytechnic Institute (JizPI).  
> Holat: **dokumentatsiya-first** — kod va MVP lock qilinmaguncha bu papka manba haqiqati.

## Qabul qilingan qarorlar (qisqa)

| Qaror | Qiymat | ADR |
|-------|--------|-----|
| Platforma | To‘liq **custom** LMS (Moodle fork emas) | [ADR-0001](decisions/ADR-0001-custom-lms.md) |
| HEMIS | Yadro **mustaqil**; HEMIS **ixtiyoriy / keyinroq** | [ADR-0002](decisions/ADR-0002-hemis-optional.md) |

## O‘qish tartibi

1. [vision.md](vision.md) — nima qilamiz / nima qilmaymiz  
2. [glossary.md](glossary.md) — atamalar  
3. [requirements/](requirements/) — stakeholderlar, funksional/NFR, cheklovlar  
4. [domain/](domain/) — domen modeli, RBAC, akademik struktura  
5. [architecture/](architecture/) — C4, modullar, oqimlar, stack mezonlari  
6. [decisions/](decisions/) — ADR jarayoni va qarorlar  
7. [product/](product/) — roadmap, MVP draft, out-of-scope  
8. [design/](design/) — UI standarti (modern product UI)  
9. [knowledge-base.md](knowledge-base.md) — tadqiqot (LMS + JizPI)

## Docs gate (kod oldidan)

Kod / scaffold / MVP boshlash **faqat** quyidagilar bajarilgach va buyurtmachi tasdiqlagach:

- [ ] Vision + glossary tayyor  
- [ ] Requirements (functional + NFR + constraints) tayyor  
- [ ] Domain model + RBAC + academic structure tayyor  
- [ ] Architecture overview + modular boundaries tayyor  
- [ ] ADR-0001 va ADR-0002 qabul qilingan  
- [ ] Roadmap + MVP draft ko‘rib chiqilgan (MVP hali lock bo‘lmasligi mumkin)  
- [ ] Keyingi ruxsat etilgan ish aniq: masalan stack lock yoki UX spec — **kod emas**, agar alohida aytilmasa  

## Papkalar

| Papka | Mazmun |
|-------|--------|
| `requirements/` | Talablar |
| `domain/` | Domen va ruxsatlar |
| `architecture/` | Texnik arxitektura (stack hali lock emas) |
| `product/` | Bosqichlar va scope |
| `decisions/` | Architecture Decision Records |
| `design/` | UI/UX prinsiplari |

## Ishlash qoidasi

Arxitektura yoki mahsulot chegarasi o‘zgarsa — avval **ADR** yoki tegishli hujjat yangilanadi, keyin ish davom etadi. Agent: `.cursor/rules/project-docs-first.mdc`.
