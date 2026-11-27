# Nomfunksional talablar (NFR)

## NFR-01 Miqyos (Scale)

- Maqsad auditoriya: **~10 000** foydalanuvchi (JizPI kontingenti).
- Bir vaqtda faol sessiya: loyiha boshida taxminiy **500–2000** (keyinroq o‘lchab aniqlanadi).
- Arxitektura gorizontal o‘sishga to‘sqinlik qilmasligi kerak (stateless app qatlami maqsad).

## NFR-02 Ishlash (Performance)

- Oddiy sahifa / API (o‘rtacha): maqsad **< 400 ms** server javobi (Doherty), tarmoqdan tashqari.
- Ro‘yxatlar sahifalangan (pagination).
- Og‘ir fayllar to‘g‘ridan-to‘g‘ri object storage orqali (stack tanlanganda).

## NFR-03 Mavjudlik (Availability)

- O‘quv davri uchun yuqori mavjudlik maqsadi (aniq SLA keyinroq).
- Backup / restore reja stack lock dan keyin.

## NFR-04 Xavfsizlik

- Parollar xavfsiz hash (zamonaviy algoritm).
- HTTPS majburiy (prod).
- RBAC server-side.
- CSRF / XSS / injection himoyasi framework best practice.
- Audit log: muhim admin va baho o‘zgarishlari (P1).
- Minimal ma’lumot prinsipi.

## NFR-05 Maxfiylik

- Talaba baholari faqat ruxsat etilgan rollarga.
- Shaxsiy ma’lumotlar institutsional siyosatga mos (batafsil siyosat keyinroq).

## NFR-06 Accessibility

- Matn kontrasti WCAG **AA**.
- Touch target ≥ 44×44 px (mobil UI).
- Status rang + shakl (faqat rang emas).

## NFR-07 I18n

- Default locale: **uz**.
- Stringlar koddan ajratilgan bo‘lishi (i18n-ready).
- `ru` / `en` — keyingi to‘ldirish.

## NFR-08 Mobil

- Responsive web majburiy.
- Native mobil ilova — out of scope (hozircha).

## NFR-09 Kuzatuvchanlik

- Strukturaviy loglar.
- Xato monitoring (tool tanlovi keyinroq).

## NFR-10 Texnik qarov

- Hujjatlar (shu `docs/`) yangilab boriladi.
- ADR siz yirik arxitektura o‘zgarishi yo‘q.
- Modullar chegarasi o‘qilishi oson (bounded contexts).

## NFR-11 UI sifat

- [../design/](../design/) standartiga amal.
- Glass faqat floating chrome; content opaque.
