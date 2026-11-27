# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path

doc = Document()
for s in doc.sections:
    s.top_margin = Cm(1.8)
    s.bottom_margin = Cm(1.8)
    s.left_margin = Cm(2)
    s.right_margin = Cm(2)

style = doc.styles["Normal"]
style.font.name = "Times New Roman"
style.font.size = Pt(11)


def h(text, level=1):
    doc.add_heading(text, level=level)


def p(text, bold=False):
    para = doc.add_paragraph()
    run = para.add_run(text)
    run.bold = bold
    run.font.name = "Times New Roman"
    run.font.size = Pt(11)


def bullets(items):
    for it in items:
        doc.add_paragraph(it, style="List Bullet")


def numbered(items):
    for it in items:
        doc.add_paragraph(it, style="List Number")


def add_table(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    for i, hcell in enumerate(headers):
        table.rows[0].cells[i].text = hcell
    for r_i, row in enumerate(rows):
        for c_i, val in enumerate(row):
            table.rows[r_i + 1].cells[c_i].text = str(val)
    doc.add_paragraph()


t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("TEXNIK TOPSHIRIQ (TZ)")
r.bold = True
r.font.size = Pt(18)

st = doc.add_paragraph()
st.alignment = WD_ALIGN_PARAGRAPH.CENTER
st.add_run(
    "FinEdu AI ERP — Institut Moliyaviy Boshqaruv, Kontrakt Nazorati va AI-Analitika Platformasi"
).font.size = Pt(12)

meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
meta.add_run("Versiya 1.1 (tuzatilgan)  |  2026-11-28  |  Asos: 2026-11-27 docx").font.size = Pt(10)

h("0. Hujjat maqsadi")
p(
    "Bu TZ — ishlab chiqish, qabul qilish va smeta asosi. Har bir modul uchun maqsad, "
    "funksional talablar, qabul mezonlari (AC), cheklovlar va bosqich (MVP / Phase 2 / Phase 3) ko‘rsatilgan."
)

h("1. Vizyon va chegaralar")
h("1.1 Maqsad", 2)
p(
    "8 000+ talaba bazasi uchun kontrakt to‘lovlarini avtomatik hisobga olish, "
    "institut xarajatlarini alohida konturda yuritish, buxgalteriya/registratsiya ishini "
    "soddalashtirish va moliya prorektori uchun real-time + AI analitika berish."
)

h("1.2 Auditoriya", 2)
add_table(
    ["Rol", "Vakil"],
    [
        ["Super Executive", "Moliya-iqtisod ishlari bo‘yicha prorektor"],
        ["Buxgalteriya", "Bosh hisobchi va hisobchilar"],
        ["Registratsiya ofisi", "Kontingent statusini yurituvchi xodimlar"],
        ["System Admin", "IT / texnik administrator"],
    ],
)

h("1.3 Nima emas (out of scope — v1)", 2)
bullets(
    [
        "Talabalar uchun alohida to‘lov mobil ilovasi",
        "Native iOS/Android ERP ilovasi (native — Phase 4)",
        "To‘liq 1C / UzASBO2 o‘rnini bosuvchi buxgalteriya",
        "Stipendiya hisoblash, ish haqi, soliq deklaratsiyasi",
        "LMS / HEMIS o‘rnini bosish",
    ]
)

h("2. Arxitektura va texnologik stek")
h("2.1 Tavsiya etilgan stek", 2)
add_table(
    ["Qatlam", "Tanlov", "Izoh"],
    [
        ["Backend", "Python (FastAPI)", "AI agentlar, parserlar"],
        ["DB", "PostgreSQL", "ACID majburiy"],
        ["Kesh / navbat", "Redis", "sessiya, rate-limit, queue"],
        ["Frontend", "Next.js + TypeScript + Tailwind", "admin panellar"],
        ["Telegram", "aiogram 3.x + webhook", "Executive bot"],
        ["AI", "LLM + tool-calling (whitelist)", "ixtiyoriy SQL yo‘q"],
        ["Infratuzilma", "On-prem yoki UZ VPS + Docker", ""],
    ],
)
p("Alternativa: NestJS. Stack lock Discovery oxirida.")

h("2.2 Arxitektura qoidalari (majburiy)", 2)
numbered(
    [
        "Ledger Separation — Kontur A va Kontur B DB da aralashmaydi.",
        "Unified Payments Ledger — barcha manbalar bir modelga (source).",
        "AI raqam taxmin qilmaydi — faqat READ-ONLY tool/API.",
        "Idempotency — dublikat tranzaksiya yo‘q.",
        "Unmatched Queue — noma’lum to‘lov karantinga tushadi.",
    ]
)

h("3. Oldindan shartlar (Go / No-Go)")
p("Ishlab chiqishdan oldin buyurtmachi tasdiqlashi shart.")
add_table(
    ["ID", "Shart", "MVP uchun"],
    [
        ["PR-01", "Payme/Click/Uzum merchant yoki test credential", "Phase 2"],
        ["PR-02", "Bank hisobi tipi: g‘azna va/yoki tijorat", "MVP (parser)"],
        ["PR-03", "1C/UzASBO2 ulanish modeli yoki yo‘q", "Yo‘q = Smart Parser"],
        ["PR-04", "Namuna bank ko‘chirmasi ≥ 1 oy", "MVP"],
        ["PR-05", "Talabalar eksporti Excel/CSV", "MVP"],
        ["PR-06", "AI: ZDR shartnoma yoki lokal model", "Phase 3"],
        ["PR-07", "VPN yoki IP whitelist", "MVP"],
        ["PR-08", "Telegram User ID lar", "Phase 3"],
        ["PR-09", "Hisob siyosati tasdiqi (bo‘lim 4)", "MVP"],
    ],
)

h("4. Domen: hisob siyosati")
p("Koddan oldin yozma tasdiqlanadi. O‘zgarish — Change Request.", bold=True)
h("4.1 Kontrakt summasi", 2)
bullets(
    [
        "Talaba–o‘quv yili juftligi uchun bitta asosiy kontrakt summasi.",
        "Imtiyoz/grant: foiz yoki qat’iy summa (tartib PR-09 da lock).",
        "Net kontrakt = contract_amount − imtiyozlar.",
    ]
)
h("4.2 Balans formulalari", 2)
add_table(
    ["Ko‘rsatkich", "Formula"],
    [
        ["To‘langan", "Σ matched to‘lovlar (status=posted)"],
        ["Qarzdorlik", "max(0, net_kontrakt − to‘langan)"],
        ["Ortiqcha to‘lov", "max(0, to‘langan − net_kontrakt)"],
        ["To‘lov foizi", "to‘langan / net_kontrakt × 100"],
    ],
)
h("4.3 Statuslar", 2)
add_table(
    ["Status", "Moliyaviy ta’sir"],
    [
        ["Active / New", "Faol qarzdorlikka kiradi"],
        ["Academic Leave", "Qarz muzlatiladi; faol statistikadan chiqadi"],
        ["Expelled", "Sanasigacha muzlatiladi; buyruq № + sana majburiy"],
        ["Restored", "Faol statistikaga qaytadi"],
    ],
)
h("4.4–4.6 Boshqa qoidalar", 2)
bullets(
    [
        "Muddatlar konfiguratsiyada; kechikish = today − due_date (qarz > 0).",
        "Ortiqcha to‘lov default: keyingi yilga o‘tkazish; qaytarish auditli.",
        "Kontur B kontraktga bog‘lanmaydi; limit oshishi default warn-only.",
    ]
)

h("5. Rollar (RBAC)")
add_table(
    ["Rol", "Kirish", "Ruxsat", "Cheklov"],
    [
        ["Super Executive", "Web + Telegram", "Statistika, AI, audit read-only", "Tahrirlash yo‘q"],
        ["Buxgalteriya", "Web (IP/VPN)", "To‘lov, unmatched, Kontur B, akt-sverka", "Status o‘zgartirmaydi"],
        ["Registratsiya", "Web (IP/VPN)", "CRUD/import, status, guruh", "To‘lov/xarajat yozmaydi"],
        ["System Admin", "Web (IP/VPN)", "RBAC, integratsiya, backup, allowlist", "Moliyaviy tuzatish privileged + audit"],
    ],
)
p("Soft-delete; moliyaviy yozuvlarda hard-delete yo‘q.")

h("6. Funksional modullar")
h("Modul 1. Talabalar va Kontrakt Reyestri — MVP", 2)
p(
    "Profil: JSHSHIR, Talaba ID, F.I.Sh., telefon, fakultet, yo‘nalish, ta’lim shakli, kurs, guruh. "
    "Moliyaviy karta va statuslar."
)
p("AC-M1:", bold=True)
numbered(
    [
        "8 000+ yozuv pagination + filtr bilan ochiladi.",
        "JSHSHIR unique; dublikat import xato beradi.",
        "Expelled da buyruq №/sanasiz saqlash mumkin emas.",
        "Expelled/Leave faol qarzdorlik agregatiga kirmaydi.",
        "Qarz formulasi bo‘lim 4 ga mos.",
    ]
)

h("Modul 2. To‘lovlar — MVP parser + Phase 2 webhook", 2)
bullets(
    [
        "Webhook Payme/Click/Uzum — Phase 2",
        "Smart Parser — MVP majburiy",
        "Sync Agent 1C/UzASBO2 — PR-03 bo‘yicha",
        "Unmatched Payments — MVP",
    ]
)
p("AC-M2:", bold=True)
numbered(
    [
        "Bir xil idempotency_key ikki marta posted bo‘lmaydi.",
        "Tanib bo‘lmagan to‘lov Unmatched ga tushadi.",
        "Unmatched bog‘lash 1 amalda; balans + dashboard + audit.",
        "Check/Prepare: faol shartnoma bo‘lmasa rad.",
        "Unified ledger source in {CLICK, PAYME, UZUM, BANK_*}.",
    ]
)

h("Modul 3. Institut xarajatlari (Kontur B)", 2)
p("AC-M3: Kontur B Kontur A ga aralashmaydi; fayl biriktirish ishlaydi; limit alert Phase 2.")

h("Modul 4. AI Analitik Agent — Phase 3", 2)
p(
    "AC-M4: whitelist tool only; erkin SQL yo‘q; PII modelga ketmaydi; "
    "javob raqami tool natijasiga teng; ruxsatsiz Telegram user ma’lumot olmaydi."
)

h("Modul 5. Telegram Bot — Phase 3", 2)
p("Allowlist + PIN 2FA. Menyular: xulosa, fakultet/kurs, TOP qarzdorlar, xarajatlar, AI, Excel/PDF.")
p("AC-M5: allowlistda yo‘q user refuse; PIN limit + audit; fayl faqat auth dan keyin.")

h("Modul 6. Hisobotlar va akt-sverka", 2)
add_table(
    ["Hisobot", "Format", "Bosqich"],
    [
        ["Akt-sverka / moliyaviy karta", "PDF + Excel", "MVP"],
        ["Kunlik tushumlar", "Excel", "MVP"],
        ["Fakultet qarz/tushum", "Excel", "MVP"],
        ["Unmatched ro‘yxati", "Excel", "MVP"],
        ["Xarajatlar jurnali", "Excel", "MVP"],
        ["Grafik PNG", "PNG", "Phase 3"],
    ],
)

h("7. Platforma va panellar")
add_table(
    ["Platforma", "Bosqich"],
    [
        ["Web Admin", "MVP"],
        ["Telegram Bot", "Phase 3"],
        ["PWA", "Phase 2+ ixtiyoriy"],
        ["Native mobil", "Phase 4 ixtiyoriy"],
    ],
)
bullets(
    [
        "Executive — dashboard, kesimlar, Kontur B, AI (P3), audit read",
        "Accounting — tushumlar, unmatched, karta, Kontur B, eksport",
        "Registration — import/CRUD, status, guruh/kurs",
        "Admin & Security — RBAC, allowlist, health, backup, audit",
    ]
)

h("8. To‘lov oqimlari")
h("8.1 Ilovalar (Phase 2)", 2)
numbered(
    [
        "Merchant credential.",
        "Check/Prepare: talaba ID yoki JSHSHIR.",
        "Perform/Complete: Unified Ledger posted.",
        "Retry idempotent.",
    ]
)
h("8.2 Bank / g‘azna", 2)
bullets(
    [
        "A) Smart Parser — MVP majburiy fallback",
        "B) Sync Agent — PR-03",
        "C) Bank Open API — agar mavjud",
    ]
)
h("8.3 Yo‘qolmagan pullar", 2)
bullets(["Idempotency UNIQUE", "Unmatched Queue", "Unified Ledger"])

h("9. AI Agent texnik qoidalari (Phase 3)")
add_table(
    ["Qoida", "Talab"],
    [
        ["Tool-calling only", "Faqat READ-ONLY whitelist funksiyalar"],
        ["No free SQL", "LLM ixtiyoriy SQL yozmaydi"],
        ["PII masking", "Anonim ID + agregatlar"],
        ["ZDR", "Cloud ZDR yoki lokal model"],
        ["Provenance", "Manba tool + vaqt audit"],
        ["Rate limit", "User/soat + audit"],
    ],
)

h("10. Axborot xavfsizligi")
h("10.1–10.2 Shifrlash va PII", 2)
bullets(
    [
        "HTTPS / TLS 1.3",
        "Parollar: Argon2/bcrypt",
        "JSHSHIR: field encryption + blind index (HMAC); ciphertext LIKE yo‘q",
        "Merchant secret: secret store; DB plaintext yo‘q",
        "Backup shifrlangan",
    ]
)
h("10.3 Audit (immutable)", 2)
p("Append-only: oddiy admin DELETE/UPDATE qila olmaydi. Alohida schema + INSERT-only rol.")
h("10.4 Kirish", 2)
add_table(
    ["Kanal", "Nazorat"],
    [
        ["Web (Bux/Reg/Admin)", "IP whitelist yoki VPN + login"],
        ["Executive Web", "VPN/IP tavsiya; 2FA majburiy"],
        ["Telegram", "Allowlist User ID + PIN (IP ga bog‘lanmaydi)"],
    ],
)
h("10.5 Backup va DR", 2)
bullets(
    [
        "Kunlik shifrlangan backup → 2 joy",
        "RPO ≤ 24 soat (MVP); maqsad ≤ 1 soat",
        "RTO ≤ 8 soat (MVP)",
        "Oyda ≥ 1 restore drill",
    ]
)

h("11. Nomfunksional talablar (NFR)")
add_table(
    ["ID", "Talab"],
    [
        ["NFR-01", "8 000+ talaba; zaxira ~15 000"],
        ["NFR-02", "≥ 50 bir vaqtda faol admin sessiyasi (MVP)"],
        ["NFR-03", "Ro‘yxat API p95 < 500 ms"],
        ["NFR-04", "Webhook 2xx + idempotent retry"],
        ["NFR-05", "Locale default uz; i18n-ready"],
        ["NFR-06", "WCAG AA; touch ≥ 44px"],
        ["NFR-07", "Strukturaviy log + monitoring"],
        ["NFR-08", "Docker prod-like deploy"],
        ["NFR-09", "Yuklama test: 8k talaba + 50k to‘lov (Phase 2 oxiri)"],
    ],
)

h("12. Migratsiya va joriy etish")
numbered(
    [
        "Manba: Excel/CSV va/yoki 1C eksport.",
        "Mapping jadvali tasdiqlanadi.",
        "Validatsiya: JSHSHIR, dublikat, bo‘sh maydonlar.",
        "Dry-run → tuzatish → production import.",
        "Zaruratda opening_balance + audit izohi.",
        "Training: Bux ≤1 kun; Reg ≤0.5; Executive ≤0.5.",
        "Cutover: parallel kunlar + smoke test + rollback.",
    ]
)

h("13. Bosqichlar va muddat (realistik)")
p('Eski "11-12 haftada 100%" o‘rniga bosqichli reja.', bold=True)
add_table(
    ["Bosqich", "Muddat", "Natija"],
    [
        ["Discovery", "1–2 hafta", "Go/No-Go, PR lock, stack lock"],
        ["MVP", "6–8 hafta", "Reyestr, parser, unmatched, Kontur B, panellar, migratsiya"],
        ["Phase 2", "3–5 hafta", "Webhook, Sync Agent, Executive to‘liq, yuklama"],
        ["Phase 3", "3–4 hafta", "AI + Telegram + alerts"],
        ["Phase 4", "ixtiyoriy", "Native mobil, chuqur 1C, SMS"],
    ],
)
p("Jami Discovery+MVP+P2+P3: ~13–19 hafta. MVP yolg‘iz: ~7–10 hafta.")

h("14. Xarajatlar smetasi")
p("Narxlar taxminiy (2026-11). Aniq smeta Discovery dan keyin lock.")
h("14.1 CAPEX", 2)
add_table(
    ["№", "Ish", "Bozor", "Ichki"],
    [
        ["1", "Discovery, arxitektura, UI", "18 mln", "10 mln"],
        ["2", "Backend core + konturlar + RBAC + audit", "35 mln", "20 mln"],
        ["3a", "Parser + Unmatched (MVP)", "15 mln", "9 mln"],
        ["3b", "Webhook + Sync Agent (P2)", "18 mln", "10 mln"],
        ["4", "Web Admin Panel", "28 mln", "16 mln"],
        ["5", "AI + Telegram (P3)", "30 mln", "18 mln"],
        ["6", "Xavfsizlik, QA, migratsiya, training", "14 mln", "7 mln"],
        ["", "JAMI to‘liq P1–P3", "~158 mln", "~90 mln"],
        ["", "MVP only", "~95–110 mln", "~55–65 mln"],
    ],
)
h("14.2 OPEX (oylik)", 2)
add_table(
    ["Modda", "Taxmin"],
    [
        ["VPS / dedicated", "0.6–1.2 mln (on-prem 0)"],
        ["Domen + SSL", "35–300 ming / yil"],
        ["AI API + STT", "0.4–1.5 mln (yuklamaga qarab)"],
        ["SMS / 2FA", "0.3–0.8 mln"],
        ["Texnik qo‘llab-quvvatlash", "3–8 mln (24/7 tashqi SLA)"],
    ],
)

h("15. Qabul va o‘zgartirish boshqaruvi")
bullets(
    [
        "Har bosqich oxirida AC checklist imzolanadi.",
        "Critical bug ochiq bo‘lsa qabul yo‘q.",
        "UAT: buxgalteriya + registratsiya ≥ 3 ish kuni.",
        "Scope o‘zgarishi — yozma Change Request.",
        "Yetkazib berish: TZ, ERD, API tavsif, runbook, qo‘llanma.",
    ]
)

h("Ilova A — Atamalar")
add_table(
    ["Atama", "Ma’no"],
    [
        ["Kontur A", "Talaba kontraktlari va to‘lovlari"],
        ["Kontur B", "Institut xarajatlari"],
        ["Unmatched", "Talabaga bog‘lanmagan tushum"],
        ["ZDR", "Zero Data Retention"],
        ["AC", "Acceptance Criteria"],
    ],
)

h("Ilova B — Versiya tarixi")
add_table(
    ["Versiya", "Sana", "O‘zgarish"],
    [
        ["1.0", "2026-11-27", "Dastlabki TZ (docx)"],
        ["1.1", "2026-11-28", "AC, NFR, hisob siyosati, PR, bosqichlash, PII/AI, MVP smeta"],
    ],
)

out1 = Path(r"D:\Cloude\projects\FinEdu\docs\erp\FinEdu-AI-ERP-TZ-v1.1.docx")
out2 = Path(r"D:\Cloude\projects\FinEdu\FinEdu AI ERP TZ v1.1.docx")
doc.save(out1)
doc.save(out2)
print("saved", out1.exists(), out1)
print("saved", out2.exists(), out2)
