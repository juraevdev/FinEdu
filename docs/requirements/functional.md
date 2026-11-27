# Funksional talablar (Epics)

> ID format: `F-XX`. Prioritet: P0 (yadro), P1 (muhim), P2 (keyinroq).  
> Bu epics — mahsulot xaritası; MVP subset alohida [mvp-scope.md](../product/mvp-scope.md) da.

## F-01 Identity va kirish — P0

- Foydalanuvchi ro‘yxati (admin yaratadi / import draft)
- Login / logout / sessiya
- Parol tiklash (kamida reja; implementatsiya bosqichida)
- Profil (ism, email, avatar ixtiyoriy)

## F-02 RBAC — P0

- Rollar: Student, Instructor, TA, Admin (+ keyinroq Dekan, Kafedra mudiri)
- Ruxsatlar resurs darajasida (kurs / guruh)
- Server-side tekshiruv majburiy

## F-03 Akademik struktura — P0

- Fakultet, kafedra, guruh, semestr (term)
- Foydalanuvchini guruh / kafedraga bog‘lash
- Ta’lim shakli maydoni (kunduzgi/kechki/sirtqi/masofaviy) — modelda

## F-04 Kurslar va enrollment — P0

- Kurs yaratish (fan + kontekst)
- Modul / dars strukturasi
- Enrollment (qo‘lda; keyinroq bulk)

## F-05 Kontent — P0

- Matn / rich content
- Fayl yuklash (PDF, rasm, va hokazo)
- Video havola yoki fayl (infratuzilma keyinroq)
- Tartib va ko‘rinish (publish / draft)

## F-06 Topshiriq (Assignment) — P0

- Topshiriq yaratish, muddat
- Talaba topshirishi
- O‘qituvchi/TA baholashi va feedback

## F-07 Test (Quiz) — P0/P1

- Savol turlari (kamida: bir javob, ko‘p javob, qisqa matn — bosqichma-bosqich)
- Urinishlar, vaqt limiti (P1)
- Avtomatik / qo‘lda baholash

## F-08 Gradebook va progress — P0

- Kurs baholari jadvali
- Progress (dars/topshiriq holati)
- Talaba o‘z bahosini ko‘rishi

## F-09 Bildirishnomalar — P1

- In-app bildirishnoma
- Email (ixtiyoriy konfiguratsiya)
- Muddat / baho / yangi material eventlari

## F-10 Admin panel — P0

- Foydalanuvchilar CRUD
- Struktura boshqaruvi
- Semestr ochish/yopish (asosiy)

## F-11 Qidiruv va navigatsiya — P1

- Kurs / material qidiruv
- Rolga mos home / inbox uslubidagi feed (UI design ga mos)

## F-12 Hisobotlar — P2

- Guruh / kurs completion
- Riskdagi talabalar (keyinroq)

## F-13 Discussion / forum — P2

- Kurs ichida muhokama

## F-14 Integratsiyalar — P2

- HEMIS adapter (import/sync) — yadroga bog‘lanmasdan
- Kelajak: SSO, LTI, SCORM (alohida ADR)

## F-15 Ko‘p tillilik — P1

- UI: o‘zbek birinchi
- Rus / ingliz i18n tayyorgarligi (stringlar ajratilgan)

## F-16 Accessibility — P1

- WCAG AA matn kontrast
- Klaviatura / fokus
- Reduced motion / transparency e’tibori (UI standarti)
