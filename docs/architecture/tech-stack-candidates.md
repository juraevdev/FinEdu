# Tech stack — tanlov mezonlari (lock emas)

> **Hozir hech qanday framework/DB rasmiy tanlanmagan.**  
> Tanlov alohida ADR bilan qilinadi (masalan ADR-0003).

## Majburiy mezonlar

| Mezon | Izoh |
|-------|------|
| Custom yadro | Fork LMS emas; to‘liq nazorat |
| Modular boundaries | Identity…Integrations ajratish oson |
| Single-tenant OK | Multi-tenant shart emas |
| ~10k users | Relatsion DB + pagination + cache yo‘li |
| Type-safety | Katta domen uchun tavsiya |
| i18n | uz birinchi |
| File uploads | Object storage yo‘li |
| Web responsive | Native app shart emas |
| Ops soddaligi | Kichik jamoa deploy qila olishi |
| Docs-first | Kod hujjatdagi modullarga map bo‘lsin |

## Baholash o‘qlari (ADR da to‘ldiriladi)

1. Developer productivity  
2. Ekotizim / hiring  
3. Hosting cost (UZ / cloud)  
4. Realtime ehtiyoj (hozir past)  
5. Background jobs  
6. Auth library sifati  
7. Testability  

## Kandidat oilalar (faqat misol, tanlov emas)

| Qatlam | Misollar (nomlar) |
|--------|-------------------|
| Web | React/Next, Vue/Nuxt, SvelteKit |
| API | Node (Nest/Fastify), .NET, Java/Kotlin, Go, Python |
| DB | PostgreSQL (kuchli kandidat akademik uchun) |
| Files | S3-compatible, local+backup (dev) |
| Auth | Session cookie yoki JWT — xavfsizlik ADR |

## Ataylab hozir qilinmaydiganlar

- Monorepo tool lock  
- ORM lock  
- CI/CD vendor lock  
- Mobile native stack  

## Keyingi qadam

Docs gate dan keyin: qisqa **spike** + **ADR-0003 Tech stack** (yoki raqam ketma-ketligi).
