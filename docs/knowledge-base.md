# JizPi-LMS — Bilimlar bazasi (tadqiqot)

> Yig‘ilgan sana: 2026-11-28  
> Maqsad: LMS domen bilimlari + Jizzax Politexnika Instituti (JizPI) haqidagi ochiq ma’lumotlar.  
> Manbalar: jizpi.uz, new.jizpi.uz, Wikipedia, hemis.uz, 1EdTech/EDUCAUSE/Instructure, ochiq tadqiqotlar.

---

## 1. LMS (Learning Management System) — umumiy bilimlar

### 1.1. LMS nima?

LMS — o‘quv jarayonini yetkazish, boshqarish, kuzatish va baholash uchun dasturiy tizim. Uch asosiy auditoriya:

| Auditoria | Vazifa |
|-----------|--------|
| **Talaba (Learner)** | Kurslarga kirish, materiallar, topshiriqlar, testlar, baholar, progress |
| **O‘qituvchi (Instructor)** | Kurs yaratish, kontent, baholash, guruh monitoringi |
| **Admin** | Foydalanuvchilar, rollar, integratsiyalar, hisobotlar, siyosat |

**Akademik LMS** (universitet) uchun muhim: gradebook, guruhlar/cohorts, semestr/term, akkreditatsiya, SIS/HEMIS bilan bog‘lanish.  
**Korporativ LMS** uchun muhim: compliance, sertifikatlar, audit trail.  
**Marketplace LMS** uchun: to‘lov, obuna, marketing.

### 1.2. Asosiy funksionallik (MVP → to‘liq)

**Majburiy (MVP):**
- Foydalanuvchilar va RBAC (rollar/ruxsatlar)
- Kurs / modul / dars (lesson) strukturasi
- Enrollment (ro‘yxatga olish)
- Materiallar (matn, fayl, video)
- Test (quiz) va topshiriq (assignment)
- Gradebook va progress tracking
- Bildirishnomalar (email / in-app)
- Mobilga mos UI

**Yuqori ta’lim uchun qo‘shimcha:**
- Blueprint / kurs shablonlari (keyingi semestrga nusxa)
- Weighted grade groups, late policy, grade posting control, grade change log
- Prerequisites / kontent ketma-ketligi
- Guruhlar, TA (assistant) rollari
- Discussion forum, peer assessment
- Analytics (riskdagi talabalar, login gap, submission timing)
- Accessibility (WCAG) + kontent accessibility tekshiruvi
- Offline / zaif tarmoqda ishlash

**Standartlar (interop):**
- **LTI 1.3 / LTI Advantage** — tashqi tool launch, Deep Linking, Names & Roles, Assignment & Grade Services
- **OneRoster** — enrollment / grade almashinuvi (SIS ↔ LMS)
- **SAML / OIDC** — SSO
- **Common Cartridge / QTI** — kontent va test portativligi
- **SCORM** — paketlangan e-learning kontent + completion/score
- **xAPI (Tin Can)** — granulalangan learning events → Learning Record Store (LRS)
- **Caliper Analytics** — analytics event stream
- **cmi5** — SCORM uslubi + xAPI tracking ko‘prigi

### 1.3. Tipik rollar (RBAC)

1. Platform / Tenant admin  
2. Institutsional admin  
3. Instructor (o‘qituvchi)  
4. Teaching Assistant (cheklangan grading/moderation)  
5. Student  
6. Observer / Auditor (read-only)  
7. (O‘zbekiston konteksti) Dekan, kafedra mudiri, o‘quv bo‘limi — ko‘pincha custom rollar

**Muhim:** ruxsatlar resurs darajasida (faqat o‘z kursi), server-side tekshiruv majburiy.

### 1.4. Tipik ma’lumot modeli (domen)

- tenants → users → roles/permissions  
- courses → modules → lessons  
- enrollments  
- assessments (quiz/assignment) → quiz_attempts → grades  
- lesson_progress  
- learning_events / media_assets  
- (akademik) terms, sections, groups, faculties, departments

### 1.5. Mashhur platformalar (qiyosiy)

| Platforma | Model | Kuchli tomoni | Zaif / e’tibor |
|-----------|-------|---------------|----------------|
| **Canvas** (Instructure) | Asosan SaaS | UX, LTI, integratsiyalar, HE adoption | Litsenziya narxi |
| **Blackboard Learn Ultra** (Anthology) | SaaS | Enterprise, analytics | Narx, murakkablik |
| **D2L Brightspace** | SaaS | Analytics, accessibility | Litsenziya |
| **Moodle** | Open-source / self-host / MoodleCloud | Moslashuvchanlik, pluginlar (~1900+), arzon | IT jamoa, UX, texnik qarov |
| **Open edX** | Open-source | Massive online courses, analytics | Og‘ir infratuzilma |
| **Sakai, ILIAS, Chamilo** | Open-source | Maxsus ehtiyojlar / kichik OTM | Ekotizim kichikroq |

**Deploy modellari:** on-premises | multi-tenant SaaS | containerized cloud.

### 1.6. Arxitektura printsiplari (HE)

1. **SIS/HEMIS = roster va rasmiy baholar manbai**; LMS = learning activity + formative/summative kontent.  
2. Integratsiya qatlami orqali modular xizmatlar.  
3. Third-party tool governance: self-install taqiqi, approval, scoped permissions, annual review, software catalog.  
4. Minimal data access (privacy / xavfsizlik).  
5. Platform accessibility ≠ content accessibility — ikkalasini alohida yechish.

### 1.7. O‘zbekiston konteksti: HEMIS + LMS

- **HEMIS** (`hemis.uz`) — vazirlikning Oliy ta’lim jarayonlarini boshqarish AT: ma’muriy, o‘quv, ilmiy, moliyaviy modullar. 227+ OTM, 1M+ foydalanuvchi.  
- Ko‘p OTM: **HEMIS** (rasmiy jurnal, davomat, jadval, baholar, transkript) + **Moodle/o‘z LMS** (materiallar, mashq, test, interactive dars).  
- Integratsiya: ma’lumot sinxroni, SSO/bir marta tasdiqlash, (idealda) LMS natijalarini HEMISga qaytarish.  
- PQ-60: OTM o‘z ta’lim jarayoni dasturini HEMISga integratsiya qilishi talab qilinadi; API ochiq emas — vazirlik/integrator orqali.  
- Amaliy tavsiya: LMS HEMISning o‘rnini bosmasin; rasmiy baholar HEMISda qolsin, LMS learning delivery qilsin.

---

## 2. Jizzax Politexnika Instituti (JizPI)

### 2.1. Identifikatsiya

| Maydon | Qiymat |
|--------|--------|
| To‘liq nomi | Jizzax politexnika instituti |
| Qisqa / brend | **JizPI** |
| Inglizcha | Jizzakh Polytechnic Institute |
| Shiori | Ilm — taraqqiyot kaliti |
| Turi | Davlat oliy ta’lim muassasasi |
| Ranglar | Moviy va oq |
| Rasmiy sayt | https://jizpi.uz |
| Alternativ | https://new.jizpi.uz |
| Manzil | 130100, Jizzax sh., Islom Karimov shoh ko‘chasi, 4-uy |
| Telefon | +998 72 226-46-05 |
| Ishonch / hotline | +998 72 226-45-57 |
| Email | dgpi_info@edu.uz |
| INN | 201672757 |
| Koordinatalar | ~40.1204°N, 67.8282°E |

### 2.2. Tarix (qisqa xronologiya)

- **1977** — Toshkent politexnika instituti Jizzax “Umumtexnika” fakulteti ochildi (dekan: N. Yu. Tashlanov).  
- **1980-lar** — filial bosqichi; rahbarlar: Qurbonov, Ikromov, Yuldashev, Salimov.  
- **1992-02-28 / 1992-03-11** — Prezident farmoni + VM 125-qaror: uch filial (TAQI, TKTİ, TAYI Jizzax) negizida mustaqil **JizPI**.  
- Yosh hisobi ko‘pincha **1977** dan.  
- **1992–2002** — akademik N. R. Rashidov rektor.  
- **2003–2012** — prof. I. S. Sodiqov.  
- **2012–2016** — E. A. Soliyev (Saliev).  
- **2016-09-29 → hozir** — t.f.d., prof. **Alisher Kadirkulovich Usmankulov**.  
- **2012** — VM 187-qaror (faoliyatni takomillashtirish).  
- **2017** — VM 699-qaror: arxitektura-qurilish, struktura 5 fakultet / 22 kafedra.  
- **2024** — strukturaviy o‘zgarishlar; fakultet nomlari yangilandi (masalan, Arxitektura va qurilish → Qurilish muhandisligi).

### 2.3. Hozirgi rahbariyat (rektorat)

- **Rektor:** Usmankulov Alisher Kadirkulovich  
- **O‘quv ishlari bo‘yicha prorektor:** Ochilov Makhsudjon Muradullayevich  
- **Ilmiy ishlar va innovatsiyalar bo‘yicha prorektor:** Jamshid Nurmuxamatovich Abdunazarov  
- **Yoshlar / ma’naviy-ma’rifiy (birinchi) prorektor:** Eshbekova Sanobar Omonliqovna  
- **Moliya-iqtisod prorektor:** Rajabov Yorqinbek Sayfiddin o‘g‘li  

### 2.4. Fakultetlar — e’tibor: manbalarda farq bor

**Rasmiy jizpi.uz (EN, joriy):** 5 fakultet

1. Transportation Engineering — dekan: Mirzabekov Mirkomil Saydakhmatovich  
2. Industrial technologies — dekan: Abbazov Ilxom Zapirovich  
3. Civil engineering (Qurilish muhandisligi) — dekan: Berdikulov Azzam Mardonovich  
4. Power Engineering — dekan: Usanov Mekhriddin Mustafayevich  
5. Esports (Kibersport) — dekan: Hamidov Jalil Abdurasulovich  

**Wikipedia / ba’zi eski matnlar:** 7 fakultet (Arxitektura va qurilish, Sanoat texnologiyalari, Avtotransport, Elektromexanika va radioelektronika, Servis, Energetika va transport, Iqtisodiyot va boshqaruv).  

**new.jizpi.uz:** 2024 struktura o‘zgarishi tasdiqlanadi; Qurilish muhandisligi, Sanoat texnologiyalari, Transport muhandisligi, Energetika, Kibersport.

> LMS loyihasi uchun: **joriy manba sifatida jizpi.uz fakultetlar sahifasini** asos qilish; Wikipedia eskirgan bo‘lishi mumkin. Ba’zi joylarda “7 fakultet / 27 kafedra” marketing matni ham uchraydi — raqamlarni yangilab tekshirish kerak.

### 2.5. Qurilish muhandisligi fakulteti (batafsil namuna)

**Kafedralar:**
1. Qurilish muhandisligi — Aliyev Mashrab Raxmonqulovich  
2. Muhandislik kommunikatsiyalari — Sultonov Akmal Obidovich  
3. Qurilish materiallari va konstruksiyalari — Berdiyev Obloqul Boboqulovich  
4. Yo‘l muhandisligi — Ganiyev Inomjon G‘ulomovich  
5. Arxitekturaviy loyihalash — Kuldashev Ergash Nurmurzayevich  

**Bakalavriat (kunduzgi):** Qurilish muhandisligi, Yo‘l muhandisligi, Muhandislik kommunikatsiyalari, Shahar qurilishi va loyihalash, Kadastr, Arxitektura.  
**Kechki:** Qurilish, Yo‘l, Muhandislik kommunikatsiyalari.  
**Magistratura:** Qurilish muhandisligi, Muhandislik kommunikatsiya tizimlari, Qurilish materiallari texnologiyalari, va boshqalar.

### 2.6. Sanoat texnologiyalari fakulteti

**Kafedralar (2024 nomlari):**
1. To‘qimachilik mahsulotlari texnologiyasi  
2. Tabiiy tolalar va matoga ishlov berish texnologiyasi  
3. Qishloq xo‘jalik va oziq-ovqat texnika texnologiyalari  
4. Ekologiya va mehnat muhofazasi  

**Dekan:** Abbazov Ilxom Zapirovich (2021–)

### 2.7. Raqamlar (sayt / ochiq manbalar, taxminiy)

| Ko‘rsatkich | Qiymat |
|-------------|--------|
| Talabalar | ~9 500 – 9 700+ |
| Bakalavr | ~6 390+ |
| Magistr | ~2 880+ |
| Xalqaro talabalar | 10+ |
| O‘qituvchilar | 550+ |
| Professorlar | 100+ |
| Hamkor OTMlar | 245+ |
| Qo‘shma dastur talabalari | 260+ |
| Bakalavriat yo‘nalishlari | ~33 (qabul 2026 da ~41 e’lon) |
| Magistratura | 16 mutaxassislik |
| Sirtqi | 16 dastur |
| Doktorantura | 4 ixtisoslik |
| Kampus maydoni | 22 300 m² |
| Asosiy bino | 1 500 o‘rin |
| O‘quv-lab bino | 1 000 o‘rin |
| 3-bino | 1 500 o‘rin |
| Ma’ruza zali | 600 o‘rin |
| Yotoqxona | 400 o‘rin |
| Kutubxona | 60 000+ adabiyot |

Qo‘shimcha infratuzilma: texnopark, Axborot resurs markazi, IT Park, oshxona, sport zali, mini/katta futbol, tennis, athletics.

### 2.8. Ta’lim shakllari va 2026 qabul yo‘nalishlari (namuna)

**Shakllar:** kunduzgi, kechki, sirtqi, masofaviy (ayrim yo‘nalishlarda).

**2026–2027 kunduzgi bakalavriat (rasmiy fanlar ro‘yxatidan, tanlab):**  
Dizayn (kostyum), Iqtisodiyot, Buxgalteriya hisobi, Bank ishi, Menejment, Biznesni boshqarish, Marketing, Ekologiya, Kompyuter injiniringi, Dasturiy injiniring, Sun’iy intellekt, Radioelektron qurilmalar, Kimyo muhandisligi, Biotexnologiya, Energetika muhandisligi, Elektr muhandisligi, Elektronika va asbobsozlik, Metrologiya, Mexatronika va robototexnika, Metallurgiya, Transport vositalari muhandisligi, Qayta tiklanuvchi energiya, Sanoat muhandisligi va menejment, Mexanika muhandisligi, Oziq-ovqat texnologiyasi, Materialshunoslik, Texnologik mashinalar, Yengil sanoat, Kadastr, Arxitektura, Kommunal infratuzilma, Qurilish muhandisligi, Muhandislik kommunikatsiyalari, Yo‘l muhandisligi, Shahar qurilishi, QX mexanizatsiyasi, QX mahsulotlarini saqlash/qayta ishlash, Meva-sabzavotchilik, Gidrotexnika, Logistika, Mehnat muhofazasi.

### 2.9. Xalqaro hamkorlik (tarixiy/ochiq)

- Germaniya — Hamburg TU: iqlim o‘zgarishiga moslashuv  
- Angliya — Birmingham: avtomobil yo‘llari muhandisligi / HIGHVEC  
- Shvetsiya — KTH: texnik ta’lim modernizatsiyasi  
- Dasturlar: TEMPUS, HIGHVEC, Erasmus+, INTRAS  

### 2.10. LMS uchun JizPI kontekst xulosasi

JizPI uchun LMS quyidagi real shartlarga moslashishi kerak:

1. **Katta kontingent** (~10k foydalanuvchi) — scaling, performance.  
2. **Ko‘p fakultet / kafedra / yo‘nalish** — hierarxiya: Institut → Fakultet → Kafedra → Guruh → Fan.  
3. **Bir necha ta’lim shakli** — kunduzgi/kechki/sirtqi/masofaviy.  
4. **O‘zbek tili birinchi**; keyin rus/ingliz (ixtiyoriy).  
5. **HEMIS bilan yashash** — LMS o‘quv kontenti va faoliyat; rasmiy jurnal HEMISda.  
6. **Muhandislik yo‘nalishlari** — lab materiallar, fayl yuklash, video, chizma/PDF.  
7. **Brend:** JizPI, moviy-oq, “Ilm — taraqqiyot kaliti”.

---

## 3. Manbalar

- https://jizpi.uz/en/  
- https://jizpi.uz/uz/institut/institut-tarixi  
- https://jizpi.uz/uz/institut/institut-nizomi  
- https://jizpi.uz/en/fakultetlar/  
- https://jizpi.uz/uz/rektorat  
- https://jizpi.uz/uz/bakalavr/qabul/pageBak5  
- https://new.jizpi.uz/  
- https://uz.wikipedia.org/wiki/Jizzax_politexnika_instituti  
- https://hemis.uz/  
- https://talimtelekanali.uz/uzc/oliygohlar/jizzax-politexnika-instituti/  
- Instructure / 1EdTech / EDUCAUSE LMS guidance  
- Open-source LMS comparison literature (Moodle, Open edX, Canvas, Blackboard)

---

## 4. UI / Design principles (agent)

Zamonaviy product UI standarti (Gmail-style redesign darajasi):

- `docs/design/README.md` — indeks  
- Cursor skill: `~/.cursor/skills/modern-ui-design/`  
- Rule: `.cursor/rules/modern-ui-design.mdc`

---

## 5. Keyingi qadamlar uchun ochiq savollar (hali javobsiz)

1. JizPIda hozir qaysi LMS/Moodle ishlatiladi (agar bor bo‘lsa)?  
2. HEMIS integratsiyasi majburiyimi va qanday API/yondashuv?  
3. Fakultetlarning yakuniy joriy ro‘yxati (5 vs 7) — rektorat tasdiqi?  
4. Til prioriteti va branding assetlari (logo, palitra)?  
5. Custom build mi, Moodle fork mi, yoki hybrid?
