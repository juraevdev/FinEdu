# Cheklovlar (Constraints)

Bu cheklovlar **qattiq** — buzish uchun yangi ADR kerak.

## C-01 Custom LMS

- Loyiha **Moodle / Open edX / Canvas fork emas**.
- Kod bazasi JizPi-LMS uchun yoziladi / tanlanadi.
- Qarang: [ADR-0001](../decisions/ADR-0001-custom-lms.md).

## C-02 HEMIS hard-dependency yo‘q

- LMS yadrosi HEMISsiz to‘liq ishlashi shart.
- HEMIS faqat ixtiyoriy adapter (keyinroq).
- Core entitylar HEMIS ID / tipiga bog‘lanmaydi (tashqi ID ixtiyoriy maydon bo‘lishi mumkin, majburiy emas).
- Qarang: [ADR-0002](../decisions/ADR-0002-hemis-optional.md).

## C-03 Docs-first

- Docs gate o‘tilmaguncha production kod / MVP lock yo‘q.
- Qarang: [../README.md](../README.md).

## C-04 Til

- Birinchi til: **o‘zbek**.
- UI va asosiy hujjatlar o‘zbekcha (texnik atamalar inglizcha qo‘shilishi mumkin).

## C-05 Brend

- Mahsulot JizPI ga tegishli: nomlash, moviy-oq yo‘nalish.
- Aniq color tokens brand assetlar kelgach lock.

## C-06 Bitta institut (boshlang‘ich)

- Birinchi versiya **single-tenant** (bitta JizPI).
- Multi-tenant SaaS — hozircha out of scope.

## C-07 Stack hali lock emas

- Framework/DB tanlovi [architecture/tech-stack-candidates.md](../architecture/tech-stack-candidates.md) mezonlari asosida keyinroq ADR bilan.

## C-08 Huquqiy / institutsional

- Rasmiy transkript / davlat darajasidagi majburiyatlar HEMIS domeniga tegishli bo‘lishi mumkin; LMS ichidagi baho = learning gradebook, agar boshqacha ADR bo‘lmasa.
