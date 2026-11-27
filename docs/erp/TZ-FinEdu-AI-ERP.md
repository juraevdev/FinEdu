# TEXNIK TOPSHIRIQ (TZ)

**Loyiha:** Institut Moliyaviy Boshqaruv, Kontrakt Nazorati va AI-Analitika Platformasi (**FinEdu AI ERP**)  
**Versiya:** 1.1 (tuzatilgan)  
**Sana:** 2026-11-28  
**Asos:** FinEdu AI ERP.docx (2026-11-27) — tanqidiy bo‘shliqlar yopilgan qayta nashr

---

## 0. Hujjat maqsadi va o‘qish tartibi

Bu TZ — ishlab chiqish, qabul qilish va smeta asosi. Har bir modul uchun: maqsad, funksional talablar, **qabul mezonlari (AC)**, cheklovlar va bosqich (MVP / Phase 2 / Phase 3) ko‘rsatilgan.

| Bo‘lim | Mazmun |
|--------|--------|
| 1 | Vizyon, auditoriya, nima emas |
| 2 | Arxitektura va stek |
| 3 | Oldindan shartlar (integratsiya / huquqiy) |
| 4 | Domen: hisob siyosati |
| 5 | Rollar (RBAC) |
| 6 | Funksional modullar + AC |
| 7 | Panellar |
| 8 | To‘lov oqimlari |
| 9 | AI Agent qoidalari |
| 10 | Xavfsizlik |
| 11 | NFR |
| 12 | Migratsiya va joriy etish |
| 13 | Bosqichlar va muddat |
| 14 | Smeta (CAPEX / OPEX) |
| 15 | Qabul va o‘zgartirish boshqaruvi |

---

## 1. Vizyon va chegaralar

### 1.1 Maqsad

8 000+ talaba bazasi uchun kontrakt to‘lovlarini avtomatik hisobga olish, institut xarajatlarini alohida konturda yuritish, buxgalteriya/registratsiya ishini soddalashtirish va moliya prorektori uchun real-time + AI analitika berish.

### 1.2 Auditoriya

| Rol | Vakil |
|-----|--------|
| Super Executive | Moliya-iqtisod ishlari bo‘yicha prorektor |
| Buxgalteriya | Bosh hisobchi va hisobchilar |
| Registratsiya ofisi | Kontingent statusini yurituvchi xodimlar |
| System Admin | IT / texnik administrator |

### 1.3 Nima emas (out of scope — v1)

- Talabalar uchun alohida to‘lov mobil ilovasi (Payme/Click/Uzum/bank orqali to‘lanadi)
- Native iOS/Android ERP ilovasi (MVP da PWA ixtiyoriy; native — Phase 4)
- To‘liq 1C / UzASBO2 o‘rnini bosuvchi buxgalteriya
- Stipendiya hisoblash, ish haqi, soliq deklaratsiyasi
- LMS / HEMIS o‘rnini bosish (sync adapter keyinroq ixtiyoriy)

---

## 2. Arxitektura va texnologik stek

### 2.1 Tavsiya etilgan stek

| Qatlam | Tanlov | Izoh |
|--------|--------|------|
| Backend | **Python (FastAPI)** | AI agentlar, parserlar, tip xavfsizligi |
| DB | **PostgreSQL** | ACID; moliyaviy yozuvlar uchun majburiy |
| Kesh / navbat | **Redis** | sessiya, rate-limit, job queue |
| Frontend | **Next.js + TypeScript + Tailwind** | admin panellar |
| Telegram | **aiogram 3.x** + webhook | Executive bot |
| AI | LLM + **tool-calling** (whitelist funksiyalar) | ixtiyoriy SQL yo‘q |
| Infratuzilma | On-prem yoki UZ (Tas-IX) VPS + **Docker** | |

> Alternativa: NestJS — jamoa Node.js da kuchli bo‘lsa. Stack lock discovery oxirida qilinadi.

### 2.2 Arxitektura qoidalari (majburiy)

1. **Ledger Separation** — Kontur A (kontrakt/talaba balansi) va Kontur B (institut xarajatlari) DB darajasida aralashmaydi. Umumiy kassa faqat agregat analitika qatlamida solishtiriladi.
2. **Unified Payments Ledger (Kontur A ichida)** — Click / Payme / Uzum / Bank bir xil tranzaksiya modeliga yoziladi (`source` maydoni bilan).
3. **AI hech qachon raqam taxmin qilmaydi** — faqat READ-ONLY tool/API chaqiradi.
4. **Idempotency** — bir xil bank/ilova tranzaksiyasi ikki marta balansga yozilmaydi.
5. **Unmatched Queue** — tanib bo‘lmagan to‘lov rad etilmaydi; karantinga tushadi.

### 2.3 Yuqori darajadagi komponentlar

```
[Web Admin] ──► [API Gateway / FastAPI]
[Telegram Bot] ──► [API]
[Payme/Click/Uzum Webhooks] ──► [Payments Ingest]
[Bank Parser / Sync Agent] ──► [Payments Ingest]
                      │
                      ▼
              [PostgreSQL]
         Kontur A │ Kontur B
                      │
              [AI Tools READ-ONLY] ◄── [LLM]
```

---

## 3. Oldindan shartlar (Go / No-Go)

Ishlab chiqish boshlanishidan **oldin** buyurtmachi tasdiqlashi shart. Bular bajarilmasa tegishli modul muddati suriladi (jarima emas — scope shift).

| ID | Shart | Kim | MVP uchun |
|----|-------|-----|-----------|
| PR-01 | Payme / Click / Uzum merchant shartnomasi yoki test credential | Buyurtmachi | Phase 2 |
| PR-02 | Bank hisobi tipi aniqlangan: g‘azna (UzASBO2) va/yoki tijorat bank | Buxgalteriya | MVP (parser) |
| PR-03 | 1C / UzASBO2 ulanish modeli: DB read / fayl eksport / API / yo‘q | IT + Buxgalteriya | MVP da “yo‘q” bo‘lsa Smart Parser |
| PR-04 | Namuna bank ko‘chirmasi (.xlsx/.csv/.xml) ≥ 1 oy | Buxgalteriya | MVP |
| PR-05 | Talabalar eksporti: Excel/CSV (JSHSHIR, F.I.Sh., fakultet, kurs, guruh, kontrakt) | Registratsiya | MVP |
| PR-06 | AI provayder: cloud ZDR shartnoma **yoki** lokal/korporativ model | IT / Xavfsizlik | Phase 3 |
| PR-07 | VPN yoki IP whitelist ro‘yxati (ofis tarmoqlari) | IT | MVP |
| PR-08 | Telegram User ID lar (prorektor + zaxira) | Executive | Phase 3 |
| PR-09 | Hisob siyosati tasdiqi (bo‘lim 4) | Prorektor + Buxgalteriya | MVP |

---

## 4. Domen: hisob siyosati (moliyaviy qoidalar)

> Bu bo‘lim koddan oldin yozma tasdiqlanadi. O‘zgarish — Change Request.

### 4.1 Kontrakt summasi

- Har bir talaba–o‘quv yili juftligi uchun **bitta asosiy kontrakt summasi** (`contract_amount`).
- Imtiyoz / grant / ijtimoiy himoya: **foiz yoki qat’iy summa** (ikkalasi birga bo‘lsa tartib: avval foiz, keyin qat’iy — yoki tasdiqlangan boshqa tartib).
- **Net kontrakt** = `contract_amount − imtiyozlar` (qoida PR-09 da lock).

### 4.2 Balans formulalari

| Ko‘rsatkich | Formula (standart) |
|-------------|-------------------|
| To‘langan | Σ matched to‘lovlar (status=`posted`) |
| Qarzdorlik | `max(0, net_kontrakt − to‘langan)` |
| Ortiqcha to‘lov (avans) | `max(0, to‘langan − net_kontrakt)` |
| To‘lov foizi | `to‘langan / net_kontrakt × 100` (net=0 bo‘lsa alohida holat) |

### 4.3 Statuslar va qarz statistikasi

| Status | Moliyaviy ta’sir |
|--------|------------------|
| Active / New | Faol qarzdorlik statistikasiga kiradi |
| Academic Leave | Qarz **muzlatiladi**; faol statistikadan chiqadi (alohida hisobot) |
| Expelled | Chetlatish sanasigacha qarz muzlatiladi; faol statistikadan chiqadi; buyruq № + sana **majburiy** |
| Restored | Faol statistikasiqa qaytadi; qarz qayta ochiladi |

### 4.4 To‘lov muddati

- Muddatlar: institut taqvimiga ko‘ra (masalan semestr/chorak). Aniq sanalar konfiguratsiyada.
- Muddatidan o‘tgan kunlar: `today − due_date` (faqat qarzdorlik > 0 bo‘lsa).

### 4.5 Ortiqcha to‘lov

Standart (o‘zgartirilishi mumkin): avans keyingi o‘quv yiliga o‘tkaziladi; qaytarish — faqat buxgalteriya tasdiqlangan alohida jarayon (v1 da qo‘lda belgi + audit).

### 4.6 Kontur B (xarajatlar)

- Kontrakt tushumlariga bog‘lanmaydi.
- Byudjet limiti kategoriya bo‘yicha; limitdan oshish — ogohlantirish (bloklash siyosati sozlanadi: warn-only default).

---

## 5. Foydalanuvchi rollari (RBAC)

| Rol | Kirish | Ruxsatlar | Cheklov |
|-----|--------|-----------|---------|
| Super Executive | Web + Telegram | Barcha statistika, AI, xarajatlar ko‘rinishi, audit **read-only** | Tahrirlash yo‘q |
| Buxgalteriya | Web (IP/VPN) | To‘lov tasdiq/bog‘lash, unmatched, Kontur B kiritish, akt-sverka, kontrakt summa/imtiyoz | Status (chetlatish) o‘zgartirmaydi |
| Registratsiya ofisi | Web (IP/VPN) | Talaba CRUD/import, status, guruh/kurs | To‘lov va xarajat yozmaydi |
| System Admin | Web (IP/VPN) | Foydalanuvchilar, rollar, integratsiya holati, backup monitoring, Telegram allowlist | Moliyaviy yozuvni “tuzatish” uchun alohida privileged flow + audit |

**Qoida:** har qanday yozuv o‘zgarishi audit trail ga tushadi. Soft-delete; hard-delete moliyaviy yozuvlarda yo‘q.

---

## 6. Funksional modullar

### Modul 1. Talabalar va Kontrakt Reyestri — **MVP**

**Profil maydonlari:** JSHSHIR (PINFL), Talaba ID, F.I.Sh., telefon, fakultet, yo‘nalish, ta’lim shakli, kurs, guruh.

**Moliyaviy karta:** yillik kontrakt, imtiyoz, to‘langan, qarzdorlik, avans, muddat / kechikish kunlari.

**Statuslar:** Active, New, Expelled, Academic Leave, Restored (+ buyruq meta).

**AC-M1**

1. 8 000+ yozuvli ro‘yxat pagination + filtr bilan ochiladi (NFR ga mos).
2. JSHSHIR unique (faol yozuvlar uchun); dublikat import xato beradi.
3. Expelled qilganda buyruq №/sanasiz saqlash mumkin emas.
4. Expelled/Leave talaba faol qarzdorlik agregatiga kirmaydi; alohida hisobotda ko‘rinadi.
5. Moliyaviy kartadagi qarz formulasi bo‘lim 4 ga mos.

---

### Modul 2. To‘lovlar integratsiyasi — **MVP (parser) + Phase 2 (webhook)**

**Kanallar**

1. To‘lov ilovalari webhook (Payme, Click, Uzum) — Phase 2  
2. Bank / g‘azna: Sync Agent **yoki** 1 klik Smart Parser — MVP da Parser majburiy  
3. Unmatched Payments buferi — MVP  

**AC-M2**

1. Bir xil `idempotency_key` ikki marta `posted` bo‘lmaydi.
2. Tanib bo‘lmagan to‘lov Unmatched ga tushadi; balans o‘zgarmaydi.
3. Unmatched ni talabaga bog‘lash 1 amalda; shundan keyin balans va dashboard yangilanadi; audit yoziladi.
4. Webhook Check/Prepare: mavjud va faol shartnoma bo‘lmasa to‘lov rad.
5. Unified ledger da `source ∈ {CLICK, PAYME, UZUM, BANK_*}`.

**Idempotency kaliti (standart):**  
`source + external_tx_id` yoki (bank uchun) `doc_number + date + amount + account` — UNIQUE index.

---

### Modul 3. Institut xarajatlari (Kontur B) — **MVP (asosiy) / Phase 2 (limit alerts)**

- Dinamik kategoriyalar.
- Hujjat: sana, summa, kategoriya, asos №, bo‘lim, izoh, PDF/skan.
- Byudjet limiti va foiz.

**AC-M3**

1. Kontur B yozuvi Kontur A jadvallariga FK/trigger orqali aralashmaydi (sxema izolyatsiyasi yoki alohida schema).
2. Fayl biriktirilgan xarajat ochiladi / yuklab olinadi (ruxsatli rollar).
3. Limit oshganda ogohlantirish ko‘rinadi (Phase 2: Smart Alert).

---

### Modul 4. AI Moliyaviy Analitik Agent — **Phase 3**

- Scheduled reports: 09:00 / 18:00 kunlik; dushanba haftalik; oyning 1-i oylik.
- Erkin savol: matn + ovoz (STT).
- Javob: raqamlar + qisqa xulosa + ixtiyoriy grafik (PNG).
- Smart Alerts: keskin tushum pasayishi, yirik xarajat, shubhali o‘zgarish.

**AC-M4**

1. AI faqat whitelist tool chaqiradi; erkin SQL generatsiya **yo‘q**.
2. PII (F.I.Sh., JSHSHIR, telefon) modelga yuborilmaydi.
3. Javobdagi agregat raqam tool natijasiga teng (spot-check testlari).
4. Ruxsatsiz Telegram user hech qanday ma’lumot olmaydi (hatto /start).

---

### Modul 5. Telegram Bot (Executive) — **Phase 3**

- Allowlist User ID + 2FA PIN.
- Menyular: bugungi xulosa, fakultet/kurs, TOP qarzdorlar, xarajatlar, AI savol, Excel/PDF.

**AC-M5**

1. Allowlistda yo‘q user uchun bot silent/refuse.
2. PIN xato limtidan keyin vaqtincha blok + audit.
3. Hisobot fayli faqat autentifikatsiyadan keyin.

---

### Modul 6. Hisobotlar va akt-sverka — **MVP asosiy / Phase 2 keng**

| Hisobot | Format | Bosqich |
|---------|--------|---------|
| Talaba moliyaviy karta / akt-sverka | PDF + Excel | MVP |
| Kunlik tushumlar | Excel | MVP |
| Fakultet kesimida qarz/tushum | Excel | MVP |
| Unmatched ro‘yxati | Excel | MVP |
| Xarajatlar jurnalı | Excel | MVP |
| Grafik PNG (AI/Telegram) | PNG | Phase 3 |

**AC-M6:** eksport ruxsatli rol uchun ishlaydi; faylda generatsiya vaqti va foydalanuvchi meta (ixtiyoriy watermark) bor.

---

## 7. Platforma va panellar

### 7.1 Platformalar

| Platforma | Maqsad | Bosqich |
|-----------|--------|---------|
| Web Admin | Asosiy ishchi interfeys | MVP |
| Telegram Bot | Executive tezkor nazorat + AI | Phase 3 |
| PWA | Telefonga o‘rnatish (ixtiyoriy) | Phase 2+ |
| Native mobil | Out of scope v1 | Phase 4 ixtiyoriy |

### 7.2 Panellar

1. **Executive Panel** — dashboard, kesimlar, Kontur B ko‘rinishi, AI oyna (Phase 3), audit holati (read).  
2. **Accounting Panel** — tushumlar, unmatched, talaba kartasi, Kontur B kiritish, eksport.  
3. **Registration Panel** — import/CRUD, status, guruh/kurs.  
4. **Admin & Security** — foydalanuvchilar, RBAC, Telegram allowlist, integratsiya health, backup status, audit viewer.

---

## 8. To‘lov oqimlari (batafsil)

### 8.1 Oqim 1 — Click / Payme / Uzum (Phase 2)

1. Merchant credential sozlanadi.  
2. Check/Prepare: talaba ID yoki JSHSHIR bo‘yicha faol shartnoma tekshiriladi.  
3. Perform/Complete: summa Unified Ledger ga `posted`; balans yangilanadi.  
4. Retry xavfsiz (idempotent).

### 8.2 Oqim 2 — Bank / g‘azna

**A) Smart Parser (MVP majburiy fallback)**  
Buxgalter ko‘chirma yuklaydi → parser JSHSHIR / shartnoma / F.I.Sh. ajratadi → match yoki Unmatched.

**B) Sync Agent (PR-03 bo‘yicha)**  
15–30 daqiqada 1C/eksport papkasidan yangi yozuvlar.

**C) Bank Open API / Client-Bank**  
Agar tijorat hisob va API mavjud bo‘lsa.

### 8.3 Oqim 3 — Yo‘qolmagan pullar

1. Idempotency UNIQUE  
2. Unmatched Queue  
3. Unified Ledger (`source` bilan)

---

## 9. AI Agent texnik qoidalari (Phase 3)

| Qoida | Talab |
|-------|-------|
| Tool-calling only | Faqat oldindan yozilgan READ-ONLY funksiyalar / materialized views |
| No free SQL | LLM ixtiyoriy SQL yozmaydi |
| PII masking | Modelga anonim ID + agregatlar |
| Zero Data Retention | Cloud bo‘lsa ZDR shartnoma; aks holda lokal model |
| Provenance | Har javobda “manba: tool X, vaqt T” (debug/audit) |
| Rate limit | User/soat limti; anomaliya audit |

---

## 10. Axborot xavfsizligi

### 10.1 Huquqiy

O‘zR “Shaxsga doir ma’lumotlar to‘g‘risida”gi Qonuniga muvofiqlik: minimal ma’lumot, maqsadli foydalanish, kirish nazorati.

### 10.2 Shifrlash va PII

| Ma’lumot | Yondashuv |
|----------|-----------|
| Trafik | HTTPS / TLS 1.3 |
| Parollar | Zamonaviy password hash (Argon2/bcrypt) |
| JSHSHIR va sezgir identifikatorlar | **Field encryption** + qidiruv uchun **blind index (HMAC)** — oddiy AES ciphertext bo‘yicha LIKE qidiruv yo‘q |
| To‘lov token / merchant secret | Secret store / env; DB da plaintext yo‘q |
| Backup | Shifrlangan |

### 10.3 Audit (immutable)

- Har muhim hodisa: actor, action, entity, before/after (kerak bo‘lsa), IP, user-agent, timestamp.
- **Append-only** jurnal: oddiy foydalanuvchi va oddiy admin `DELETE/UPDATE` qila olmaydi.
- Texnik yondashuv: alohida jadval/schema + ilova rolida faqat INSERT; ixtiyoriy hash-chain; eksport arxiv.

### 10.4 Kirish nazorati

| Kanal | Nazorat |
|-------|---------|
| Web (Buxgalteriya, Registratsiya, Admin) | IP whitelist **yoki** VPN + login |
| Executive Web | VPN/IP tavsiya; 2FA majburiy |
| Telegram | Allowlist User ID + PIN 2FA (tarmoq IP ga bog‘lanmaydi) |

### 10.5 Backup va DR

- Kunlik shifrlangan backup → 2 joy (lokal + ajratilgan).
- **RPO ≤ 24 soat** (MVP); maqsad keyinroq ≤ 1 soat (WAL/PITR).
- **RTO ≤ 8 soat** (MVP).
- Oyda ≥ 1 marta **restore drill** (Admin checklist).

---

## 11. Nomfunksional talablar (NFR)

| ID | Talab |
|----|-------|
| NFR-01 | Kontingent: 8 000+ talaba; o‘sishga zaxira ~15 000 |
| NFR-02 | Bir vaqtda faol admin sessiyalar: ≥ 50 (MVP) |
| NFR-03 | Ro‘yxat API p95 < 500 ms (pagination, indekslangan filtrlar) |
| NFR-04 | Webhook qabul: 2xx + idempotent qayta ishlash; navbatda retry |
| NFR-05 | Locale default: `uz`; i18n-ready |
| NFR-06 | WCAG AA matn kontrasti; touch target ≥ 44px |
| NFR-07 | Strukturaviy loglar + xato monitoring |
| NFR-08 | Docker bilan bir xil prod-like deploy |
| NFR-09 | Yuklama testi: 8 000+ talaba + 50k to‘lov yozuvi scenariysi Phase 2 oxiri |

---

## 12. Ma’lumotlar migratsiyasi va joriy etish

### 12.1 Migratsiya

1. Manba: Excel/CSV (PR-05) va/yoki 1C eksport.  
2. Mapping jadvali (maydon → maydon) buyurtmachi bilan tasdiqlanadi.  
3. Validatsiya: JSHSHIR format, dublikat, bo‘sh majburiy maydonlar.  
4. Dry-run hisobot → tuzatish → production import.  
5. Balans ochilish qoldig‘i: agar tarixiy to‘lovlar to‘liq import qilinmasa, `opening_balance` maydoni + audit izohi.

### 12.2 Training

- Buxgalteriya: unmatched, parser, xarajat kiritish (≤ 1 kun).  
- Registratsiya: import va status (≤ 0.5 kun).  
- Executive: dashboard + (Phase 3) bot (≤ 0.5 kun).

### 12.3 Cutover

- Parallel kunlar: eski jarayon + yangi tizim solishtiruv.  
- Go-live checklist: backup, credential, smoke test, rollback reja.

---

## 13. Bosqichlar va muddat (realistik)

> Eski TZ dagi “11–12 haftada 100%” o‘rniga bosqichli reja. Parallel jamoa (2–3 dev) sharti bilan.

| Bosqich | Muddat | Tarkib | Natija |
|---------|--------|--------|--------|
| **Discovery** | 1–2 hafta | Jarayon intervyu, PR-01…09, parser namuna, UX wireframe, stack lock | Go/No-Go |
| **MVP** | 6–8 hafta | Modul 1, Smart Parser, Unmatched, Kontur B asosiy, Accounting + Registration + Admin asosiy, dashboard asosiy, akt-sverka, migratsiya dry-run | Production-ready yadro |
| **Phase 2** | 3–5 hafta | Payme/Click/Uzum, Sync Agent (agar PR), Executive panel to‘liq, byudjet alert, yuklama test, PWA ixtiyoriy | Avtomatik tushumlar |
| **Phase 3** | 3–4 hafta | AI agent, Telegram bot, scheduled reports, smart alerts | Executive AI |
| **Phase 4** | ixtiyoriy | Native mobil, chuqur 1C bi-directional, talaba SMS eslatma | Kengaytirish |

**Jami (Discovery+MVP+P2+P3):** taxminan **13–19 hafta** (integratsiya ochiqligiga bog‘liq).  
**MVP yolg‘iz:** **7–10 hafta** (Discovery bilan).

### 13.1 Ish paketlari (smeta bog‘lanishi)

| № | Paket | Bog‘liq bosqich |
|---|-------|-----------------|
| 1 | Tahlil, arxitektura, DB, UI prototip | Discovery |
| 2 | Backend core, 2 kontur, RBAC, audit | MVP |
| 3a | Bank Smart Parser + Unmatched | MVP |
| 3b | Payme/Click/Uzum + Sync Agent | Phase 2 |
| 4 | Web Admin panellar | MVP → Phase 2 |
| 5 | AI + Telegram | Phase 3 |
| 6 | Xavfsizlik auditi, yuklama, QA, training, cutover | Har bosqich oxiri |

---

## 14. Xarajatlar smetasi

> Narxlar taxminiy (2026-11). Ichki jamoa = bozorga nisbatan ~40–50% tejash. Aniq smeta Discovery dan keyin lock.

### 14.1 CAPEX (ishlab chiqish)

| № | Ish | Muddat | Bozor (so‘m) | Ichki / optimallashtirilgan (so‘m) |
|---|-----|--------|--------------|-------------------------------------|
| 1 | Discovery, arxitektura, DB, UI prototip | 1–2 hafta | 18 000 000 | 10 000 000 |
| 2 | Backend core + 2 kontur + RBAC + audit | 3–4 hafta | 35 000 000 | 20 000 000 |
| 3a | Parser + Unmatched (MVP integratsiya) | 1.5–2 hafta | 15 000 000 | 9 000 000 |
| 3b | Webhook + Sync Agent (Phase 2) | 2–3 hafta | 18 000 000 | 10 000 000 |
| 4 | Web Admin Panel | 2.5–3.5 hafta | 28 000 000 | 16 000 000 |
| 5 | AI Agent + Telegram (Phase 3) | 2–3 hafta | 30 000 000 | 18 000 000 |
| 6 | Xavfsizlik, yuklama, QA, migratsiya, training | 1.5–2.5 hafta | 14 000 000 | 7 000 000 |
| | **JAMI (to‘liq P1–P3)** | **~13–19 hafta** | **~158 000 000** | **~90 000 000** |
| | **MVP only (1+2+3a+4+6 qisman)** | **~7–10 hafta** | **~95–110 mln** | **~55–65 mln** |

### 14.2 OPEX (oylik)

| № | Modda | Taxmin |
|---|-------|--------|
| 1 | VPS / dedicated (8 vCPU, 16–32 GB, 200+ GB NVMe, UZ DC) | 600 000 – 1 200 000 so‘m/oy (on-prem = 0) |
| 2 | Domen + SSL | 35 000 – 300 000 so‘m/yil |
| 3 | AI API + STT | 400 000 – 1 500 000 so‘m/oy (yuklamaga qarab; avvalgi $30–70 past baho bo‘lishi mumkin) |
| 4 | SMS / 2FA (ixtiyoriy) | 300 000 – 800 000 so‘m/oy |
| 5 | To‘lov komissiyasi | Odatda to‘lovchi / shartnoma bo‘yicha |
| 6 | Texnik qo‘llab-quvvatlash | 3 000 000 – 8 000 000 so‘m/oy (24/7 tashqi SLA yuqori chegara) |

---

## 15. Qabul qilish va o‘zgartirish boshqaruvi

### 15.1 Qabul

- Har bosqich oxirida AC checklist imzolanadi.  
- Critical bug ochiq bo‘lsa bosqich “qabul qilingan” hisoblanmaydi.  
- UAT: buxgalteriya + registratsiya ≥ 3 ish kuni real namuna ma’lumotda.

### 15.2 Change Request

Scope / formula / yangi integratsiya o‘zgarishi — yozma CR: ta’sir (muddat, smeta), tasdiq.

### 15.3 Hujjatlar to‘plami (yetkazib berish)

- Shu TZ (v1.1+)  
- DB sxema / ERD  
- API qisqa tavsif  
- Admin runbook (backup/restore)  
- Foydalanuvchi qisqa qo‘llanma (rol bo‘yicha)

---

## Ilova A — Atamalar

| Atama | Ma’no |
|-------|-------|
| Kontur A | Talaba kontraktlari va to‘lovlari |
| Kontur B | Institut OPEX/CAPEX xarajatlari |
| Unmatched | Talabaga bog‘lanmagan tushum |
| PINFL / JSHSHIR | Shaxsiy identifikator |
| ZDR | Zero Data Retention |
| AC | Acceptance Criteria |

## Ilova B — Versiya tarixi

| Versiya | Sana | O‘zgarish |
|---------|------|-----------|
| 1.0 | 2026-11-27 | Dastlabki TZ (docx) |
| 1.1 | 2026-11-28 | Bo‘shliqlar yopildi: AC, NFR, hisob siyosati, PR shartlar, bosqichlash, PII/AI texnik tuzatishlar, smeta MVP ajratildi |
