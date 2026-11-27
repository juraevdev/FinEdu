# Vizyon — JizPi-LMS

## Bir jumla

Jizzax Politexnika Instituti uchun **o‘ziga xos, mustaqil custom LMS** — o‘quv materiallari, topshiriqlar, testlar, baholar va progressni zamonaviy, mobilga qulay interfeysda boshqarish.

## Muammo

- Oliy ta’limda kontent yetkazish, baholash va kuzatish tarqoq yoki umumiy platformalarga bog‘liq bo‘lishi mumkin.
- JizPI: katta kontingent (~10k), ko‘p fakultet/kafedra/yo‘nalish, bir necha ta’lim shakli.
- Tayyor Moodle/Canvas fork JizPI brendi, UX va mustaqil rivojlanishni cheklashi mumkin.
- HEMIS mavjud, lekin bu loyiha **HEMISga qattiq bog‘lanmasdan** ishlashi kerak.

## Maqsad

1. Institutsional o‘quv jarayonini **LMS yadrosida** to‘liq yuritish (foydalanuvchi, guruh, kurs, kontent, baho).
2. Zamonaviy UI (qarang: [design/](design/)) — skan qilinadigan, aniq hierarchy, mobil-first.
3. O‘zbek tili birinchi; keyinchalik rus/ingliz ixtiyoriy.
4. Kelajakda HEMIS yoki boshqa tizimlarga **adapter** orqali ulanish imkonini saqlash — yadro mustaqil qoladi.

## Auditoriya (birinchi navbat)

| Auditoria | Asosiy natija |
|-----------|----------------|
| Talaba | Kurslar, materiallar, topshiriq/test, baho, progress |
| O‘qituvchi | Kurs kontenti, baholash, guruh monitoringi |
| TA (assistant) | Cheklangan baholash / moderatsiya |
| Admin / o‘quv bo‘limi | Foydalanuvchilar, struktura, semestr, hisobotlar |
| Dekan / kafedra mudiri (keyinroq) | Fakultet/kafedra ko‘rinishi (read / limited admin) |

## Muvaffaqiyat mezonlari (loyihа darajasi)

- Yadroda HEMISsiz: login → kurs → material → topshiriq/test → baho oqimi ishlaydi.
- RBAC resurs darajasida (o‘z kursi / o‘z guruhi).
- Akademik ierarxiya: Institut → Fakultet → Kafedra → Guruh → Fan/Kurs modellashtirilgan.
- Hujjatlar va ADR siz arxitektura “og‘izdan-og‘izga” o‘zgarmaydi.
- UI standarti [design/](design/) ga mos; a11y asosiy (WCAG AA matn).
- ~10k foydalanuvchi miqyosi NFR da hisobga olingan (implementatsiya keyinroq).

## Nima emas (vizyon chegarasi)

- HEMIS o‘rnini bosuvchi rasmiy davlat SIS emas (keyinroq sync mumkin).
- Marketplace / to‘lovli ochiq kurs platformasi emas.
- Moodle/Open edX fork emas.
- Birinchi kundan LTI/SCORM/xAPI to‘liq ekotizim emas (roadmapda keyinroq).

## Brend

- **JizPI** — Jizzakh Polytechnic Institute  
- Shiori: *Ilm — taraqqiyot kaliti*  
- Ranglar (tadqiqot): moviy va oq — aniq palitra keyinroq brand assetlar bilan lock qilinadi  

## Bog‘liq hujjatlar

- [requirements/constraints.md](requirements/constraints.md)  
- [product/roadmap.md](product/roadmap.md)  
- [decisions/ADR-0001-custom-lms.md](decisions/ADR-0001-custom-lms.md)  
- [decisions/ADR-0002-hemis-optional.md](decisions/ADR-0002-hemis-optional.md)  
